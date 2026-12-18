"""Parse official KTU curriculum PDFs into structured subject/syllabus data.

The KTU curriculum document contains: an index of subjects with page numbers, then a
section per subject with course metadata, module-wise syllabus, textbooks and the
end-semester examination pattern. Parsing is conservative: whatever cannot be reliably
identified is left empty rather than invented.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

INDEX_ROW = re.compile(
    r"(\d+)\s+([A-Z]{3})\s*(\d{3})\s+(.+?)\s+(\d\s*-\s*\d\s*-\s*\d)\s+([A-Za-z]{2,10})\s+(\d+)"
)
FOOTER = re.compile(r"\n\d+\s*\nCOMPUTER SCIENCE AND ENGINEERING\s*", re.I)


@dataclass
class ParsedModule:
    number: int
    title: str
    content: str


@dataclass
class ParsedSubject:
    code: str
    name: str
    page: int
    credits: int | None = None
    preamble: str = ""
    prerequisite: str = ""
    course_outcomes: str = ""
    assessment_pattern: str = ""
    exam_pattern: str = ""
    modules: list[ParsedModule] = field(default_factory=list)
    textbooks: str = ""
    reference_books: str = ""
    raw_text: str = ""


def _clean(text: str) -> str:
    text = FOOTER.sub("\n", text)
    text = text.replace("\u00ad", "")
    text = re.sub(r"[ \t]+", " ", text)
    return text.strip()


def extract_index(doc: pymupdf.Document) -> list[tuple[str, str, int]]:
    """Return (code, name, page) rows from the curriculum index pages."""
    rows: list[tuple[str, str, int]] = []
    for page in doc[:3]:
        flat = re.sub(r"\s+", " ", page.get_text())
        for m in INDEX_ROW.finditer(flat):
            code = f"{m.group(2)} {m.group(3)}"
            name = re.sub(r"\s+", " ", m.group(4)).strip()
            rows.append((code, name, int(m.group(7))))
    return rows


def _section(text: str, start: str, stops: list[str]) -> str:
    pattern = re.compile(re.escape(start).replace(r"\ ", r"\s*"), re.I)
    match = pattern.search(text)
    if not match:
        return ""
    rest = text[match.end():]
    end = len(rest)
    for stop in stops:
        stop_pattern = re.compile(re.escape(stop).replace(r"\ ", r"\s*"), re.I)
        stop_match = stop_pattern.search(rest)
        if stop_match and stop_match.start() < end:
            end = stop_match.start()
    return rest[:end].strip()


def parse_module_blocks(text: str) -> list[ParsedModule]:
    pattern = re.compile(
        r"Module\s*[-–—]?\s*(\d)\s*(?:[:(]\s*([^)\n]*?)\s*\)?)?(?=\s|$|\n)", re.I
    )
    found: dict[int, tuple[int, str]] = {}
    for m in pattern.finditer(text):
        number = int(m.group(1))
        title = (m.group(2) or "").strip()
        title = re.sub(r"\(\s*\d+\s*(hrs?|hours?)\s*\)", "", title, flags=re.I).strip()
        if number not in found:
            found[number] = (m.start(), title)
    ordered = sorted(found.items())
    modules = []
    for i, (number, (pos, title)) in enumerate(ordered):
        end = ordered[i + 1][1][0] if i + 1 < len(ordered) else len(text)
        block = text[pos:end]
        block = block.split("\n", 1)[1] if "\n" in block else ""
        for stop in ("Text Book", "Reference Materials", "Sample Course Level"):
            idx = block.find(stop)
            if idx >= 0:
                block = block[:idx]
        content = re.sub(r"\s+", " ", block).strip()
        modules.append(ParsedModule(number=number, title=title, content=content))
    return modules


def parse_subject_section(text: str, code: str, name: str, page: int) -> ParsedSubject:
    clean = _clean(text)
    subject = ParsedSubject(code=code, name=name, page=page, raw_text=clean)

    credits = re.search(
        r"Introduction\s+([A-Z]{2,5})\s+(\d)\s+(\d)\s+(\d)\s+(\d)\s+(20\d{2})", clean
    )
    if credits:
        subject.credits = int(credits.group(5))

    # Everything after the model question paper is example content, not syllabus.
    syllabus_scope = clean
    for marker in ("Model Question paper", "Model Question Paper",
                   "Sample Course Level Assessment Questions"):
        pos = syllabus_scope.find(marker)
        if pos >= 0:
            syllabus_scope = syllabus_scope[:pos]

    subject.preamble = re.sub(
        r"\s+", " ",
        _section(clean, "Preamble:", ["Prerequisite:", "Course Outcomes:"]),
    )
    subject.prerequisite = re.sub(
        r"\s+", " ",
        _section(clean, "Prerequisite:", ["Course Outcomes:"]),
    )
    subject.course_outcomes = _section(
        clean, "Course Outcomes:", ["Mapping of course outcomes"]
    )
    if not subject.course_outcomes:
        co_blocks = re.findall(
            r"(CO\d[\s#:]*\n?.*?)(?=CO\d|Mapping of course outcomes|Assessment Pattern|\Z)",
            clean, re.S | re.I,
        )
        subject.course_outcomes = "\n".join(b.strip() for b in co_blocks[:5]).strip()
    subject.assessment_pattern = _section(
        clean, "Assessment Pattern", ["Syllabus"]
    )
    subject.exam_pattern = _section(
        clean, "End Semester Examination Pattern:", ["Syllabus"]
    )
    if not subject.exam_pattern:
        subject.exam_pattern = _section(
            clean, "Mark Distribution", ["Syllabus"]
        )

    syllabus_start = syllabus_scope.find("Syllabus")
    syllabus_text = syllabus_scope[syllabus_start:] if syllabus_start >= 0 else syllabus_scope
    subject.modules = parse_module_blocks(syllabus_text)

    subject.textbooks = _section(
        syllabus_scope, "Text Book", ["Reference Materials"]
    )
    subject.reference_books = _section(
        syllabus_scope, "Reference Materials", []
    )
    return subject


def parse_curriculum_pdf(path: Path) -> list[ParsedSubject]:
    doc = pymupdf.open(path)
    index = extract_index(doc)
    subjects = []
    pages_by_start = sorted({row[2] for row in index})
    for code, name, start in index:
        later = [p for p in pages_by_start if p > start]
        end = (later[0] if later else len(doc) + 1) - 1
        end = min(end, len(doc))
        text = "\n".join(doc[i - 1].get_text() for i in range(start, end + 1))
        parsed = parse_subject_section(text, code, name, start)
        subjects.append(parsed)
    return subjects


if __name__ == "__main__":
    import sys

    for s in parse_curriculum_pdf(Path(sys.argv[1])):
        print(f"{s.code} | {s.name} | credits={s.credits} | modules={len(s.modules)} "
              f"| outcomes={len(s.course_outcomes)} chars")
