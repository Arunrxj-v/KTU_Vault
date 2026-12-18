"""Parse the official KTU 2019 B.Tech CSE curriculum (S1-S8) into subject rows.

The document lists each semester as a table of slots, course codes, titles, L-T-P,
hours and credits. Parsing is conservative: rows that do not match the table pattern
are skipped rather than guessed.
"""

import re
from dataclasses import dataclass
from pathlib import Path

import pymupdf

SEMESTER_HEADING = re.compile(
    r"SEMESTER\s+(I{1,3}|IV|V|VI{1,3}|VIII|\d)\b", re.I
)
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8}
COURSE_ROW = re.compile(
    r"([A-Z]{2,3})\s*(\d{3})\s+(.+?)\s+(\d\s*-\s*\d\s*-\s*\d)\s+\d+\s+(\d{1,2}|--)\b"
)


@dataclass
class CurriculumCourse:
    code: str
    name: str
    semester: int
    ltp: str
    credits: int | None
    category: str = "theory"

    @property
    def is_lab(self) -> bool:
        return self.ltp.replace(" ", "").endswith("-0") and not self.ltp.startswith("0-0-0")


def _semester_value(token: str) -> int | None:
    token = token.strip().upper()
    if token.isdigit():
        return int(token)
    return ROMAN.get(token)


def parse_curriculum(path: Path) -> list[CurriculumCourse]:
    doc = pymupdf.open(path)
    text = "\n".join(page.get_text() for page in doc)
    headings = list(SEMESTER_HEADING.finditer(text))
    courses: list[CurriculumCourse] = []
    seen: set[tuple[str, int]] = set()
    for i, heading in enumerate(headings):
        semester = _semester_value(heading.group(1))
        if semester is None:
            continue
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        section = re.sub(r"\s+", " ", text[heading.end():end])
        for match in COURSE_ROW.finditer(section):
            code = f"{match.group(1)}{match.group(2)}"
            name = re.sub(r"\s+", " ", match.group(3)).strip(" -")
            credits_raw = match.group(5)
            credits = int(credits_raw) if credits_raw.isdigit() else None
            if (code, semester) in seen or len(name) < 3:
                continue
            seen.add((code, semester))
            courses.append(CurriculumCourse(
                code=code, name=name, semester=semester,
                ltp=match.group(4).replace(" ", ""), credits=credits,
            ))
    return courses


if __name__ == "__main__":
    import sys

    rows = parse_curriculum(Path(sys.argv[1]))
    for semester in range(1, 9):
        items = [c for c in rows if c.semester == semester]
        print(f"S{semester}: {len(items)} courses")
        for c in items:
            print(f"   {c.code:8} {c.credits if c.credits is not None else '-':>2}  {c.name[:60]}")
