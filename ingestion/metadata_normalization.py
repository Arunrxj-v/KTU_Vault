"""Metadata normalization and consistency checks (Phase 1.6).

Pure functions only: no database writes, no destructive migrations, no guessing.
Impossible years and ambiguous month spellings are rejected and mapped to
``ContentReviewJob`` reason strings instead of being silently corrected.
Subject names are normalized only for proven spacing / control-character
artifacts; legitimate course codes and official titles are preserved verbatim.
"""

from __future__ import annotations

import difflib
import re
from collections import defaultdict
from dataclasses import asdict, dataclass, field
from datetime import date
from typing import Any, Iterable, Mapping

KTU_FOUNDING_YEAR = 2014
MAX_FUTURE_YEARS = 1
MAX_SEMESTER = 8

CANONICAL_MONTHS: tuple[str, ...] = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
)
MONTH_ABBREVIATIONS: dict[str, str] = {
    "jan": "January", "feb": "February", "mar": "March", "apr": "April",
    "jun": "June", "jul": "July", "aug": "August", "sep": "September",
    "sept": "September", "oct": "October", "nov": "November", "dec": "December",
}
# Unambiguous short forms may be enabled explicitly by callers.
MONTH_SIMILARITY_CUTOFF = 0.85

SCHEME_INTRO_YEAR: dict[str, int] = {
    "2016": 2015,  # legacy pre-2019 KTU regulations
    "2019": 2019,
    "2024": 2024,
}

CONTROL_CHARS_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f\u00ad\u200b-\u200f\ufeff]")
YEAR_IN_TEXT_RE = re.compile(r"\b(20\d{2})\b")
# KTU codes vary across schemes (CST402, GAEST305, 221TCE100, EET418042502);
# accept any compact alphanumeric code containing a letter and a digit.
SUBJECT_CODE_RE = re.compile(r"^(?=[A-Z0-9]*[A-Z])(?=[A-Z0-9]*\d)[A-Z0-9]{4,16}$")


@dataclass(frozen=True)
class NormalizationResult:
    """Outcome of a pure normalization check, including review-queue reason."""

    value: Any
    changed: bool
    valid: bool
    review_reason: str | None = None
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class AssociationIssue:
    """Structured invalid semester / scheme / duplicate-paper finding."""

    code: str
    severity: str  # "warning" | "review"
    message: str
    entity: str
    entity_id: Any = None
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def review_reason(self) -> str:
        suffix = ""
        if self.details:
            compact = ", ".join(f"{k}={v}" for k, v in sorted(self.details.items()))
            suffix = f" [{compact}]"
        return f"metadata validation ({self.code}): {self.message}{suffix}"


def _get(obj: Any, key: str, default: Any = None) -> Any:
    if isinstance(obj, Mapping):
        return obj.get(key, default)
    return getattr(obj, key, default)


def extract_year_hint(text: str | None) -> int | None:
    """Extract a year from a source URL / filename for reviewer evidence only.

    Never used to overwrite ``exam_year``: suspicious values must be verified
    against the authoritative paper before any DB correction.
    """
    if not text:
        return None
    matches = YEAR_IN_TEXT_RE.findall(str(text))
    return int(matches[-1]) if matches else None


def normalize_exam_year(
    value: Any,
    *,
    reference_year: int | None = None,
    min_year: int = KTU_FOUNDING_YEAR,
    source_hint: str | None = None,
) -> NormalizationResult:
    """Validate/normalize ``exam_year``; reject impossible values without guessing."""
    ref_year = reference_year or date.today().year
    max_year = ref_year + MAX_FUTURE_YEARS
    raw = value
    year: int | None = None
    if isinstance(value, bool):
        year = None
    elif isinstance(value, int):
        year = value
    elif isinstance(value, str):
        stripped = value.strip()
        if re.fullmatch(r"\d{1,4}", stripped):
            year = int(stripped)

    hint = extract_year_hint(source_hint)
    if year is not None and min_year <= year <= max_year:
        changed = year != value
        return NormalizationResult(year, changed, True, None, {"allowed_range": [min_year, max_year]})

    return NormalizationResult(
        value=None,
        changed=value is not None,
        valid=False,
        review_reason=(
            f"metadata normalization (invalid_exam_year): exam_year {value!r} is impossible "
            f"(expected {min_year}..{max_year}); manual verification required, not guessed"
        ),
        details={
            "raw": raw,
            "allowed_range": [min_year, max_year],
            "source_year_hint_for_reviewer": hint,
        },
    )


