"""Deterministic detection of non-question lines/records in KTU paper parsing.

This module is used by ingestion parsers and the paper loader to prevent
table headers, instructions, and page metadata from being treated as questions.
It does not hide data in the frontend; it filters/flags at ingestion time.
"""

from __future__ import annotations

import re
from typing import Any

# Exact normalized forms that are never questions.
NON_QUESTION_EXACT = {
    "marks",
    "mark",
    "max marks",
    "max. marks",
    "total marks",
    "part a",
    "part b",
    "part-a",
    "part-b",
    "course code",
    "course name",
    "reg no",
    "reg. no",
    "reg no.",
    "name",
    "duration",
    "pages",
    "page",
    "time",
}

# Patterns for lines/records that are never questions.
NON_QUESTION_PATTERNS = [
    re.compile(r"^\s*\*{2,}\s*$"),  # *** separators
    re.compile(r"^\s*marks?\s*$", re.I),
    re.compile(r"^\s*\|?.*\|\s*(marks?|question|qn\.?)\s*\|?.*$", re.I),  # pipe table headers
    re.compile(r"^\s*(qn\.?|q\.?\s*no\.?|sl\.?\s*no\.?)\s*[|:].*\b(question|marks?)\b.*$", re.I),
    re.compile(r"^\s*max\.?\s*marks\s*[:\-]?\s*\d*\s*$", re.I),
    re.compile(r"^\s*total\s*marks\s*[:\-]?\s*\d*\s*$", re.I),
    re.compile(r"^\s*part\s*[-–—]?\s*[ab8cde]\b.*$", re.I),
    re.compile(r"^\s*\(?\s*answer\b.*$", re.I),
    re.compile(r"^\s*each\s+question\s+carries\b.*$", re.I),
    re.compile(r"^\s*course\s*(code|name)\b.*$", re.I),
    re.compile(r"^\s*reg\.?\s*no\.?\b.*$", re.I),
    re.compile(r"^\s*name\s*[:\-].*$", re.I),
    re.compile(r"^\s*duration\s*[:\-]?\b.*$", re.I),
    re.compile(r"^\s*pages?\s*[:\-]?\s*\d*\s*$", re.I),
    re.compile(r"^\s*page\s*\d+\s*(of\s*\d+)?\s*$", re.I),
    re.compile(r"^\s*\d+\s*of\s*\d+\s*$", re.I),
    re.compile(r"^\s*max\.?\s*marks\s*:?.*$", re.I),
    re.compile(r"^\s*hours?\s*$", re.I),
    re.compile(r"^\s*semester\b.*$", re.I),
    re.compile(r"^\s*(first|second|third|fourth|fifth|sixth|seventh|eighth|nineth|ninth|tenth)\s+semester\b.*$", re.I),
    re.compile(r"^\s*apj\s+abdul\s+kalam\b.*$", re.I),
    re.compile(r"^\s*b\.?\s*tech\b.*$", re.I),
    re.compile(r"^\s*(examination|exam)\b.*$", re.I),
    re.compile(r"^\s*course\s*code\s*[:\-]?\s*[A-Z0-9 ]+\s*$", re.I),
    re.compile(r"^\s*[A-Z]{2,5}\s*\d{3,6}\s*$"),  # course code alone
    re.compile(r"^\s*module\s*[-–—]?\s*([0-9]+|[ivxIVX]+)\s*$"),
    re.compile(r"^\s*\(?\s*time\s*[:\-]?.*$", re.I),
    re.compile(r"^\s*instructions?\b.*$", re.I),
]

# A line that is only a number can be a marks token or a question number; do not
# discard it at line-filter stage. We still expose it for record-level detection.
_STANDALONE_NUMBER_RE = re.compile(r"^\s*\d{1,3}\s*$")


def _norm(line: str) -> str:
    return re.sub(r"\s+", " ", (line or "").strip().lower()).strip(" :;.-")


def is_non_question_line(line: str) -> bool:
    """Return True when a line is clearly not question content.

    This is conservative for bare numeric lines because parsers may need them as
    marks/question-number tokens. Such cases are handled at record level.
    """
    if line is None:
        return True
    stripped = line.strip()
    if not stripped:
        return True

    norm = _norm(stripped)
    if norm in NON_QUESTION_EXACT:
        return True

    for pat in NON_QUESTION_PATTERNS:
        if pat.match(stripped):
            # Don't discard bare numbers here; they can be marks/question numbers.
            if _STANDALONE_NUMBER_RE.match(stripped):
                return False
            return True

    # Standalone numeric marks columns / page numbers are non-question content.
    # But keep 1-2 digit numbers as possible parser tokens (marks/question numbers).
    if _STANDALONE_NUMBER_RE.match(stripped):
        value = int(stripped)
        # 3-digit numbers are never question numbers/marks in KTU papers.
        if value >= 100:
            return True
        # 1-2 digit numbers are ambiguous (marks or question numbers) at line level.
        return False

    return False


