"""Tolerant KTU paper parser for OCR-recovered papers.

Reuses the project's text extraction and metadata helpers, but handles papers
where question numbers sit on their own line (common in OCR output) and where
the first page has no usable number sequence.
"""

import hashlib
import re
from pathlib import Path

import pymupdf

from ingestion.non_question_detection import is_non_question_line
from ingestion.question_parser import (
    MODULE_HEADING,
    PART_HEADING,
    QUESTION_START,
    SUBQ_ONLY,
    SUBQ_START,
    ParsedPaper,
    ParsedQuestion,
    _classify,
    _clean_question_text,
    _extract_marks,
    _extract_text,
    _header,
    _iter_lines,
    _module_value,
    _split_subquestion,
)

STARTER = re.compile(
    r"^(Draw|Explain|What|Define|Discuss|Compare|Differentiate|List|Mention|State|"
    r"Write|Describe|Illustrate|Identify|Name|Classify|How|Why|Give|Show|Derive|Prove|"
    r"Calculate|Find|Determine|Design|Construct|Justify|Analyse|Analyze|Consider|"
    r"Examine|Apply|Establish|Prepare|Develop|Designate|Outline|Summarize|Summarise|"
    r"Sketch|Demonstrate|Evaluate|Formulate|Solve|Compute|Discuss|Elaborate|Create)\b",
    re.I,
)
BARE_NUMBER = re.compile(r"^\s*(\d{1,2})\s*$")
MARKS_ONLY = re.compile(r"^\s*\(\s*(\d{1,2})\s*\)\s*$")
TRAILING_MARKS = re.compile(r"\(\s*(\d{1,2})\s*\)\s*$")
NOISE_LINE = re.compile(
    r"^(Marks?|Max\.?\s*Marks|Duration|Pages?|Reg No\.?|Name|PART\s*[AB]|"
    r"Answer all questions.*|Answer any.*|Module\s*[-–]?\s*\d+.*)$", re.I
)


def _is_marks_only(line: str) -> int | None:
    match = MARKS_ONLY.match(line)
    if match and 1 <= int(match.group(1)) <= 20:
        return int(match.group(1))
    return None


PART_ANY = re.compile(r"^\s*PART\s*([A-E8])?\s*$", re.I)


def resolve_part(heading: str, following_line: str) -> str:
    """Map a part heading (which may be split from its letter) to a section name."""
    letter = (heading or "").strip().upper()
    if letter.startswith("PART"):
        letter = letter[4:].strip()
    if letter == "8":
        letter = "B"
    if not letter:
        low = following_line.lower()
        letter = "A" if ("answer all" in low or "all questions" in low) else "B"
    if letter == "A":
        return "Part A"
    if letter == "B":
        return "Part B"
    return f"Part {letter}"


def _start(section: str, number: str, subq: str | None, body: str, page: int,
           module: int | None, flags: list[str]) -> ParsedQuestion:
    trailing = TRAILING_MARKS.search(body)
    if trailing and 1 <= int(trailing.group(1)) <= 20:
        marks = int(trailing.group(1))
        body = body[:trailing.start()].strip()
        uncertain = False
    else:
        body, marks, uncertain = _extract_marks(body, allow_midline=False)
    q = ParsedQuestion(
        section=section,
        question_number=str(number),
        subquestion=subq,
        choice_group=None,
        text=body,
        marks=marks,
        module_number=module if section == "Part B" else None,
        question_type=_classify(body),
        source_page=page,
    )
    if uncertain:
        q.review_flags.append("marks_position_uncertain")
    return q


