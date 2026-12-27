"""Parse KTU question-paper PDFs into structured question records.

Principles:
- Native PDF text is used when present; OCR is a fallback for image-only pages.
- Structure that cannot be read reliably is flagged (``needs_review`` + review_flags)
  instead of being silently invented.
- Marks are only inferred when the paper itself states the rule (e.g. "each question
  carries 3 marks"), and the inference is flagged.
"""

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path

import pymupdf

MODULE_HEADING = re.compile(r"^\s*Module\s*[-–—]?\s*(\d|I{1,3}V?|IV|V)\s*$", re.I)
QUESTION_START = re.compile(r"^\s*(\d{1,2})\s*[.)]?\s+")
SUBQ_START = re.compile(r"^\s*(\d{1,2})\s*[.)]?\s*([a-d])\s*[).]\s*")
SUBQ_ONLY = re.compile(r"^\s*([a-d])\s*[).]\s*")
PART_HEADING = re.compile(r"^\s*PART\s*([AB8])\b", re.I)
NOISE = re.compile(
    r"(Page\s*\d+\s*of\s*\d+|^\s*\d{0,4}[A-Z]{2,5}\d{6,}\s*$|APJ\s*ABDUL|Duration|"
    r"Course Code|Course Name|Max\.?\s*Marks|Reg No|Name\s*:|PAGES?\s*:|"
    r"B\.Tech\s*Degree|\(\s*Answer|^\s*\*\*\*\s*$|^\s*Res\s*No|"
    r"Semester|Examination\s+[A-Z][a-z]+\s+\d{4})", re.I
)
INSTRUCTION = re.compile(
    r"^\s*\(?\s*(Answer|Each question|Students should|All questions|"
    r"Maximum|No\.? of questions|Time)", re.I
)
CONTINUATION_END = re.compile(
    r"(,|;|:|-|–|and|or|of|the|with|for|in|to|from|by|is|are|as|using|"
    r"following|below|above|respectively|\()\s*$", re.I
)
SUBPART_ONLY = re.compile(r"^\s*(\(?[ivx]+\)|\(?[a-d]\))\s", re.I)
QUESTION_BOUNDARY = re.compile(
    r"(?<=[?.!])\s+(?=(?:Draw|Explain|What|Define|Discuss|Compare|Differentiate|List|"
    r"Mention|State|Write|Describe|Illustrate|Identify|Name|Classify|How|Why|Give|Show|"
    r"Derive|Prove|Calculate|Find|Determine|Design|Construct|Justify|Analyse|Analyze|"
    r"Consider|If)\b)"
)
STARTS_WITH_STARTER = re.compile(
    r"^(Draw|Explain|What|Define|Discuss|Compare|Differentiate|List|Mention|State|Write|"
    r"Describe|Illustrate|Identify|Name|Classify|How|Why|Give|Show|Derive|Prove|Calculate|"
    r"Find|Determine|Design|Construct|Justify|Analyse|Analyze|Consider)\b", re.I
)

ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}


@dataclass
class ParsedQuestion:
    section: str | None
    question_number: str
    subquestion: str | None
    choice_group: str | None
    text: str
    marks: int | None
    module_number: int | None
    question_type: str
    source_page: int
    review_flags: list[str] = field(default_factory=list)
    figure_pages: list[int] = field(default_factory=list)
    bbox: list | dict | None = None
    ocr_confidence: float | None = None
    marks_source: str | None = None
    extraction_version: str | None = None
    needs_review: bool = False


@dataclass
class ParsedPaper:
    subject_code: str | None
    subject_name: str | None
    exam_month: str | None
    exam_year: int | None
    duration_minutes: int | None
    max_marks: int | None
    part_a_declared_marks: int | None
    part_b_declared_marks: int | None
    questions: list[ParsedQuestion]
    review_flags: list[str]
    page_count: int
    text_quality: str
    source_checksum: str


