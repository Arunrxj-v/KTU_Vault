"""Marks extraction validation and scheme-aware total checks (Phase 1.5).

Pure functions only: no database writes, no AI regeneration, no fabricated marks.
Works with plain mappings as well as ORM / ``ParsedQuestion`` objects, so it can
be reused by parsers, ingestion scripts and admin review tooling.

Evidence precedence (highest to lowest):
    1. explicitly extracted ``(N)`` tokens on the question text,
    2. subquestion marks (when judging a full question or a sibling subquestion),
    3. section instructions (``each carries 3 marks`` / ``each carries 11 marks``).

Conflicting or ambiguous evidence is never silently resolved: the resulting
marks are left as ``None`` with a structured review reason.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from typing import Any, Iterable, Mapping, Sequence

VALID_MARKS_SOURCES = frozenset({"extracted", "inferred", "verified", None})

MARK_TOKEN_RE = re.compile(r"\(\s*(\d{1,3})\s*\)")
PART_HEADING_RE = re.compile(r"\bPART\s*([A-E])\b", re.I)
CARRIES_RE = re.compile(
    r"(?:each\s+(?:full\s+)?(?:question\s+)?carries|each\s+carries|carries)"
    r"\s*(\d{1,3})\s*marks",
    re.I,
)
MAX_MARKS_RE = re.compile(r"Max\.?\s*Marks\s*[:;]?\s*(\d{2,3})", re.I)
MAX_PLAUSIBLE_MARKS = 100


@dataclass(frozen=True)
class MarksIssue:
    """Structured warning / review reason for the content review queue."""

    code: str
    severity: str  # "warning" | "review"
    message: str
    entity: str = "question"  # "question" | "section" | "paper"
    entity_id: Any = None
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def review_reason(self) -> str:
        suffix = ""
        if self.details:
            compact = ", ".join(f"{k}={v}" for k, v in sorted(self.details.items()))
            suffix = f" [{compact}]"
        return f"marks validation ({self.code}): {self.message}{suffix}"


@dataclass
class QuestionMarksResult:
    """Validated marks and provenance for a single question row."""

    marks: int | None
    marks_source: str | None
    issues: list[MarksIssue] = field(default_factory=list)
    entity_id: Any = None

    @property
    def needs_review(self) -> bool:
        return self.marks is None or self.marks_source == "inferred" or any(
            issue.severity == "review" for issue in self.issues
        )

    @property
    def review_reasons(self) -> list[str]:
        return [issue.review_reason() for issue in self.issues if issue.severity == "review"]

    def to_dict(self) -> dict[str, Any]:
        return {
            "entity_id": self.entity_id,
            "marks": self.marks,
            "marks_source": self.marks_source,
            "issues": [i.to_dict() for i in self.issues],
            "needs_review": self.needs_review,
            "review_reasons": self.review_reasons,
        }


@dataclass
class PaperMarksResult:
    """Paper-wide marks validation result, including scheme-aware totals."""

    questions: list[QuestionMarksResult]
    issues: list[MarksIssue]
    totals: dict[str, Any]
    instructions: dict[str, int]

    @property
    def needs_review(self) -> bool:
        return any(q.needs_review for q in self.questions) or any(
            i.severity == "review" for i in self.issues
        )

    @property
    def review_reasons(self) -> list[str]:
        return [i.review_reason() for i in self.issues if i.severity == "review"] + [
            reason for q in self.questions for reason in q.review_reasons
        ]

    def to_dict(self) -> dict[str, Any]:
        return {
            "questions": [q.to_dict() for q in self.questions],
            "issues": [i.to_dict() for i in self.issues],
            "totals": self.totals,
            "instructions": self.instructions,
            "needs_review": self.needs_review,
            "review_reasons": self.review_reasons,
        }


def _get(obj: Any, key: str, default: Any = None) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _entity_id(question: Any) -> Any:
    for key in ("id", "question_id"):
        val = _get(question, key)
        if val is not None:
            return val
    section = _get(question, "section")
    number = _get(question, "question_number")
    subq = _get(question, "subquestion")
    return f"{section}:{number}{(':' + str(subq)) if subq else ''}"


def _coerce_marks(value: Any) -> tuple[int | None, bool]:
    """Return (marks, invalid_type). Booleans and non-positive values are invalid."""
    if value is None or value == "":
        return None, False
    if isinstance(value, bool):
        return None, True
    try:
        marks = int(value)
    except (TypeError, ValueError):
        return None, True
    return marks, False


def extract_mark_tokens(text: str | None) -> list[int]:
    """Extract plausible ``(N)`` marks tokens from question text."""
    if not text:
        return []
    out: list[int] = []
    for match in MARK_TOKEN_RE.finditer(str(text)):
        val = int(match.group(1))
        if 1 <= val <= MAX_PLAUSIBLE_MARKS:
            out.append(val)
    return out


def parse_section_instructions(text: str | None) -> dict[str, Any]:
    """Parse ``PART A ... each carries 3 marks``-style instructions and max marks.

    Returns ``{"part_instructions": {"Part A": 3, ...}, "max_marks": 100 | None}``.
    Part segments are delimited by PART headings so an instruction belonging to
    Part A cannot bleed into Part B.
    """
    result: dict[str, Any] = {"part_instructions": {}, "max_marks": None}
    if not text:
        return result
    text = str(text)
    m = MAX_MARKS_RE.search(text[:1500])
    if m:
        result["max_marks"] = int(m.group(1))

    headings = list(PART_HEADING_RE.finditer(text))
    for idx, heading in enumerate(headings):
        start = heading.end()
        end = headings[idx + 1].start() if idx + 1 < len(headings) else min(len(text), start + 800)
        segment = text[start:end]
        cm = CARRIES_RE.search(segment)
        if cm:
            val = int(cm.group(1))
            if 1 <= val <= MAX_PLAUSIBLE_MARKS:
                result["part_instructions"][f"Part {heading.group(1).upper()}"] = val
    return result


def _normalize_section(section: Any) -> str | None:
    if not section:
        return None
    text = str(section).strip()
    if re.fullmatch(r"part\s*[a-e]", text, re.I):
        return f"Part {text.split()[-1].upper()}"
    return text


def _section_instruction(
    section: Any,
    instructions: Mapping[str, int] | None,
) -> int | None:
    if not instructions:
        return None
    norm = _normalize_section(section)
    if norm is None:
        return None
    if norm in instructions:
        return instructions[norm]
    # "Module 1" style Part B sections.
    if re.match(r"module\s*\d+", norm, re.I) and "Part B" in instructions:
        return instructions["Part B"]
    return None


def validate_question_marks(
    question: Any,
    *,
    section_instruction: int | None = None,
    sibling_marks: Sequence[int | None] | None = None,
    expected_total: int | None = None,
    max_marks: int | None = None,
    allow_inference: bool = True,
    source_text: str | None = None,
) -> QuestionMarksResult:
    """Validate one question's marks without fabricating values when ambiguous.

    ``sibling_marks`` holds the marks of the other subquestions of the same full
    question; ``expected_total`` is the declared total for that full question
    (often the section instruction). When exactly one subquestion is missing and
    the remaining subquestion marks are unambiguous, the missing value is
    inferred with ``marks_source='inferred'`` and flagged.
    """
    qid = _entity_id(question)
    text = source_text if source_text is not None else (
        _get(question, "text") or _get(question, "question_text") or ""
    )
    stored_marks, bad_type = _coerce_marks(_get(question, "marks"))
    stored_source = _get(question, "marks_source")
    if stored_source not in VALID_MARKS_SOURCES:
        stored_source = None
    section = _normalize_section(_get(question, "section"))
    subquestion = _get(question, "subquestion")

    issues: list[MarksIssue] = []
    marks = stored_marks
    marks_source = stored_source if stored_marks is not None else None
    limit = max_marks if (max_marks and 1 <= max_marks <= MAX_PLAUSIBLE_MARKS) else MAX_PLAUSIBLE_MARKS

    if bad_type:
        issues.append(MarksIssue(
            "marks_invalid_type", "review",
            f"stored marks {_get(question, 'marks')!r} is not a valid integer",
            entity="question", entity_id=qid,
        ))
        marks, marks_source = None, None

    tokens = extract_mark_tokens(text)
    distinct_tokens = sorted(set(tokens))

    if marks is not None and not (1 <= marks <= limit):
        issues.append(MarksIssue(
            "marks_out_of_range", "review",
            f"marks {marks} outside plausible range 1..{limit}",
            entity="question", entity_id=qid, details={"marks": marks, "limit": limit},
        ))
        marks, marks_source = None, None

    # (N) token evidence takes precedence over a contradictory stored value.
    if distinct_tokens:
        if len(distinct_tokens) > 1:
            issues.append(MarksIssue(
                "marks_ambiguous_tokens", "review",
                "multiple different (N) marks tokens in question text",
                entity="question", entity_id=qid,
                details={"tokens": distinct_tokens, "stored_marks": stored_marks},
            ))
            if marks_source != "verified":
                marks, marks_source = None, None
        elif marks is None:
            marks, marks_source = distinct_tokens[0], "extracted"
        elif marks != distinct_tokens[0] and marks_source != "verified":
            issues.append(MarksIssue(
                "marks_token_conflict", "review",
                f"stored marks {marks} conflicts with extracted (N) token {distinct_tokens[0]}",
                entity="question", entity_id=qid,
                details={"stored_marks": marks, "token_marks": distinct_tokens[0]},
            ))
            marks, marks_source = None, None
        elif marks == distinct_tokens[0]:
            marks_source = marks_source or "extracted"

    # Subquestion group consistency.
    if sibling_marks is not None:
        total = expected_total if expected_total is not None else section_instruction
        all_known = marks is not None and all(s is not None for s in sibling_marks)
        if all_known and total is not None:
            group_sum = marks + sum(int(s) for s in sibling_marks if s is not None)
            if group_sum != total:
                issues.append(MarksIssue(
                    "subquestion_total_conflicts_instruction", "review",
                    f"subquestion marks sum to {group_sum}, declared total is {total}",
                    entity="section", entity_id=qid,
                    details={"group_sum": group_sum, "declared_total": total,
                             "section": section, "question_number": _get(question, "question_number")},
                ))
        elif marks is None and allow_inference and total is not None and all(
            s is not None for s in sibling_marks
        ):
            remaining = total - sum(int(s) for s in sibling_marks if s is not None)
            if 1 <= remaining <= limit:
                marks, marks_source = remaining, "inferred"
                issues.append(MarksIssue(
                    "marks_inferred_from_subquestion_total", "warning",
                    f"inferred {remaining} marks from declared total {total} and sibling subquestion marks",
                    entity="question", entity_id=qid,
                    details={"inferred_marks": remaining, "declared_total": total},
                ))

    # Section instruction evidence (conservative: only infer top-level rows).
    if marks is None and allow_inference and not distinct_tokens and section_instruction is not None:
        if not subquestion:
            if 1 <= section_instruction <= limit:
                marks, marks_source = section_instruction, "inferred"
                issues.append(MarksIssue(
                    "marks_inferred_from_instructions", "warning",
                    f"inferred {section_instruction} marks from section instructions",
                    entity="question", entity_id=qid,
                    details={"instruction": section_instruction, "section": section},
                ))
        elif section_instruction not in (None, 0):
            issues.append(MarksIssue(
                "marks_missing", "review",
                "subquestion marks missing; section instruction is not sufficient to infer them",
                entity="question", entity_id=qid,
                details={"section_instruction": section_instruction},
            ))

    if marks is None and not any(i.code == "marks_missing" for i in issues):
        issues.append(MarksIssue(
            "marks_missing", "review",
            "no reliable marks token, subquestion marks or section instruction available",
            entity="question", entity_id=qid,
        ))
    elif marks is not None and section_instruction is not None and sibling_marks is None:
        if marks != section_instruction and not subquestion:
            issues.append(MarksIssue(
                "marks_conflicts_section_instruction", "review",
                f"marks {marks} conflicts with section instruction ({section_instruction})",
                entity="question", entity_id=qid,
                details={"marks": marks, "section_instruction": section_instruction},
            ))

    return QuestionMarksResult(
        marks=marks,
        marks_source=marks_source,
        issues=issues,
        entity_id=qid,
    )


def validate_subquestion_group(
    group: Sequence[Any],
    *,
    expected_total: int | None = None,
    section_instruction: int | None = None,
    max_marks: int | None = None,
    allow_inference: bool = True,
    resolved_marks: Sequence[int | None] | None = None,
) -> list[QuestionMarksResult]:
    """Validate all rows of a single full question (its ``a``/``b`` subquestions)."""
    total = expected_total if expected_total is not None else section_instruction
    raw = (list(resolved_marks) if resolved_marks is not None
           else [_coerce_marks(_get(q, "marks"))[0] for q in group])
    results: list[QuestionMarksResult] = []
    for idx, question in enumerate(group):
        siblings = raw[:idx] + raw[idx + 1:]
        results.append(validate_question_marks(
            question,
            section_instruction=section_instruction,
            sibling_marks=siblings,
            expected_total=total,
            max_marks=max_marks,
            allow_inference=allow_inference,
        ))
    return results


def _part_a_total(results: Sequence[QuestionMarksResult], questions: Sequence[Any],
                  issues: list[MarksIssue]) -> tuple[int | None, int]:
    """Sum unique Part A question numbers; flag conflicting duplicates."""
    by_number: dict[str, list[int | None]] = defaultdict(list)
    for q, res in zip(questions, results):
        if _normalize_section(_get(q, "section")) == "Part A":
            by_number[str(_get(q, "question_number"))].append(res.marks)
    total = 0
    for number, values in by_number.items():
        known = [v for v in values if v is not None]
        if not known:
            return None, len(by_number)
        if len(set(known)) > 1:
            issues.append(MarksIssue(
                "duplicate_question_marks_conflict", "review",
                f"Part A question {number} has conflicting marks across duplicate rows",
                entity="section", entity_id=f"Part A:{number}",
                details={"marks_values": known},
            ))
            return None, len(by_number)
        total += known[0]
    return total, len(by_number)


def _part_b_total(results: Sequence[QuestionMarksResult], questions: Sequence[Any],
                  issues: list[MarksIssue]) -> tuple[int | None, int]:
    """Sum the best (OR-alternative) full question per module.

    Subquestion marks of one full question are summed; OR alternatives within a
    module contribute only their maximum, mirroring KTU Part B structure.
    """
    candidates: dict[tuple[Any, str], dict[str, Any]] = {}
    for q, res in zip(questions, results):
        section = _normalize_section(_get(q, "section"))
        is_part_b = section == "Part B" or (section and re.match(r"module\s*\d+", section, re.I))
        if not is_part_b:
            continue
        mod_match = re.search(r"\d+", section or "")
        module = _get(q, "module_number")
        if module is None and mod_match:
            module = int(mod_match.group(0))
        key = (module, str(_get(q, "question_number")))
        entry = candidates.setdefault(key, {"module": module, "sum": 0, "complete": True})
        if res.marks is None:
            entry["complete"] = False
        else:
            entry["sum"] += res.marks

    if not candidates:
        return 0, 0

    modules = {entry["module"] for entry in candidates.values()}
    if None in modules:
        issues.append(MarksIssue(
            "part_b_module_structure_missing", "warning",
            "Part B rows lack module numbers; OR-alternative totals cannot be verified precisely",
            entity="section", entity_id="Part B",
        ))
        complete = all(e["complete"] for e in candidates.values())
        return (sum(e["sum"] for e in candidates.values()) if complete else None), len(candidates)

    per_module: dict[Any, dict[str, Any]] = {}
    for entry in candidates.values():
        mod = entry["module"]
        cur = per_module.get(mod)
        if cur is None or entry["sum"] > cur["sum"]:
            per_module[mod] = entry
    complete = all(e["complete"] for e in per_module.values())
    total = sum(e["sum"] for e in per_module.values()) if complete else None
    return total, len(per_module)


def validate_paper_marks(
    questions: Iterable[Any],
    *,
    max_marks: int | None = None,
    structure: Mapping[str, Any] | None = None,
    scheme_code: str | None = None,
    section_instructions: Mapping[str, int] | None = None,
) -> PaperMarksResult:
    """Validate every question and the paper's scheme-aware total marks.

    ``structure`` may be an ``ExaminationPaper.structure`` dict or a mapping with
    ``part_a_declared_marks`` / ``part_b_declared_marks`` / ``max_marks``.
    """
    qlist = list(questions)
    structure = structure or {}
    instructions: dict[str, int] = {}
    if structure.get("part_a_declared_marks") is not None:
        try:
            instructions["Part A"] = int(structure["part_a_declared_marks"])
        except (TypeError, ValueError):
            pass
    if structure.get("part_b_declared_marks") is not None:
        try:
            instructions["Part B"] = int(structure["part_b_declared_marks"])
        except (TypeError, ValueError):
            pass
    if section_instructions:
        instructions.update({str(k): int(v) for k, v in section_instructions.items()})

    paper_max = max_marks
    if paper_max is None and structure.get("max_marks") is not None:
        try:
            paper_max = int(structure["max_marks"])
        except (TypeError, ValueError):
            paper_max = None

    issues: list[MarksIssue] = []
    # First pass: evidence from tokens / stored marks / top-level instructions.
    first_pass = [
        validate_question_marks(
            q,
            section_instruction=_section_instruction(_get(q, "section"), instructions),
            max_marks=paper_max,
        )
        for q in qlist
    ]

    # Group subquestions by (section, question_number) for sibling validation.
    groups: dict[tuple[Any, Any], list[int]] = defaultdict(list)
    for idx, q in enumerate(qlist):
        if _get(q, "subquestion"):
            key = (_normalize_section(_get(q, "section")), str(_get(q, "question_number")))
            groups[key].append(idx)

    results = list(first_pass)
    for indices in groups.values():
        group_questions = [qlist[i] for i in indices]
        section = _normalize_section(_get(group_questions[0], "section"))
        inst = _section_instruction(section, instructions)
        validated = validate_subquestion_group(
            group_questions, expected_total=inst, section_instruction=inst, max_marks=paper_max,
            resolved_marks=[first_pass[i].marks for i in indices],
        )
        for i, res in zip(indices, validated):
            results[i] = res

    for i in (issue for r in results for issue in r.issues if issue.severity == "review"):
        key = (i.code, i.entity, i.entity_id, i.message)
        if key not in {(e.code, e.entity, e.entity_id, e.message) for e in issues}:
            issues.append(i)

    part_a_total, part_a_count = _part_a_total(results, qlist, issues)
    part_b_total, part_b_count = _part_b_total(results, qlist, issues)
    computed_total = (
        part_a_total + part_b_total
        if part_a_total is not None and part_b_total is not None
        else None
    )
    totals = {
        "max_marks": paper_max,
        "part_a_total": part_a_total,
        "part_a_count": part_a_count,
        "part_b_total": part_b_total,
        "part_b_modules_or_questions": part_b_count,
        "computed_total": computed_total,
    }

    if paper_max is None:
        issues.append(MarksIssue(
            "max_marks_missing", "warning",
            "paper max_marks is unavailable; total marks cannot be validated",
            entity="paper",
        ))
    else:
        # Scheme-aware expected Part B per module from declared total and structure.
        if part_a_total is not None and part_b_count > 0:
            expected_b_total = paper_max - part_a_total
            expected_b_per_module = expected_b_total / part_b_count
            b_instruction = instructions.get("Part B")
            if b_instruction is not None and b_instruction != expected_b_per_module:
                issues.append(MarksIssue(
                    "section_instruction_total_mismatch", "review",
                    f"Part B instruction ({b_instruction} marks each) does not fit "
                    f"max_marks={paper_max} with {part_b_count} module(s) and Part A={part_a_total}",
                    entity="section", entity_id="Part B",
                    details={"instruction": b_instruction,
                             "expected_per_module": expected_b_per_module,
                             "max_marks": paper_max, "part_a_total": part_a_total},
                ))
            # KTU 2019/2024: 100 = 10 x 3 (Part A) + 5 x 14 (Part B).
            if scheme_code in ("2019", "2024") and paper_max == 100 and part_a_count == 10 and part_b_count == 5:
                expected_a = instructions.get("Part A", 3) * 10
                if part_a_total != expected_a:
                    issues.append(MarksIssue(
                        "scheme_part_a_mismatch", "warning",
                        f"scheme {scheme_code} expects Part A total {expected_a}, found {part_a_total}",
                        entity="section", entity_id="Part A",
                        details={"expected": expected_a, "actual": part_a_total},
                    ))

        if computed_total is not None:
            if computed_total > paper_max:
                issues.append(MarksIssue(
                    "total_marks_exceeds_max", "review",
                    f"computed total {computed_total} exceeds max_marks {paper_max}",
                    entity="paper",
                    details={"computed_total": computed_total, "max_marks": paper_max},
                ))
            elif computed_total != paper_max:
                severity = "review" if abs(computed_total - paper_max) > paper_max * 0.1 else "warning"
                issues.append(MarksIssue(
                    "total_marks_mismatch", severity,
                    f"computed total {computed_total} differs from max_marks {paper_max}",
                    entity="paper",
                    details={"computed_total": computed_total, "max_marks": paper_max,
                             "difference": computed_total - paper_max},
                ))
        else:
            issues.append(MarksIssue(
                "total_marks_incomplete", "review",
                "one or more question marks are missing; total marks cannot be verified",
                entity="paper", details=totals,
            ))

    return PaperMarksResult(questions=results, issues=issues, totals=totals, instructions=instructions)


def validate_parsed_paper(paper: Any, *, scheme_code: str | None = None) -> PaperMarksResult:
    """Adapter for ``ingestion.question_parser.ParsedPaper`` objects."""
    structure = {
        "max_marks": _get(paper, "max_marks"),
        "part_a_declared_marks": _get(paper, "part_a_declared_marks"),
        "part_b_declared_marks": _get(paper, "part_b_declared_marks"),
    }
    return validate_paper_marks(
        _get(paper, "questions") or [],
        max_marks=_get(paper, "max_marks"),
        structure=structure,
        scheme_code=scheme_code,
    )


__all__ = [
    "MarksIssue",
    "QuestionMarksResult",
    "PaperMarksResult",
    "VALID_MARKS_SOURCES",
    "extract_mark_tokens",
    "parse_section_instructions",
    "validate_question_marks",
    "validate_subquestion_group",
    "validate_paper_marks",
    "validate_parsed_paper",
]