def is_non_question_record(
    text: str,
    section: str | None = None,
    question_number: str | None = None,
) -> bool:
    """Return True when a parsed question record is actually non-question content.

    Uses record context (text/section/number) and is intentionally stricter than
    line filtering for obvious header leaks like a record whose text is just "Marks".
    """
    stripped = (text or "").strip()
    if not stripped:
        return True

    norm = _norm(stripped)
    if norm in NON_QUESTION_EXACT:
        return True

    # Direct pattern matches.
    for pat in NON_QUESTION_PATTERNS:
        if pat.match(stripped):
            return True

    # A record whose text is only a number is not a question.
    if re.fullmatch(r"\d{1,3}", stripped):
        return True

    # Very short non-alphabetic/metadata-like records.
    letters = re.findall(r"[A-Za-z]", stripped)
    if len(letters) < 3 and len(stripped) <= 20:
        # Allow short but real question fragments? unlikely; be conservative.
        # Keep things like "Q1" from being considered as content, but not real.
        if not re.search(r"[A-Za-z]{3,}", stripped):
            return True

    # Common leaked header phrases.
    if re.fullmatch(r"marks?\s*[:\-]?\s*", stripped, re.I):
        return True

    # Section-instruction leaks that sometimes get parsed as questions.
    if re.match(r"^\(?answer\s+(all|any|one|two|three|four|five)\b", stripped, re.I):
        return True
    if re.match(r"^each\s+question\s+carries\b", stripped, re.I):
        return True

    return False


def normalize_question_numbering(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize/annotate question numbering without blind renumbering.

    - Preserves original question_number and subquestion identifiers.
    - Detects duplicate (section, question_number, subquestion) identities.
    - Detects missing numbers within a section when numbering is numeric.
    - Adds review_flags; does not invent new question numbers.
    """
    if not records:
        return records

    seen: dict[tuple[str | None, str | None, str | None], int] = {}
    # First pass: mark duplicates.
    for rec in records:
        key = (
            rec.get("section"),
            str(rec.get("question_number")) if rec.get("question_number") is not None else None,
            rec.get("subquestion"),
        )
        seen[key] = seen.get(key, 0) + 1
    for rec in records:
        key = (
            rec.get("section"),
            str(rec.get("question_number")) if rec.get("question_number") is not None else None,
            rec.get("subquestion"),
        )
        if seen.get(key, 0) > 1:
            flags = list(rec.get("review_flags") or [])
            if "duplicate_question_number" not in flags:
                flags.append("duplicate_question_number")
            rec["review_flags"] = flags

    # Second pass: missing numeric numbers per section (only when clear).
    by_section: dict[str | None, list[int]] = {}
    for rec in records:
        section = rec.get("section")
        qn = rec.get("question_number")
        sub = rec.get("subquestion")
        # Only consider top-level numeric question numbers.
        if sub is not None:
            continue
        if qn is None:
            continue
        qn_str = str(qn).strip()
        if not qn_str.isdigit():
            continue
        by_section.setdefault(section, []).append(int(qn_str))

    missing_by_section: dict[str | None, set[int]] = {}
    for section, nums in by_section.items():
        if not nums:
            continue
        unique = sorted(set(nums))
        # Only flag gaps for reasonable sequences (avoid noisy flags).
        lo, hi = unique[0], unique[-1]
        if lo < 1 or hi > 200 or (hi - lo) > 50:
            continue
        expected = set(range(lo, hi + 1))
        missing = expected - set(unique)
        # Ignore gaps when sequence is tiny/unclear.
        if missing and len(unique) >= 3:
            missing_by_section[section] = missing

    for rec in records:
        section = rec.get("section")
        missing = missing_by_section.get(section)
        if not missing:
            continue
        # Flag records adjacent to a gap context by marking the section once via record flags.
        # We attach a single summary flag to the first record in that section.
        pass

    # Attach a section-level missing-number summary flag to the first record of sections with gaps.
    flagged_sections: set[str | None] = set()
    for rec in records:
        section = rec.get("section")
        missing = missing_by_section.get(section)
        if not missing or section in flagged_sections:
            continue
        flags = list(rec.get("review_flags") or [])
        summary = "missing_question_numbers:" + ",".join(str(n) for n in sorted(missing))
        if summary not in flags:
            flags.append(summary)
        rec["review_flags"] = flags
        flagged_sections.add(section)

    return records