def parse_clean_paper(path: Path) -> ParsedPaper:
    doc = pymupdf.open(path)
    pages, quality, ocr_flags = _extract_text(path, doc, use_ocr=True)
    header = _header(pages)
    lines = _iter_lines(pages)
    checksum = hashlib.sha256(path.read_bytes()).hexdigest()

    questions: list[ParsedQuestion] = []
    flags: list[str] = list(header["review_flags"]) + ocr_flags + ["clean_rebuild_parser"]
    section: str | None = None
    module: int | None = None
    current: ParsedQuestion | None = None
    pending_number: str | None = None
    pending_part: str | None = None
    part_a_counter = 0

    def finalize() -> None:
        nonlocal current
        if current is None:
            return
        current.text = _clean_question_text(current.text)
        if current.text and not NOISE_LINE.match(current.text):
            questions.append(current)
        current = None

    def begin(section_name: str, number: str, subq: str | None, body: str,
              page: int, module_number: int | None) -> None:
        nonlocal current
        finalize()
        current = _start(section_name, number, subq, body, page, module_number, flags)

    for page_no, line in lines:
        part_any = PART_ANY.match(line)
        if pending_part is not None:
            section = resolve_part(pending_part, line)
            module = None
            pending_number = None
            pending_part = None
            finalize()
        elif part_any:
            finalize()
            letter = part_any.group(1) or ""
            if letter:
                section = resolve_part(letter, line)
                module = None
                pending_number = None
            else:
                pending_part = ""
            continue
        if section is None:
            continue
        if MODULE_HEADING.match(line):
            module = _module_value(MODULE_HEADING.match(line).group(1))
            finalize()
            continue
        if NOISE_LINE.match(line) or is_non_question_line(line):
            continue
        bare = BARE_NUMBER.match(line)
        marks_only = _is_marks_only(line)
        if marks_only is not None and current is not None:
            if current.marks is None:
                current.marks = marks_only
            continue
        if bare and section == "Part B":
            pending_number = bare.group(1)
            finalize()
            continue
        if line.lower() == "or":
            if current is not None:
                current.choice_group = f"M{current.module_number or module or 0}-OR"
            continue

        if section == "Part A":
            explicit = bool(QUESTION_START.match(line)) and not SUBQ_START.match(line)
            if bare:
                finalize()
                pending_number = bare.group(1)
                continue
            if pending_number:
                begin(section, pending_number, None, line, page_no, None)
                pending_number = None
                part_a_counter += 1
                continue
            if current is None or explicit:
                if explicit:
                    number = QUESTION_START.match(line).group(1)
                    body = line[QUESTION_START.match(line).end():]
                else:
                    number = part_a_counter + 1
                    body = line
                begin(section, str(number), None, body, page_no, None)
                part_a_counter += 1
                if not explicit:
                    current.review_flags.append("question_number_inferred")
                continue
            starts_new = bool(STARTER.match(line)) or (
                line[:1].isupper()
                and len(current.text) > 20
                and not current.text.rstrip().endswith(
                    (",", "and", "or", "of", "the", "with", "for", "in", "to",
                     "from", "by", "is", "are", "as", "using")
                )
            )
            if starts_new:
                begin(section, str(part_a_counter + 1), None, line, page_no, None)
                part_a_counter += 1
                current.review_flags.append("question_number_inferred")
            else:
                current.text += " " + line
                current.text, marks, _ = _extract_marks(current.text, allow_midline=False)
                if marks is not None:
                    current.marks = current.marks or marks
            continue

        # Part B
        subq_match = SUBQ_START.match(line)
        subq_only = SUBQ_ONLY.match(line)
        number_match = QUESTION_START.match(line)
        if subq_match:
            number, subq = subq_match.group(1), subq_match.group(2)
            begin(section, number, subq, line[subq_match.end():], page_no, module)
            pending_number = None
        elif subq_only and current is not None:
            begin(section, current.question_number, subq_only.group(1),
                  line[subq_only.end():], page_no, module)
        elif pending_number:
            subq, body = _split_subquestion(line)
            begin(section, pending_number, subq, body, page_no, module)
            pending_number = None
        elif number_match and len(line) > 8 and not line[
                number_match.end():].lower().startswith(("marks", "hours")):
            number = number_match.group(1)
            subq, body = _split_subquestion(line[number_match.end():])
            begin(section, number, subq, body, page_no, module)
            pending_number = None
        elif current is not None:
            current.text += " " + line
            current.text, marks, uncertain = _extract_marks(current.text, allow_midline=False)
            if marks is not None and current.marks is None:
                current.marks = marks
                if uncertain:
                    current.review_flags.append("marks_position_uncertain")
        else:
            # A stray continuation before any numbered question.
            if STARTER.match(line) or len(line) > 30:
                begin(section, str(len(questions) + 1), None, line, page_no, module)
                current.review_flags.append("question_number_inferred")
    finalize()

    for q in questions:
        if q.section == "Part A" and q.marks is None and header["part_a_declared_marks"]:
            q.marks = header["part_a_declared_marks"]
            q.review_flags.append("marks_inferred_from_instructions")
    part_a = [q for q in questions if q.section == "Part A"]
    part_b = [q for q in questions if q.section == "Part B"]
    if not part_a:
        flags.append("part_a_not_detected")
    elif len(part_a) != 10:
        flags.append(f"part_a_count_{len(part_a)}")
    if not part_b:
        flags.append("part_b_not_detected")
    if quality != "native":
        flags.append("ocr_text_noisy")

    return ParsedPaper(
        subject_code=header["subject_code"],
        subject_name=header["subject_name"],
        exam_month=header["exam_month"],
        exam_year=header["exam_year"],
        duration_minutes=header["duration_minutes"],
        max_marks=header["max_marks"],
        part_a_declared_marks=header["part_a_declared_marks"],
        part_b_declared_marks=header["part_b_declared_marks"],
        questions=questions,
        review_flags=flags,
        page_count=len(doc),
        text_quality=quality,
        source_checksum=checksum,
    )