def normalize_exam_month(
    value: Any,
    *,
    similarity_cutoff: float = MONTH_SIMILARITY_CUTOFF,
    allow_abbreviations: bool = False,
) -> NormalizationResult:
    """Normalize ``exam_month`` spelling only when the match is unambiguous.

    ``'Decembe'`` -> ``'December'`` (unique close match, same initial) is safe;
    garbled/ambiguous values such as ``'Lune'`` are rejected to the review
    queue instead of being guessed.
    """
    if value is None or not str(value).strip():
        return NormalizationResult(
            None, False, False,
            "metadata normalization (missing_exam_month): exam_month is missing; manual verification required",
            {"raw": value},
        )
    raw = str(value)
    candidate = re.sub(r"\s+", " ", raw).strip().title()
    canonical = next((m for m in CANONICAL_MONTHS if m.lower() == candidate.lower()), None)
    if canonical is not None:
        return NormalizationResult(canonical, canonical != raw, True, None, {})

    if allow_abbreviations and candidate.lower() in MONTH_ABBREVIATIONS:
        target = MONTH_ABBREVIATIONS[candidate.lower()]
        return NormalizationResult(target, True, True, None, {"method": "unambiguous_abbreviation"})

    matches = difflib.get_close_matches(
        candidate, CANONICAL_MONTHS, n=3, cutoff=similarity_cutoff
    )
    same_initial = [m for m in matches if m[0].lower() == candidate[0].lower()]
    if len(same_initial) == 1:
        target = same_initial[0]
        return NormalizationResult(
            target, True, True, None,
            {"method": "unambiguous_spelling_correction", "raw": raw},
        )

    return NormalizationResult(
        value=None,
        changed=False,
        valid=False,
        review_reason=(
            f"metadata normalization (unrecognized_exam_month): exam_month {value!r} is "
            "unrecognized or ambiguous; manual verification required"
        ),
        details={"raw": raw, "candidates": matches},
    )


def normalize_subject_name(value: Any) -> NormalizationResult:
    """Collapse proven spacing artifacts and strip stray control characters.

    Case, punctuation, hyphens, official titles and course codes are untouched.
    """
    if value is None:
        return NormalizationResult(None, False, False, None, {})
    raw = str(value)
    no_controls = CONTROL_CHARS_RE.sub("", raw)
    cleaned = re.sub(r"\s+", " ", no_controls).strip()
    changes: list[str] = []
    if no_controls != raw:
        changes.append("control_chars_stripped")
    if cleaned != no_controls:
        changes.append("whitespace_collapsed")
    return NormalizationResult(
        value=cleaned,
        changed=cleaned != raw,
        valid=True,
        review_reason=None,
        details={"changes": changes},
    )


def is_valid_subject_code(code: Any) -> bool:
    """Check a course code without modifying it (e.g. CST402, ECT312)."""
    return isinstance(code, str) and bool(SUBJECT_CODE_RE.fullmatch(code.strip()))


def normalize_subject_code(value: Any) -> NormalizationResult:
    """Strip control chars / surrounding whitespace without changing the code."""
    if value is None:
        return NormalizationResult(None, False, False, None, {})
    raw = str(value)
    cleaned = CONTROL_CHARS_RE.sub("", raw).strip()
    valid = is_valid_subject_code(cleaned)
    return NormalizationResult(
        value=cleaned if valid else None,
        changed=cleaned != raw,
        valid=valid,
        review_reason=(
            None if valid else
            f"metadata normalization (invalid_subject_code): subject code {value!r} is malformed; "
            "manual verification required"
        ),
        details={"raw": raw},
    )