def _normalize(text: str) -> str:
    text = text.replace("\u00ad", "").replace("\uf0b7", "•")
    text = re.sub(r"[ \t]+", " ", text)
    return "\n".join(line.rstrip() for line in text.splitlines())


def _clean_question_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s{2,}", " ", text)
    return text


def _quality_score(text: str) -> str:
    words = re.findall(r"[A-Za-z]{2,}", text)
    if len(words) < 20:
        return "ocr"
    garbage = len(re.findall(r"[^\w\s.,;:()\[\]{}\-–—/\\%+=<>*'\"]", text))
    ratio = garbage / max(1, len(text))
    return "native_noisy" if ratio > 0.02 else "native"


COMMON_ENGLISH = {
    "the", "and", "of", "is", "a", "to", "in", "for", "with", "what", "explain",
    "module", "part", "marks", "question", "answer", "write", "find", "consider",
    "number", "paper", "pages", "university", "course", "code", "name", "max",
    "duration", "hours", "how", "why", "define", "draw", "describe", "compare",
    "differentiate", "list", "state", "give", "show", "calculate", "determine",
    "design", "if", "by", "from", "on", "be", "are", "was", "that", "this", "it",
    "as", "at", "or", "an", "which", "using", "following", "any", "all",
}


def _english_ratio(text: str) -> float:
    words = re.findall(r"[A-Za-z]{2,}", text)
    if not words:
        return 0.0
    hits = sum(1 for w in words if w.lower() in COMMON_ENGLISH)
    return hits / len(words)


def _looks_unusable(text: str) -> bool:
    """Detect pages whose text layer is mirrored/rotated OCR gibberish.

    Such pages still contain many letter tokens but almost no English function
    words, so OCR on the rendered page is likely to be better than the layer.
    """
    words = re.findall(r"[A-Za-z]{2,}", text)
    if len(words) < 15:
        return True
    return _english_ratio(text) < 0.05


def _extract_text(path: Path, doc: pymupdf.Document, *,
                  use_ocr: bool = True,
                  force_ocr: bool = False) -> tuple[list[str], str, list[str]]:
    """Return (page texts, overall quality, review flags).

    Native text is preferred. OCR is applied page-by-page only when a page has no
    usable text layer (or when a retry is forced because the structure was
    incomplete), and the result is flagged as machine transcription.
    """
    pages = [p.get_text() for p in doc]
    flags: list[str] = []
    ocr_used = False
    if use_ocr:
        needs_ocr = (
            list(range(1, len(pages) + 1)) if force_ocr
            else [
                i + 1 for i, text in enumerate(pages)
                if _looks_unusable(text)
            ]
        )
        if needs_ocr:
            try:
                from ingestion.ocr import ocr_pdf

                ocr_pages = ocr_pdf(path, pages=needs_ocr)
                for number, page in ocr_pages.items():
                    pages[number - 1] = page.text
                    ocr_used = True
                    if page.low_confidence:
                        flags.append(f"ocr_low_confidence_page_{number}")
            except Exception as exc:  # OCR is best-effort; never invent text
                flags.append(f"ocr_failed:{type(exc).__name__}")
    quality = _quality_score("\n".join(pages))
    if ocr_used and quality == "ocr":
        quality = "ocr"
    return pages, quality, flags


def _module_value(token: str) -> int | None:
    if token.isdigit():
        return int(token)
    return ROMAN.get(token.upper())


