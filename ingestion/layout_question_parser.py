"""Layout-aware KTU question-paper parser.

Uses PyMuPDF word/line geometry (native text) and falls back to
``ingestion.ocr.ocr_page`` for image-only pages. Printed question numbers in
the left margin are preserved; continuation lines are grouped to the nearest
preceding numbered marker using geometry; marks are taken from ``(N)`` tokens
or section instructions; uncertain rows are flagged instead of being silently
invented.
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any

import pymupdf

from ingestion.question_parser import (
    ParsedPaper,
    ParsedQuestion,
    _classify,
    _clean_question_text,
    _header,
    _looks_unusable,
    _module_value,
)
from ingestion.ocr import ocr_page

PART_RE = re.compile(r"PART\s*([A-E8])", re.I)
MODULE_RE = re.compile(r"Module\s*[-\u2013\u2014]?\s*([I1lV]{1,4}|\d+)", re.I)
MARK_TOKEN = re.compile(r"\(\s*(\d{1,2})\s*\)")
SUBPART_RE = re.compile(r"^(\d{1,2})?\s*([a-d])\)\s*(.*)", re.I)
NOISE_RE = re.compile(
    r"(Page\s*\d+\s*of\s*\d+|Reg\s*No|Course\s*Code|Course\s*Name|Max\.?\s*Marks|"
    r"Duration|Answer\s+all|Answer\s+any|^\s*Marks\s*$|^\s*\*\*\*\s*$)",
    re.I,
)


def _norm_module_token(token: str) -> int | None:
    token = token.strip()
    if token.isdigit():
        return int(token)
    token = token.replace("1", "I").replace("l", "I")
    return _module_value(token)


def _normalize_number_token(text: str) -> str | None:
    text = (text or "").strip().strip(".()[]")
    out: list[str] = []
    for ch in text:
        if ch.isdigit():
            out.append(ch)
        elif ch in ("I", "l", "t", "|", "T"):
            out.append("1")
        elif ch in ("J",):
            out.append("3")
        elif ch in ("g", "G"):
            out.append("9")
        elif ch in ("O", "o"):
            out.append("0")
        elif ch in ("S", "s"):
            out.append("5")
        elif ch in ("B",):
            out.append("8")
        elif ch.isspace() or ch in ("'", "`", ".", ",", "-"):
            continue
        else:
            return None
    if not out:
        return None
    num = "".join(out)
    if not num.isdigit():
        return None
    value = int(num)
    if 1 <= value <= 30:
        return str(value)
    return None


def _parse_marker(text: str) -> tuple[str | None, str | None]:
    text = (text or "").strip()
    m = re.match(r"^(\S+)", text, re.I)
    if not m:
        return None, None
    num = _normalize_number_token(m.group(1))
    if num is None:
        m2 = re.match(r"^(\d{1,2})([a-d])", text, re.I)
        if m2:
            n = _normalize_number_token(m2.group(1))
            if n is not None:
                return n, m2.group(2).lower()
        return None, None
    sm = re.search(r"\b([a-d])\)", text, re.I)
    subq = sm.group(1).lower() if sm else None
    return num, subq


def _native_lines(page: pymupdf.Page, page_no: int) -> list[dict[str, Any]]:
    pw = float(page.rect.width)
    ph = float(page.rect.height)
    out: list[dict[str, Any]] = []
    left_band = pw * 0.22
    for block in (page.get_text("dict") or {}).get("blocks", []):
        if block.get("type") != 0:
            continue
        for ln in block.get("lines", []):
            spans = ln.get("spans", [])
            if not spans:
                continue
            # Split leading/inline number-marker spans from text spans.
            text_spans: list[dict[str, Any]] = []
            for sp in spans:
                stext = (sp.get("text") or "").strip()
                if stext and sp["bbox"][0] < left_band and _normalize_number_token(stext) is not None:
                    # emit marker line for this span
                    sx0, sy0, sx1, sy1 = sp["bbox"]
                    out.append(
                        {
                            "page": page_no,
                            "text": stext,
                            "bbox": [float(sx0), float(sy0), float(sx1), float(sy1)],
                            "conf": 1.0,
                            "page_width": pw,
                            "page_height": ph,
                        }
                    )
                else:
                    text_spans.append(sp)
            if text_spans:
                tx0 = min(s["bbox"][0] for s in text_spans)
                ty0 = min(s["bbox"][1] for s in text_spans)
                tx1 = max(s["bbox"][2] for s in text_spans)
                ty1 = max(s["bbox"][3] for s in text_spans)
                ttext = "".join(s.get("text", "") for s in text_spans).strip()
                if ttext:
                    out.append(
                        {
                            "page": page_no,
                            "text": ttext,
                            "bbox": [float(tx0), float(ty0), float(tx1), float(ty1)],
                            "conf": 1.0,
                            "page_width": pw,
                            "page_height": ph,
                        }
                    )
    return out


def _ocr_lines(ocr_pg, page_no: int, page: pymupdf.Page) -> list[dict[str, Any]]:
    pw = float(page.rect.width)
    ph = float(page.rect.height)
    scale = 72.0 / 220.0
    out: list[dict[str, Any]] = []
    for ln in ocr_pg.lines:
        text = (ln.text or "").strip()
        if not text:
            continue
        xs = [p[0] for p in ln.box]
        ys = [p[1] for p in ln.box]
        out.append(
            {
                "page": page_no,
                "text": text,
                "bbox": [
                    float(min(xs) * scale),
                    float(min(ys) * scale),
                    float(max(xs) * scale),
                    float(max(ys) * scale),
                ],
                "conf": float(ln.confidence),
                "page_width": pw,
                "page_height": ph,
            }
        )
    return out


def _is_noise(text: str) -> bool:
    from ingestion.non_question_detection import is_non_question_line

    t = text.strip()
    if not t:
        return True
    if re.fullmatch(r"[a-d]\)?\.?", t, re.I):
        return False
    if NOISE_RE.search(t):
        return True
    if is_non_question_line(t):
        return True
    if re.fullmatch(r"[-\u2013\u2014*.\s]+", t):
        return True
    letters = len(re.findall(r"[A-Za-z]", t))
    if letters < 2 and not re.fullmatch(r"\d{1,2}", t) and not MARK_TOKEN.search(t):
        return True
    return False


def _is_part_heading(text: str) -> str | None:
    m = PART_RE.search(text or "")
    if not m:
        return None
    low = (text or "").lower()
    if "part" not in low and "PART" not in (text or ""):
        # require the word part somewhere
        pass
    letter = m.group(1).upper()
    if letter == "8":
        letter = "B"
    if letter in ("A", "B", "C", "D", "E"):
        # Heuristic: heading lines are short-ish
        if len((text or "").strip()) <= 40:
            return "Part " + letter
    return None


def _is_module_heading(text: str) -> int | None:
    t = (text or "").strip()
    if not re.search(r"module", t, re.I):
        return None
    m = MODULE_RE.search(t)
    if not m:
        return None
    if len(t) > 50:
        return None
    return _norm_module_token(m.group(1))


def _page_texts_from_lines(lines_by_page: dict[int, list[str]]) -> list[str]:
    # not used; kept for compatibility
    return []


def _build_question(
    *,
    section: str | None,
    number: str,
    subquestion: str | None,
    lines: list[dict[str, Any]],
    mark_lines: list[dict[str, Any]],
    marks: int | None,
    marks_source: str | None,
    module: int | None,
    page: int,
    number_inferred: bool,
    review_flags: list[str],
    part_a_declared: int | None,
    ocr_confidence_override: float | None = None,
) -> ParsedQuestion:
    # marks extraction from lines if not provided
    extracted_marks = marks
    ms = marks_source
    if extracted_marks is None:
        for ln in lines + mark_lines:
            m = MARK_TOKEN.search(ln["text"])
            if m:
                val = int(m.group(1))
                if 1 <= val <= 30:
                    extracted_marks = val
                    ms = "extracted"
                    break
    # also check mark-only lines already in mark_lines
    if extracted_marks is None and mark_lines:
        for ln in mark_lines:
            m = MARK_TOKEN.search(ln["text"])
            if m:
                val = int(m.group(1))
                if 1 <= val <= 30:
                    extracted_marks = val
                    ms = "extracted"
                    break

    if extracted_marks is None and section == "Part A" and part_a_declared is not None:
        extracted_marks = part_a_declared
        ms = "inferred"
        review_flags = list(review_flags) + ["marks_inferred_from_instructions"]

    # clean text: join lines, strip mark tokens
    text_parts = []
    for ln in lines:
        t = ln["text"]
        t = MARK_TOKEN.sub("", t)
        text_parts.append(t.strip())
    text = " ".join(p for p in text_parts if p)
    text = re.sub(r"\s+", " ", text).strip()

    # subquestion detection for Part B if missing
    sq = subquestion
    if section == "Part B" and sq is None and lines:
        m = SUBPART_RE.match(lines[0]["text"].strip())
        if m:
            sq = m.group(2).lower() if m.group(2) else None
    # remove leading subpart marker from text
    if section == "Part B" and sq:
        text = re.sub(rf"^{sq}\)\s*", "", text, flags=re.I).strip()
        # also remove leading number if present
        text = re.sub(r"^\d{1,2}\s+", "", text).strip()

    # marks removal already done; remove trailing empty
    # bbox union
    all_lines = list(lines) + list(mark_lines)
    if all_lines:
        xs0 = [ln["bbox"][0] for ln in all_lines]
        ys0 = [ln["bbox"][1] for ln in all_lines]
        xs1 = [ln["bbox"][2] for ln in all_lines]
        ys1 = [ln["bbox"][3] for ln in all_lines]
        bbox = [round(min(xs0), 2), round(min(ys0), 2), round(max(xs1), 2), round(max(ys1), 2)]
    else:
        bbox = None

    if all_lines:
        confs = [float(ln["conf"]) for ln in all_lines]
        ocr_conf = sum(confs) / len(confs)
    else:
        ocr_conf = ocr_confidence_override

    # review flags
    rf = list(review_flags)
    if number_inferred:
        rf.append("question_number_inferred")
    if extracted_marks is None:
        rf.append("marks_missing")
    if ocr_conf is not None and ocr_conf < 0.7:
        rf.append("ocr_low_confidence")
    # dedupe
    seen = set()
    rf_dedup = []
    for f in rf:
        if f not in seen:
            seen.add(f)
            rf_dedup.append(f)

    if section == "Part A":
        module_number = None
    else:
        module_number = module

    needs_review = bool(rf_dedup) or (extracted_marks is None)

    return ParsedQuestion(
        section=section,
        question_number=str(number),
        subquestion=sq,
        choice_group=None,
        text=text if text else "",
        marks=extracted_marks,
        module_number=module_number,
        question_type=_classify(text) if text else "theory",
        source_page=page,
        review_flags=rf_dedup,
        figure_pages=[],
        bbox=bbox,
        ocr_confidence=round(ocr_conf, 4) if ocr_conf is not None else None,
        marks_source=ms,
        extraction_version="layout-v1",
        needs_review=needs_review,
    )


def _annotate_lines(lines: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Annotate each line with section/module via top-down pass."""
    current_section = None
    current_module = None
    section_start_y = None
    for ln in sorted(lines, key=lambda x: (x["page"], x["bbox"][1], x["bbox"][0])):
        text = ln["text"]
        ph = _is_part_heading(text)
        if ph is not None:
            current_section = ph
            current_module = None
            section_start_y = ln["bbox"][1]
            ln["_section"] = None  # heading itself
            ln["_module"] = None
            ln["_is_part_heading"] = True
            ln["_is_module_heading"] = False
            ln["_section_start_y"] = section_start_y
            continue
        mh = _is_module_heading(text)
        if mh is not None:
            current_module = mh
            ln["_section"] = current_section
            ln["_module"] = current_module
            ln["_is_part_heading"] = False
            ln["_is_module_heading"] = True
            continue
        ln["_section"] = current_section
        ln["_section_start_y"] = section_start_y
        ln["_module"] = current_module
        ln["_is_part_heading"] = False
        ln["_is_module_heading"] = False
    return lines