def paper_key(paper: Any, *, normalize: bool = True) -> tuple[Any, ...]:
    """Return the ``ExaminationPaper`` uniqueness key.

    Mirrors ``UniqueConstraint('subject_id', 'exam_year', 'exam_month', 'exam_type')``.
    When ``normalize`` is True, valid normalized year/month are used; invalid
    values remain raw so they are still caught by duplicate detection.
    """
    year = _get(paper, "exam_year")
    month = _get(paper, "exam_month")
    if normalize:
        y = normalize_exam_year(year)
        m = normalize_exam_month(month)
        if y.valid:
            year = y.value
        if m.valid:
            month = m.value
    return (_get(paper, "subject_id"), year, month, _get(paper, "exam_type"))


@dataclass(frozen=True)
class DuplicatePaperGroup:
    """Duplicate ``ExaminationPaper`` key with ContentReviewJob-ready reason."""

    key: tuple[Any, ...]
    paper_ids: tuple[Any, ...]
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {"key": list(self.key), "paper_ids": list(self.paper_ids), "reason": self.reason}


def detect_duplicate_papers(papers: Iterable[Any], *, normalize: bool = True) -> list[DuplicatePaperGroup]:
    """Detect duplicate ``(subject_id, exam_year, exam_month, exam_type)`` keys."""
    by_key: dict[tuple[Any, ...], list[Any]] = defaultdict(list)
    for paper in papers:
        key = paper_key(paper, normalize=normalize)
        # Only group rows whose year/month are valid; invalid metadata is
        # handled separately by the year/month review reasons.
        if normalize:
            y_ok = normalize_exam_year(_get(paper, "exam_year")).valid
            m_ok = normalize_exam_month(_get(paper, "exam_month")).valid
            if not (y_ok and m_ok):
                continue
        by_key[key].append(_get(paper, "id") if _get(paper, "id") is not None else key)

    out: list[DuplicatePaperGroup] = []
    for key, ids in by_key.items():
        if len(ids) > 1:
            out.append(DuplicatePaperGroup(
                key=key,
                paper_ids=tuple(ids),
                reason=(
                    "metadata validation (duplicate_examination_paper): duplicate paper key "
                    f"(subject_id={key[0]}, exam_year={key[1]}, exam_month={key[2]}, exam_type={key[3]}) "
                    f"for paper ids {list(ids)}; manual reconciliation required"
                ),
            ))
    return out


def validate_paper_scheme_year(
    exam_year: Any,
    scheme_code: str | None,
    *,
    tolerance_years: int = 0,
) -> NormalizationResult:
    """Flag papers dated before their scheme was introduced (no auto-fix)."""
    if scheme_code not in SCHEME_INTRO_YEAR:
        return NormalizationResult(exam_year, False, True, None, {})
    yr = normalize_exam_year(exam_year)
    if not yr.valid:
        return yr
    min_year = SCHEME_INTRO_YEAR[scheme_code] - tolerance_years
    if yr.value < min_year:
        return NormalizationResult(
            value=yr.value,
            changed=False,
            valid=False,
            review_reason=(
                f"metadata validation (paper_year_precedes_scheme): exam_year {yr.value} "
                f"precedes {scheme_code} scheme (from {SCHEME_INTRO_YEAR[scheme_code]}); "
                "subject/scheme association needs review"
            ),
            details={"scheme_code": scheme_code, "scheme_intro_year": SCHEME_INTRO_YEAR[scheme_code]},
        )
    return NormalizationResult(yr.value, False, True, None, {})