def _header(pages: list[str]) -> dict:
    first = "\n".join(pages[:2])
    info: dict = {
        "subject_code": None, "subject_name": None, "exam_month": None,
        "exam_year": None, "duration_minutes": None, "max_marks": None,
        "part_a_declared_marks": None, "part_b_declared_marks": None,
        "review_flags": [],
    }
    m = re.search(r"Course\s*Code\s*[:;]?\s*([A-Z]{3})\s*(\d{3})", first, re.I)
    if m:
        info["subject_code"] = f"{m.group(1).upper()}{m.group(2)}"
    m = re.search(r"Course\s*Name\s*[:;]?\s*([A-Za-z0-9 &.,\-]+)", first, re.I)
    if m:
        info["subject_name"] = m.group(1).strip().title()
    m = re.search(r"Examination\s+([A-Za-z]+)\s+(\d{4})", first, re.I)
    if m:
        info["exam_month"] = m.group(1).title()
        info["exam_year"] = int(m.group(2))
    m = re.search(r"Duration\s*[:;]?\s*(\d)\s*(?:Hours|Hrs|H)", first, re.I)
    if m:
        info["duration_minutes"] = int(m.group(1)) * 60
    m = re.search(r"Max\.?\s*Marks\s*[:;]?\s*(\d{2,3})", first, re.I)
    if m:
        info["max_marks"] = int(m.group(1))
    else:
        info["review_flags"].append("max_marks_unreadable")
    m = re.search(r"PART\s*A.*?carries\s*(\d{1,2})\s*marks", first, re.I | re.S)
    if m:
        info["part_a_declared_marks"] = int(m.group(1))
    m = re.search(r"PART\s*B.*?carries\s*(\d{1,2})\s*marks", first, re.I | re.S)
    if m:
        info["part_b_declared_marks"] = int(m.group(1))
    return info


def _classify(text: str) -> str:
    low = text.lower()
    if re.search(r"\b(draw|diagram|illustrate|figure|sketch)\b", low):
        return "diagram"
    if "program" in low or re.search(r"\b(write|implement)\b.*\b(code|algorithm)\b", low):
        return "program"
    if re.search(r"\b(calculate|determine|find|compute|solve|evaluate)\b", low) \
            and re.search(r"\d", text):
        return "numerical"
    return "theory"


def _extract_marks(text: str, *, allow_midline: bool) -> tuple[str, int | None, bool]:
    """Return (text, marks, position_uncertain)."""
    m = re.search(r"(?:^|\s)(\d{1,2})\s*['\"‘’“”]*[.;:]?\s*$", text)
    if m and 1 <= int(m.group(1)) <= 20:
        return text[: m.start()].rstrip(), int(m.group(1)), False
    if allow_midline:
        candidates = list(re.finditer(r"\s(\d{1,2})\s+([a-z])", text))
        for cand in reversed(candidates):
            value = int(cand.group(1))
            if 3 <= value <= 14 and cand.start() > 25:
                cleaned = (text[: cand.start()] + " " + text[cand.start() + len(cand.group(0)) - len(cand.group(2)):]).strip()
                return cleaned, value, True
    return text, None, False


def _split_subquestion(text: str) -> tuple[str | None, str]:
    m = SUBQ_START.match(text)
    if m:
        return m.group(2), text[m.end():].strip()
    return None, text


def _iter_lines(pages: list[str]) -> list[tuple[int, str]]:
    from ingestion.non_question_detection import is_non_question_line

    out: list[tuple[int, str]] = []
    for page_no, page_text in enumerate(pages, start=1):
        for line in _normalize(page_text).splitlines():
            stripped = line.strip()
            if not stripped or NOISE.search(stripped) or INSTRUCTION.match(stripped):
                continue
            if is_non_question_line(stripped) and not PART_HEADING.match(stripped) and not MODULE_HEADING.match(stripped):
                continue
            letters = len(re.findall(r"[A-Za-z]", stripped))
            if re.fullmatch(r"[-–—•.\s]+", stripped):
                continue
            if letters < 3 and not re.fullmatch(r"\d{1,2}", stripped):
                continue  # OCR junk or marks line handled separately
            out.append((page_no, stripped))
    return out


def _is_non_question_record(text: str) -> bool:
    from ingestion.non_question_detection import is_non_question_record

    return is_non_question_record(text)