def parse_layout_paper(path, *, use_ocr: bool = True) -> ParsedPaper:
    path = Path(path)
    doc = pymupdf.open(path)
    all_lines: list[dict[str, Any]] = []
    page_texts: list[str] = []
    page_confs: dict[int, float] = {}

    for i in range(len(doc)):
        page = doc[i]
        native_text = page.get_text()
        native_lines_candidate = _native_lines(page, i + 1) if native_text.strip() else []
        mangled = any(
            (ln["bbox"][0] < ln["page_width"] * 0.22)
            and _normalize_number_token(ln["text"]) is not None
            and any(c.isalpha() for c in ln["text"])
            for ln in native_lines_candidate
        )
        use_native = (
            (not use_ocr)
            or (
                native_text.strip()
                and not _looks_unusable(native_text)
                and len(native_text.split()) > 30
                and not mangled
            )
        )
        if use_native:
            lines = _native_lines(page, i + 1)
            page_texts.append(native_text)
        else:
            op = ocr_page(page, i + 1)
            lines = _ocr_lines(op, i + 1, page)
            page_texts.append(op.text)
            page_confs[i + 1] = op.mean_confidence
        all_lines.extend(lines)

    all_lines = _annotate_lines(all_lines)
    header = _header(page_texts)

    # group lines by section
    sections: dict[str, list[dict[str, Any]]] = {}
    for ln in all_lines:
        sec = ln.get("_section")
        if sec is None:
            continue
        is_marker = ln["bbox"][0] < ln["page_width"] * 0.22 and _parse_marker(ln["text"])[0] is not None
        if _is_noise(ln["text"]) and not MARK_TOKEN.search(ln["text"]) and not is_marker:
            # skip noise but keep mark-only and left-margin markers
            if not re.fullmatch(r"\(\s*\d{1,2}\s*\)", ln["text"].strip()):
                continue
        sections.setdefault(sec, []).append(ln)

    questions: list[ParsedQuestion] = []
    paper_flags: list[str] = list(header.get("review_flags", []))
    # ocr flags
    for pg, conf in page_confs.items():
        if conf < 0.7:
            paper_flags.append(f"ocr_low_confidence_page_{pg}")

    part_a_declared = header.get("part_a_declared_marks")

    for section, sec_lines in sections.items():
        sec_lines.sort(key=lambda x: (x["page"], x["bbox"][1], x["bbox"][0]))

        # detect markers in this section
        markers: list[dict[str, Any]] = []
        for ln in sec_lines:
            if ln.get("_is_part_heading") or ln.get("_is_module_heading"):
                continue
            if ln["bbox"][0] < ln["page_width"] * 0.22:
                num, subq = _parse_marker(ln["text"])
                if num is not None:
                    markers.append((ln, num, subq))
        # Part A often has only a trailing "10" marker; force incremental in that case.
        if section == "Part A" and len(markers) < 5:
            markers = []

        if markers:
            # range-based assignment
            markers_sorted = sorted(markers, key=lambda x: (x[0]["page"], x[0]["bbox"][1]))
            # Capture an unnumbered leading Part B question (e.g. "OR" alternative)
            # that appears before the first numbered marker on a page.
            if markers_sorted and section == "Part B":
                first_m = markers_sorted[0][0]
                pre_lines: list[dict[str, Any]] = []
                pre_marks: list[dict[str, Any]] = []
                for ln in sec_lines:
                    if ln["page"] != first_m["page"]:
                        continue
                    if ln["bbox"][1] >= first_m["bbox"][1] - 0.5:
                        continue
                    if ln.get("_is_part_heading") or ln.get("_is_module_heading"):
                        continue
                    if _is_noise(ln["text"]) and not re.fullmatch(r"\\(\\s*\\d{1,2}\\s*\\)", ln["text"].strip()):
                        continue
                    if re.fullmatch(r"\\(\\s*\\d{1,2}\\s*\\)", ln["text"].strip()):
                        pre_marks.append(ln)
                    else:
                        pre_lines.append(ln)
                if pre_lines or pre_marks:
                    combined_pre = sorted(pre_lines + pre_marks, key=lambda x: (x["page"], x["bbox"][1], x["bbox"][0]))
                    chunks_pre: list[list[dict[str, Any]]] = []
                    cur_pre: list[dict[str, Any]] = []
                    for ln in combined_pre:
                        cur_pre.append(ln)
                        if MARK_TOKEN.search(ln["text"]):
                            chunks_pre.append(cur_pre)
                            cur_pre = []
                    if cur_pre and chunks_pre:
                        chunks_pre[-1] = chunks_pre[-1] + cur_pre
                    elif cur_pre:
                        chunks_pre.append(cur_pre)
                    if not chunks_pre:
                        chunks_pre = [combined_pre]
                    for ci, chunk in enumerate(chunks_pre):
                        marks_val = None
                        for ln in chunk:
                            m = MARK_TOKEN.search(ln["text"])
                            if m:
                                v = int(m.group(1))
                                if 1 <= v <= 30:
                                    marks_val = v
                                    break
                        q = _build_question(
                            section=section,
                            number="11",
                            subquestion=chr(ord("a") + ci),
                            lines=chunk,
                            mark_lines=[ln for ln in chunk if re.fullmatch(r"\\(\\s*\\d{1,2}\\s*\\)", ln["text"].strip())],
                            marks=marks_val,
                            marks_source="extracted" if marks_val is not None else None,
                            module=first_m.get("_module"),
                            page=first_m["page"],
                            number_inferred=True,
                            review_flags=["question_number_inferred"],
                            part_a_declared=part_a_declared,
                        )
                        questions.append(q)
            for idx, (m_ln, num, subq) in enumerate(markers_sorted):
                page = m_ln["page"]
                # determine y range
                y_start = m_ln["bbox"][1] - 0.5
                if idx == 0:
                    # include lines after previous part heading
                    # find section start y
                    pass
                if idx + 1 < len(markers_sorted) and markers_sorted[idx + 1][0]["page"] == page:
                    y_end = markers_sorted[idx + 1][0]["bbox"][1] - 5.0
                else:
                    y_end = float("inf")
                # collect lines
                collected: list[dict[str, Any]] = []
                mark_collected: list[dict[str, Any]] = []
                for ln in sec_lines:
                    if ln is m_ln:
                        continue
                    if ln.get("_is_part_heading"):
                        continue
                    if (ln["page"], ln["bbox"][1]) < (page, -1):
                        pass
                    if ln["page"] != page:
                        # allow same page only
                        if ln["page"] != page:
                            continue
                    ly = ln["bbox"][1]
                    if ly >= y_start and _is_module_heading(ln["text"]) is not None:
                        break
                    # stop if another question marker begins (only after y_start)
                    if (ly >= y_start and ln is not m_ln and ln["bbox"][0] < ln["page_width"] * 0.22
                            and _parse_marker(ln["text"])[0] is not None):
                        break
                    if ly < y_start:
                        continue
                    if ly >= y_end:
                        continue
                    if _is_noise(ln["text"]) and not re.fullmatch(r"\(\s*\d{1,2}\s*\)", ln["text"].strip()):
                        continue
                    if re.fullmatch(r"\(\s*\d{1,2}\s*\)", ln["text"].strip()):
                        mark_collected.append(ln)
                    else:
                        collected.append(ln)
                module = m_ln.get("_module")
                # Split Part B collected lines into subpart groups (a), (b), ...
                if section == "Part B":
                    combined = sorted(collected + mark_collected, key=lambda x: (x["page"], x["bbox"][1], x["bbox"][0]))
                    chunks: list[list[dict[str, Any]]] = []
                    cur: list[dict[str, Any]] = []
                    for ln in combined:
                        cur.append(ln)
                        if MARK_TOKEN.search(ln["text"]):
                            chunks.append(cur)
                            cur = []
                    if cur and chunks:
                        chunks[-1] = chunks[-1] + cur
                    elif cur:
                        chunks.append(cur)
                    if not chunks:
                        chunks = [combined]
                    for ci, chunk in enumerate(chunks):
                        sq_letter = chr(ord("a") + ci)
                        marks_val = None
                        for ln in chunk:
                            m = MARK_TOKEN.search(ln["text"])
                            if m:
                                v = int(m.group(1))
                                if 1 <= v <= 30:
                                    marks_val = v
                                    break
                        q = _build_question(
                            section=section,
                            number=num,
                            subquestion=sq_letter,
                            lines=chunk,
                            mark_lines=[ln for ln in chunk if re.fullmatch(r"\(\s*\d{1,2}\s*\)", ln["text"].strip())],
                            marks=marks_val,
                            marks_source="extracted" if marks_val is not None else None,
                            module=module,
                            page=page,
                            number_inferred=False,
                            review_flags=[],
                            part_a_declared=part_a_declared,
                        )
                        questions.append(q)
                else:
                    # Part A: single question
                    marks_val = None
                    if mark_collected:
                        for ln in mark_collected:
                            m = MARK_TOKEN.search(ln["text"])
                            if m:
                                v = int(m.group(1))
                                if 1 <= v <= 30:
                                    marks_val = v
                                    break
                    if marks_val is None and collected:
                        for ln in collected:
                            m = MARK_TOKEN.search(ln["text"])
                            if m:
                                v = int(m.group(1))
                                if 1 <= v <= 30:
                                    marks_val = v
                                    break
                    sq = subq
                    q = _build_question(
                        section=section,
                        number=num,
                        subquestion=sq,
                        lines=collected,
                        mark_lines=mark_collected,
                        marks=marks_val,
                        marks_source="extracted" if marks_val is not None else None,
                        module=module,
                        page=page,
                        number_inferred=False,
                        review_flags=[],
                        part_a_declared=part_a_declared,
                    )
                    questions.append(q)
        else:
            # incremental segmentation
            current = None
            pending_marks = None
            part_a_counter = 0
            module_q_count = 0
            current_module = None
            after_or = False
            last_top_number = None
            collected_lines: list[dict[str, Any]] = []
            collected_marks: list[dict[str, Any]] = []

            def finalize_inc():
                nonlocal current, pending_marks, collected_lines, collected_marks
                if current is None:
                    pending_marks = None
                    collected_lines = []
                    collected_marks = []
                    return
                m_val = current.get("marks")
                if m_val is None and collected_marks:
                    for ln in collected_marks:
                        m = MARK_TOKEN.search(ln["text"])
                        if m:
                            v = int(m.group(1))
                            if 1 <= v <= 30:
                                m_val = v
                                break
                ms = "extracted" if m_val is not None else None
                if m_val is None and pending_marks is not None:
                    m_val = pending_marks
                    ms = "extracted"
                q = _build_question(
                    section=section,
                    number=current["number"],
                    subquestion=current["subquestion"],
                    lines=list(collected_lines),
                    mark_lines=list(collected_marks),
                    marks=m_val,
                    marks_source=ms,
                    module=current.get("module"),
                    page=current["page"],
                    number_inferred=current.get("number_inferred", False),
                    review_flags=list(current.get("review_flags", [])),
                    part_a_declared=part_a_declared,
                )
                questions.append(q)
                current = None
                pending_marks = None
                collected_lines = []
                collected_marks = []

            for ln in sec_lines:
                text = ln["text"].strip()
                if ln.get("_is_part_heading") or ln.get("_is_module_heading"):
                    # module heading
                    if _is_module_heading(text) is not None:
                        finalize_inc()
                        current_module = _is_module_heading(text)
                        module_q_count = 0
                        after_or = False
                    continue
                if _is_noise(text) and not re.fullmatch(r"\(\s*\d{1,2}\s*\)", text):
                    continue
                # mark-only
                mo = re.fullmatch(r"\(\s*(\d{1,2})\s*\)", text)
                if mo:
                    val = int(mo.group(1))
                    if 1 <= val <= 30:
                        if current is not None:
                            if current.get("marks") is None:
                                current["marks"] = val
                            collected_marks.append(ln)
                        else:
                            pending_marks = val
                    continue
                if text.lower() == "or":
                    after_or = True
                    finalize_inc()
                    continue
                if section == "Part A":
                    if current is not None and current.get("marks") is not None:
                        finalize_inc()
                    if current is None:
                        part_a_counter += 1
                        current = {
                            "number": str(part_a_counter),
                            "subquestion": None,
                            "marks": pending_marks,
                            "page": ln["page"],
                            "module": None,
                            "number_inferred": True,
                            "review_flags": [],
                        }
                        pending_marks = None
                        collected_lines = []
                        collected_marks = []
                    collected_lines.append(ln)
                    m = MARK_TOKEN.search(text)
                    if m:
                        v = int(m.group(1))
                        if 1 <= v <= 30 and current.get("marks") is None:
                            current["marks"] = v
                            collected_marks.append(ln)
                    continue
                # Part B
                sm = re.match(r"^(\d{1,2})?\s*([a-d])\)\s*(.*)", text, re.I)
                if sm:
                    letter = sm.group(2).lower()
                    num_token = sm.group(1)
                    # determine if new top-level
                    new_top = False
                    if current is None or after_or:
                        new_top = True
                    elif letter == "a" and (current.get("subquestion") in ("a", "b", "c", None)):
                        # if current already has an 'a' and we see another 'a', new top
                        new_top = True
                    elif letter == "a" and current.get("subquestion") in ("b", "c"):
                        new_top = True
                    # if b/c after a, subpart
                    if new_top or letter == "a":
                        # finalize previous
                        finalize_inc()
                        module_q_count += 1
                        num = None
                        if num_token is not None:
                            num = _normalize_number_token(num_token)
                        if num is None:
                            mnum = current_module if current_module is not None else 1
                            num = str(10 + (mnum - 1) * 2 + module_q_count)
                            inferred = True
                        else:
                            inferred = False
                        current = {
                            "number": str(num),
                            "subquestion": letter,
                            "marks": pending_marks,
                            "page": ln["page"],
                            "module": current_module,
                            "number_inferred": inferred,
                            "review_flags": [],
                        }
                        pending_marks = None
                        last_top_number = str(num)
                        collected_lines = [ln]
                        collected_marks = []
                        after_or = False
                        continue
                    else:
                        # subpart of current top-level
                        finalize_inc()
                        num = last_top_number if last_top_number is not None else None
                        if num is None:
                            mnum = current_module if current_module is not None else 1
                            module_q_count = module_q_count or 1
                            num = str(10 + (mnum - 1) * 2 + module_q_count)
                        current = {
                            "number": str(num),
                            "subquestion": letter,
                            "marks": pending_marks,
                            "page": ln["page"],
                            "module": current_module,
                            "number_inferred": last_top_number is None,
                            "review_flags": [],
                        }
                        pending_marks = None
                        collected_lines = [ln]
                        collected_marks = []
                        continue
                # marker-only lines already handled; default append
                if current is None:
                    # create inferred Part B question
                    module_q_count += 1
                    mnum = current_module if current_module is not None else 1
                    num = str(10 + (mnum - 1) * 2 + module_q_count)
                    current = {
                        "number": num,
                        "subquestion": None,
                        "marks": pending_marks,
                        "page": ln["page"],
                        "module": current_module,
                        "number_inferred": True,
                        "review_flags": [],
                    }
                    pending_marks = None
                    collected_lines = []
                    collected_marks = []
                collected_lines.append(ln)
            finalize_inc()

    # Post-process choice groups for Part B
    part_b = [q for q in questions if q.section == "Part B"]
    # group by module then question number
    modules = sorted({q.module_number for q in part_b if q.module_number is not None})
    for mod in modules:
        nums = []
        seen = set()
        for q in part_b:
            if q.module_number == mod and q.subquestion in (None, "a"):
                if q.question_number not in seen:
                    seen.add(q.question_number)
                    nums.append(q.question_number)
        if len(nums) >= 2:
            second = nums[1]
            for q in part_b:
                if q.module_number == mod and q.question_number == second:
                    q.choice_group = f"M{mod}-OR"

    # Paper-level flags
    part_a = [q for q in questions if q.section == "Part A"]
    part_b_all = [q for q in questions if q.section == "Part B"]
    if not part_a:
        paper_flags.append("part_a_not_detected")
    elif len(part_a) != 10:
        paper_flags.append(f"part_a_count_{len(part_a)}")
    if not part_b_all:
        paper_flags.append("part_b_not_detected")

    max_marks = header.get("max_marks")
    if max_marks is None and part_a and part_b_all:
        mods = sorted({q.module_number for q in part_b_all if q.module_number})
        b_total = 0
        for m in mods:
            per: dict[str, int] = {}
            for q in part_b_all:
                if q.module_number == m:
                    per[q.question_number] = per.get(q.question_number, 0) + (q.marks or 0)
            if per:
                b_total += max(per.values())
        a_total = sum(q.marks or 0 for q in part_a)
        if mods and b_total and a_total:
            max_marks = a_total + b_total
            paper_flags.append("max_marks_derived_from_structure")

    quality = header.get("text_quality") if "text_quality" in header else None
    # header doesn't have text_quality; use pages
    text_quality = "native"
    if page_confs:
        text_quality = "ocr"

    return ParsedPaper(
        subject_code=header.get("subject_code"),
        subject_name=header.get("subject_name"),
        exam_month=header.get("exam_month"),
        exam_year=header.get("exam_year"),
        duration_minutes=header.get("duration_minutes"),
        max_marks=max_marks,
        part_a_declared_marks=header.get("part_a_declared_marks"),
        part_b_declared_marks=header.get("part_b_declared_marks"),
        questions=questions,
        review_flags=paper_flags,
        page_count=len(doc),
        text_quality=text_quality,
        source_checksum=hashlib.sha256(path.read_bytes()).hexdigest(),
    )


# Aliases / clean exposure
parse = parse_layout_paper
parse_paper_pdf = parse_layout_paper
parse_layout_paper_pdf = parse_layout_paper
parse_clean_paper = parse_layout_paper


# Back-compat re-exports
__all__ = [
    "ParsedPaper",
    "ParsedQuestion",
    "parse_layout_paper",
    "parse_paper_pdf",
    "parse_layout_paper_pdf",
    "parse",
    "parse_clean_paper",
]