def validate_semester_scheme_associations(
    mappings: Iterable[Any],
    *,
    valid_semesters: Iterable[int] | Mapping[int, int] | None = None,
    scheme_branch_pairs: Iterable[tuple[Any, Any]] | None = None,
    subject_scheme_map: Mapping[Any, Any] | None = None,
) -> list[AssociationIssue]:
    """Validate curriculum mapping semester and scheme/branch associations.

    ``valid_semesters`` may be semester numbers (1..8) or an ``id -> number``
    mapping. ``scheme_branch_pairs`` comes from ``SchemeBranch``, and
    ``subject_scheme_map`` from ``Subject.scheme_id``.
    """
    allowed_numbers = set(valid_semesters) if valid_semesters is not None else set(range(1, MAX_SEMESTER + 1))
    if isinstance(valid_semesters, Mapping):
        semester_numbers: dict[Any, int] = dict(valid_semesters)
    else:
        semester_numbers = {}
    allowed_pairs = set(scheme_branch_pairs) if scheme_branch_pairs is not None else None

    issues: list[AssociationIssue] = []
    seen_keys: set[tuple[Any, ...]] = set()
    for m in mappings:
        subject_id = _get(m, "subject_id")
        branch_id = _get(m, "branch_id")
        sem_id = _get(m, "semester_id")
        sem_number = _get(m, "semester_number")
        if sem_number is None and semester_numbers:
            sem_number = semester_numbers.get(sem_id)
        if sem_number is None and isinstance(sem_id, int) and sem_id in allowed_numbers and not semester_numbers:
            sem_number = sem_id
        map_scheme = _get(m, "scheme_id")
        key = (subject_id, branch_id, sem_id if sem_id is not None else sem_number)

        if key in seen_keys:
            issues.append(AssociationIssue(
                "duplicate_curriculum_mapping", "review",
                f"duplicate curriculum mapping for subject {subject_id}, branch {branch_id}, semester {sem_number}",
                entity="curriculum_mapping", entity_id=key,
            ))
        seen_keys.add(key)

        if sem_number is None or sem_number not in allowed_numbers:
            issues.append(AssociationIssue(
                "invalid_semester", "review",
                f"semester {sem_number!r} is outside valid range {sorted(allowed_numbers)}",
                entity="curriculum_mapping", entity_id=key,
                details={"semester_id": sem_id, "semester_number": sem_number},
            ))

        if allowed_pairs is not None and map_scheme is not None:
            if (map_scheme, branch_id) not in allowed_pairs:
                issues.append(AssociationIssue(
                    "scheme_branch_not_associated", "review",
                    f"branch {branch_id} is not associated with scheme {map_scheme}",
                    entity="curriculum_mapping", entity_id=key,
                    details={"scheme_id": map_scheme, "branch_id": branch_id},
                ))

        if subject_scheme_map is not None and subject_id in subject_scheme_map:
            subject_scheme = subject_scheme_map[subject_id]
            if map_scheme is not None and map_scheme != subject_scheme:
                issues.append(AssociationIssue(
                    "subject_scheme_mismatch", "review",
                    f"subject {subject_id} belongs to scheme {subject_scheme}, mapping uses {map_scheme}",
                    entity="curriculum_mapping", entity_id=key,
                    details={"subject_scheme": subject_scheme, "mapping_scheme": map_scheme},
                ))
            if allowed_pairs is not None and (subject_scheme, branch_id) not in allowed_pairs:
                issues.append(AssociationIssue(
                    "subject_scheme_branch_mismatch", "review",
                    f"subject {subject_id} scheme {subject_scheme} is not associated with branch {branch_id}",
                    entity="curriculum_mapping", entity_id=key,
                    details={"scheme_id": subject_scheme, "branch_id": branch_id},
                ))
    return issues


def review_reasons_for_paper(
    paper: Any,
    *,
    source_url: str | None = None,
    scheme_code: str | None = None,
) -> list[str]:
    """Return ``ContentReviewJob``-ready reasons for a paper's metadata.

    Month spelling corrections are reported in normalized form without creating
    a review job; impossible years, ambiguous months and scheme/year conflicts
    produce review reasons. ``source_url`` is used solely as reviewer evidence.
    """
    reasons: list[str] = []
    y = normalize_exam_year(_get(paper, "exam_year"), source_hint=source_url)
    if y.review_reason:
        reasons.append(y.review_reason)
    m = normalize_exam_month(_get(paper, "exam_month"))
    if m.review_reason:
        reasons.append(m.review_reason)
    if y.valid and scheme_code:
        sy = validate_paper_scheme_year(y.value, scheme_code)
        if sy.review_reason:
            reasons.append(sy.review_reason)
    return reasons


__all__ = [
    "NormalizationResult",
    "AssociationIssue",
    "DuplicatePaperGroup",
    "CANONICAL_MONTHS",
    "MONTH_ABBREVIATIONS",
    "SCHEME_INTRO_YEAR",
    "extract_year_hint",
    "normalize_exam_year",
    "normalize_exam_month",
    "normalize_subject_name",
    "normalize_subject_code",
    "is_valid_subject_code",
    "paper_key",
    "detect_duplicate_papers",
    "validate_paper_scheme_year",
    "validate_semester_scheme_associations",
    "review_reasons_for_paper",
]