def parse_paper_pdf(path: Path, *, use_ocr: bool = True) -> ParsedPaper:
    """Parse a paper, retrying with full-page OCR when the structure is incomplete."""
    result = _parse_once(path, use_ocr=use_ocr, force_ocr=False)
    part_a = sum(1 for q in result.questions if q.section == "Part A")
    part_b = sum(1 for q in result.questions if q.section == "Part B")
    if use_ocr and (part_a < 8 or part_b < 10):
        retry = _parse_once(path, use_ocr=True, force_ocr=True)
        retry_a = sum(1 for q in retry.questions if q.section == "Part A")
        retry_b = sum(1 for q in retry.questions if q.section == "Part B")
        if (retry_a + retry_b) > (part_a + part_b):
            retry.review_flags.append("ocr_retry_used")
            return retry
    return result


def _parse_once(path: Path, *, use_ocr: bool, force_ocr: bool) -> ParsedPaper:
    doc = pymupdf.open(path)
    pages, quality, ocr_flags = _extract_text(
        path, doc, use_ocr=use_ocr, force_ocr=force_ocr
    )
    header = _header(pages)
    checksum = hashlib.sha256(path.read_bytes()).hexdigest()
    lines = _iter_lines(pages)

    questions: list[ParsedQuestion] = []
    flags: list[str] = list(header["review_flags"]) + ocr_flags
    section: str | None = None
    module: int | None = None
    pending_choice: str | None = None
    current: ParsedQuestion | None = None
    part_a_counter = 0

    def finalize() -> None:
        nonlocal current
        if current is None:
            return
        current.text = _clean_question_text(current.text)
        if not current.text or _is_non_question_record(current.text):
            current = None
            return
        questions.append(current)
        current = None

    def start(section_name: str, number: str, subq: str | None, body: str,
              page: int, module_number: int | None) -> None:
        nonlocal current
        finalize()
        body, marks, uncertain = _extract_marks(
            body, allow_midline=section_name == "Part B"
        )
        q = ParsedQuestion(
            section=section_name, question_number=str(number), subquestion=subq,
            choice_group=None, text=body, marks=marks,
            module_number=module_number if section_name == "Part B" else None,
            question_type=_classify(body), source_page=page,
        )
        if uncertain:
            q.review_flags.append("marks_position_uncertain")
        current = q

    for index in range(len(lines)):
        page_no, line = lines[index]
        # Part heading, possibly with trailing content on the same line.
        part_match = PART_HEADING.match(line)
        if part_match:
            finalize()
            section = "Part A" if part_match.group(1).upper() == "A" else "Part B"
            module = None
            pending_choice = None
            remainder = line[part_match.end():].strip()
            if remainder:
                lines.insert(index + 1, (page_no, remainder))
            continue
        if section is None:
            continue
        module_match = MODULE_HEADING.match(line)
        if module_match:
            module = _module_value(module_match.group(1))
            continue
        if line.lower() == "or":
            if current is not None:
                pending_choice = f"M{current.module_number or module or 0}-OR"
            elif questions:
                pending_choice = f"M{questions[-1].module_number or module or 0}-OR"
            continue
        if re.fullmatch(r"[-–—*.\s]+", line):
            continue

        subq_match = SUBQ_START.match(line)
        subq_only = SUBQ_ONLY.match(line)
        number_match = QUESTION_START.match(line)

        if section == "Part A":
            boundary_matches = list(QUESTION_BOUNDARY.finditer(line))
            # Also detect a second question starter after an inline marks token,
            # e.g. "2. Explain OSI model. 3 Explain routing in networks. 3".
            for m in re.finditer(r"\b\d{1,2}\s+(?=(?:Draw|Explain|What|Define|Discuss|Compare|"
                                 r"Differentiate|List|Mention|State|Write|Describe|Illustrate|"
                                 r"Identify|Name|Classify|How|Why|Give|Show|Derive|Prove|"
                                 r"Calculate|Find|Determine|Design|Construct|Justify|Analyse|"
                                 r"Analyze|Consider|If)\b)", line):
                if m.start() > 0 and not any(abs(m.start() - bm.start()) <= 1 for bm in boundary_matches):
                    boundary_matches.append(m)
            boundary_matches.sort(key=lambda m: m.start())
            segments = QUESTION_BOUNDARY.split(line)
            if boundary_matches and current is not None:
                segments = []
                last = 0
                for m in boundary_matches:
                    segments.append(line[last:m.start()])
                    last = m.start()
                segments.append(line[last:])
                first = segments[0]
                current.text += " " + first
                current.text, marks, _ = _extract_marks(current.text, allow_midline=False)
                if marks is not None:
                    current.marks = current.marks or marks
                for segment in segments[1:]:
                    if not segment.strip():
                        continue
                    seg_explicit = QUESTION_START.match(segment.strip())
                    if seg_explicit:
                        seg_number = seg_explicit.group(1)
                        seg_body = segment.strip()[seg_explicit.end():]
                    else:
                        part_a_counter += 1
                        seg_number = str(part_a_counter)
                        seg_body = segment.strip()
                        current.review_flags.append("question_number_inferred")
                    start(section, seg_number, None, seg_body, page_no, None)
                    current.review_flags.append("split_from_merged_ocr_line")
                continue
            if re.fullmatch(r"\d{1,2}", line) and current is not None and current.marks is None:
                current.marks = int(line)
                continue
            explicit = bool(number_match) and not subq_match
            previous_complete = bool(re.search(r"(?:^|\s)\d{1,2}\s*$", current.text)) if current else True
            starter = bool(STARTS_WITH_STARTER.match(line))
            continuation_phrase = bool(
                current is not None
                and re.match(
                    r"^(?:give\s+reasons?|justify(?:\s+it)?|explain\s+why|state\s+why|why\?)(?:\s*[.?!])?\s*(?:\d{1,2})?\s*$",
                    line,
                    re.I,
                )
            )
            continues = (
                current is not None
                and not explicit
                and not starter
                and (
                    bool(CONTINUATION_END.search(current.text))
                    or bool(SUBPART_ONLY.match(line))
                    or line[:1].islower()
                    or continuation_phrase
                )
            )
            if current is None or explicit:
                starts_new = True
            elif continuation_phrase:
                starts_new = False
            elif continues:
                starts_new = False
            elif starter:
                starts_new = True
            else:
                starts_new = previous_complete or current.marks is not None or (
                    line[:1].isupper() and len(current.text) > 25
                )
            if starts_new:
                number = number_match.group(1) if explicit else str(part_a_counter + 1)
                body = line[number_match.end():] if explicit else line
                start(section, number, None, body, page_no, None)
                part_a_counter += 1
                if not explicit:
                    current.review_flags.append("question_number_inferred")
            else:
                current.text += " " + line
                current.text, marks, _ = _extract_marks(current.text, allow_midline=False)
                if marks is not None:
                    current.marks = marks
                    if "question_number_inferred" in current.review_flags:
                        current.review_flags.remove("question_number_inferred")
            continue

        # Part B
        if subq_match:
            number, subq = subq_match.group(1), subq_match.group(2)
            body = line[subq_match.end():]
            start(section, number, subq, body, page_no, module)
        elif subq_only and current is not None:
            # a new sub-question of the current question number
            number = current.question_number
            body = line[subq_only.end():]
            start(section, number, subq_only.group(1), body, page_no, module)
        elif number_match and len(line) > 8 and not line[
            number_match.end():].lower().startswith(("marks", "hours")):
            number = number_match.group(1)
            body = line[number_match.end():]
            subq, body = _split_subquestion(body)
            start(section, number, subq, body, page_no, module)
        elif current is not None:
            current.text += " " + line
            current.text, marks, uncertain = _extract_marks(
                current.text, allow_midline=True
            )
            if marks is not None and current.marks is None:
                current.marks = marks
                if uncertain:
                    current.review_flags.append("marks_position_uncertain")
            elif marks is not None and current.marks is not None:
                # keep the numeric token in the text if we already have marks
                current.text = current.text.rstrip() + f" {marks}"
    finalize()

    for q in questions:
        if q.choice_group is None and pending_choice:
            q.choice_group = pending_choice
            pending_choice = None

    # Assign OR choice groups by module: the second question of each module pair.
    part_b = [q for q in questions if q.section == "Part B"]
    seen_numbers: dict[str, list[ParsedQuestion]] = {}
    for q in part_b:
        seen_numbers.setdefault(q.question_number, []).append(q)
    groups_by_module: dict[int, list[str]] = {}
    for number, group in seen_numbers.items():
        mod = group[0].module_number
        if mod is not None:
            groups_by_module.setdefault(mod, []).append(number)
    for mod, numbers in groups_by_module.items():
        if len(numbers) >= 2:
            for number in numbers[1:]:
                for q in seen_numbers[number]:
                    if q.choice_group is None:
                        q.choice_group = f"M{mod}-OR"

    # Marks inference from the paper's own stated rules.
    for q in questions:
        if q.marks is None:
            if q.section == "Part A" and header["part_a_declared_marks"]:
                q.marks = header["part_a_declared_marks"]
                q.review_flags.append("marks_inferred_from_instructions")
            elif q.section == "Part B":
                q.review_flags.append("marks_missing")

    # Fill a missing sub-question mark from the 14-mark question total.
    for number, group in seen_numbers.items():
        if len(group) == 2 and sum((q.marks or 0) for q in group) < 14:
            known = [q for q in group if q.marks]
            missing = [q for q in group if q.marks is None]
            if len(known) == 1 and missing:
                missing[0].marks = max(0, 14 - (known[0].marks or 0))
                missing[0].review_flags.append("marks_inferred_from_total")

    part_a = [q for q in questions if q.section == "Part A"]
    if not part_a:
        flags.append("part_a_not_detected")
    elif len(part_a) != 10:
        flags.append(f"part_a_count_{len(part_a)}")
    if not part_b:
        flags.append("part_b_not_detected")

    max_marks = header["max_marks"]
    if max_marks is None and part_a and part_b:
        modules = sorted({q.module_number for q in part_b if q.module_number})
        b_total = 0
        for m in modules:
            per_question: dict[str, int] = {}
            for q in part_b:
                if q.module_number == m:
                    per_question[q.question_number] = (
                        per_question.get(q.question_number, 0) + (q.marks or 0)
                    )
            b_total += max(per_question.values()) if per_question else 0
        a_total = sum(q.marks or 0 for q in part_a)
        if modules and b_total and a_total:
            max_marks = a_total + b_total
            flags.append("max_marks_derived_from_structure")
    if quality != "native":
        flags.append("ocr_text_noisy")

    return ParsedPaper(
        subject_code=header["subject_code"],
        subject_name=header["subject_name"],
        exam_month=header["exam_month"],
        exam_year=header["exam_year"],
        duration_minutes=header["duration_minutes"],
        max_marks=max_marks,
        part_a_declared_marks=header["part_a_declared_marks"],
        part_b_declared_marks=header["part_b_declared_marks"],
        questions=questions,
        review_flags=flags,
        page_count=len(doc),
        text_quality=quality,
        source_checksum=checksum,
    )


def _handle_remainder(remainder: str, section: str, page_no: int,
                      lines: list[tuple[int, str]]) -> None:
    """Part heading lines sometimes carry the first question on the same line.

    We cannot easily re-inject into the loop, so the remainder is normalized back
    into the line list by appending a synthetic entry at the current position.
    """
    lines.append((page_no, remainder))
