#!/usr/bin/env python3
"""Stage B: deterministic original-question verification against source PDFs.

For every one of the 58,355 questions this compares the stored ``question_text``,
``source_page``, ``question_number``, ``section``, ``marks`` and snippet ``bbox``
against the source PDF's embedded text (PyMuPDF) and, for scanned PDFs, the
existing cached OCR/parse JSONs under ``data/processed/``. No bulk re-OCR, no
LLM calls, no DB writes and no auto-applied fixes.

Paper-level guard: when a paper's linked PDF matches < 20% of its substantive
questions, the link is flagged ``SOURCE_PDF_CONTENT_MISMATCH`` and the affected
questions are ``UNVERIFIABLE`` with ``insufficient_evidence`` (rather than being
falsely verified against the wrong paper).

Outputs:
    audit/STAGE_B_RESULTS.jsonl     one record per question (58,355)
    audit/QUESTION_RESULTS.jsonl    Stage A records enriched with Stage B status
                                    (every Stage A field and flag preserved)
    audit/STAGE_B_SUMMARY.json      counts, evidence levels, reconciliation

Usage::
    .venv/bin/python audit/stage_b_verify_questions.py
    .venv/bin/python audit/stage_b_verify_questions.py --limit 500  # smoke test
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import UTC, datetime
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "audit"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import pymupdf  # noqa: E402
from sqlalchemy import text  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from deterministic_checks import STOPWORDS, norm_ws, resolve_source_path  # noqa: E402
from audit_engine import (  # noqa: E402
    AUDIT_DIR,
    atomic_write_json,
    utc_now,
)

QUESTION_RESULTS_PATH = AUDIT_DIR / "QUESTION_RESULTS.jsonl"
STAGE_B_PATH = AUDIT_DIR / "STAGE_B_RESULTS.jsonl"
INVENTORY_PATH = AUDIT_DIR / "INVENTORY.json"
CHECKPOINT_PATH = AUDIT_DIR / "CHECKPOINT.json"
OCR_CACHE_GLOBS = ("data/processed/*/*.json",)

STAGE_B_STATUSES = frozenset(
    {"VERIFIED_MATCH", "VERIFIED_WITH_FLAGS", "PARTIAL_MATCH", "UNVERIFIABLE"}
)
TOKEN_RE = re.compile(r"[a-z0-9]+")
MARK_LABEL_RE = re.compile(
    r"(?:\(\s*(\d{1,2})\s*\)|\[\s*(\d{1,2})\s*\]|(?<!\d)(\d{1,2})\s*marks?\b)", re.I
)
QNUM_LINE_RE = re.compile(r"^\s*(?:q(?:uestion)?\s*)?(\d{1,3})\s*([a-zA-Z])?\s*[\)\.\:]?", re.I)
SECTION_RE = re.compile(r"\bpart\s*([a-e])\b", re.I)
MIN_NATIVE_CHARS = 100
MIN_QUESTION_TOKENS = 3
SUBSTANTIVE_DISTINCT_TOKENS = 2
STRONG_SCORE = 0.65
PARTIAL_SCORE = 0.40
ALIGNED_DISTINCT_COV = 0.35
PAPER_MISMATCH_MIN_Q = 5
PAPER_MISMATCH_MAX_RATE = 0.20
GENERIC_EXAM_WORDS = frozenset(
    "question answer marks explain describe discuss define state list write draw find "
    "calculate determine compare differentiate following given diagram example function "
    "system method using with from that this which their there where what when why how "
    "about between various suitable neat short notes brief detail details advantages "
    "disadvantages applications principle concept working construction operation types "
    "features steps procedure algorithm expression equation value values number numbers "
    "data set string strings graph table figure".split()
)
GENERIC_WORDS = STOPWORDS | GENERIC_EXAM_WORDS


def compact_text(value: str | None) -> str:
    return " ".join(TOKEN_RE.findall((value or "").lower()))


def compact_tokens(compact: str) -> set[str]:
    return set(compact.split())


def distinctive_tokens(compact: str) -> set[str]:
    """Subject-specific tokens that distinguish a real question from generic phrasing."""
    return {w for w in compact.split() if len(w) >= 5 and w not in GENERIC_WORDS}


def shingles(tokens: list[str], size: int = 5, limit: int = 60) -> list[str]:
    if len(tokens) < size:
        return [" ".join(tokens)] if tokens else []
    return [" ".join(tokens[i : i + size]) for i in range(min(len(tokens) - size + 1, limit))]


def similarity_to_compact(
    q_compact: str, q_tokens: set[str], q_dist: set[str], q_shingles: list[str],
    page_compact: str, page_tokens: set[str], page_dist: set[str],
) -> tuple[bool, float, float, float, float]:
    """Return (exact_substring, distinctive_coverage, token_coverage, shingle_ratio, score)."""
    if not q_compact or not page_compact:
        return False, 0.0, 0.0, 0.0, 0.0
    exact = q_compact in page_compact
    coverage = len(q_tokens & page_tokens) / max(1, len(q_tokens))
    dist_cov = len(q_dist & page_dist) / max(1, len(q_dist)) if q_dist else 0.0
    hits = sum(1 for sh in q_shingles if sh in page_compact)
    shingle = hits / max(1, len(q_shingles))
    if len(q_dist) >= SUBSTANTIVE_DISTINCT_TOKENS:
        score = 0.65 * dist_cov + 0.20 * coverage + 0.15 * shingle
    else:
        score = 0.75 * coverage + 0.25 * shingle
    if exact:
        score = 1.0
    return exact, dist_cov, coverage, shingle, score


def compact_offset_map(raw: str) -> tuple[str, list[int]]:
    """Compact text plus a map from compact character index to raw character index."""
    out: list[str] = []
    offsets: list[int] = []
    for idx, ch in enumerate(raw):
        if ch.isalnum():
            out.append(ch.lower())
            offsets.append(idx)
    return " ".join(out), offsets


def find_text_span(page_text: str, q_compact: str) -> tuple[int, int] | None:
    """Locate a normalized question phrase in raw page text (exact or head match)."""
    page_compact, offsets = compact_offset_map(page_text)
    if not page_compact:
        return None
    idx = page_compact.find(q_compact)
    if idx < 0:
        head = " ".join(q_compact.split()[: min(6, len(q_compact.split()))])
        idx = page_compact.find(head)
        if idx < 0:
            return None
        length = len(head)
    else:
        length = len(q_compact)
    c_start = min(idx, len(offsets) - 1)
    c_end = min(idx + length - 1, len(offsets) - 1)
    return offsets[c_start], offsets[c_end] + 1


def load_ocr_cache() -> dict[str, list[dict]]:
    """Index existing cached OCR/parse JSONs by the first 16 hex of source_checksum."""
    cache: dict[str, list[dict]] = defaultdict(list)
    for pattern in OCR_CACHE_GLOBS:
        for path in sorted(glob.glob(str(PROJECT_ROOT / pattern))):
            try:
                obj = json.loads(Path(path).read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(obj, dict):
                continue
            checksum = str(obj.get("source_checksum") or "")
            questions = obj.get("questions")
            if not checksum or not isinstance(questions, list) or not questions:
                continue
            cache[checksum[:16]].append(
                {
                    "path": str(Path(path).relative_to(PROJECT_ROOT)),
                    "text_quality": str(obj.get("text_quality") or ""),
                    "questions": questions,
                }
            )
    priority = {"ocr": 0, "native_noisy": 1, "native": 2}
    for key, entries in cache.items():
        entries.sort(key=lambda e: (priority.get(e["text_quality"], 3), e["path"]))
    return dict(cache)


def load_stage_b_rows() -> tuple[
    dict[int, tuple[str | None, str | None]],
    dict[int, int | None],
    dict[int, dict],
    dict[int, list[int]],
]:
    """Read-only DB snapshot of source docs, paper->doc links, questions and snippet pages."""
    source_docs: dict[int, tuple[str | None, str | None]] = {}
    paper_doc: dict[int, int | None] = {}
    questions: dict[int, dict] = {}
    snippet_pages: dict[int, list[int]] = defaultdict(list)
    with SessionLocal() as db:
        db.execute(text("SET TRANSACTION READ ONLY"))
        for doc_id, file_path, checksum in db.execute(
            text("SELECT id, file_path, checksum_sha256 FROM source_documents")
        ):
            source_docs[doc_id] = (file_path, checksum)
        for paper_id, doc_id in db.execute(
            text("SELECT id, source_document_id FROM examination_papers")
        ):
            paper_doc[paper_id] = doc_id
        for row in db.execute(
            text(
                "SELECT id, paper_id, section, question_number, subquestion, choice_group, "
                "question_text, marks, source_page, bbox, ocr_confidence, question_hash "
                "FROM questions ORDER BY id"
            )
        ):
            questions[row[0]] = {
                "id": row[0],
                "paper_id": row[1],
                "section": row[2] or "",
                "question_number": row[3] or "",
                "subquestion": row[4],
                "choice_group": row[5],
                "question_text": row[6] or "",
                "marks": row[7],
                "source_page": row[8],
                "bbox": row[9],
                "ocr_confidence": row[10],
                "question_hash": row[11],
            }
        for qid, page in db.execute(text("SELECT question_id, source_page FROM question_figures")):
            if page is not None:
                snippet_pages[qid].append(int(page))
    return source_docs, paper_doc, questions, dict(snippet_pages)


class PaperEvidence:
    """PyMuPDF embedded text (all pages) + word bboxes for needed pages of one paper."""

    def __init__(self, pdf_path: Path, needed_pages: set[int]) -> None:
        self.pdf_path = pdf_path
        self.page_count = 0
        self.page_text: dict[int, str] = {}
        self.page_compact: dict[int, str] = {}
        self.page_tokens: dict[int, set[str]] = {}
        self.page_distinctive: dict[int, set[str]] = {}
        self.page_words: dict[int, list[tuple[float, float, float, float, str]]] = {}
        self.page_rect: dict[int, tuple[float, float]] = {}
        self.native_chars = 0
        self.error: str | None = None
        try:
            doc = pymupdf.open(pdf_path)
            self.page_count = len(doc)
            for pno in range(1, self.page_count + 1):
                page = doc[pno - 1]
                self.page_rect[pno] = (float(page.rect.width), float(page.rect.height))
                raw = page.get_text("text") or ""
                self.page_text[pno] = raw
                self.native_chars += len(raw)
                self.page_compact[pno] = compact_text(raw)
                self.page_tokens[pno] = compact_tokens(self.page_compact[pno])
                self.page_distinctive[pno] = distinctive_tokens(self.page_compact[pno])
                if pno in needed_pages:
                    self.page_words[pno] = [
                        (float(w[0]), float(w[1]), float(w[2]), float(w[3]), str(w[4]))
                        for w in page.get_text("words")
                    ]
            doc.close()
        except Exception as exc:  # noqa: BLE001
            self.error = f"{type(exc).__name__}: {exc}"[:200]

    @property
    def is_native(self) -> bool:
        return self.native_chars >= MIN_NATIVE_CHARS

    def section_markers(self) -> list[tuple[int, int, str]]:
        """(page, char_offset, section_letter) of every 'Part X' header in reading order."""
        out: list[tuple[int, int, str]] = []
        for pno in sorted(self.page_text):
            for m in SECTION_RE.finditer(self.page_text[pno]):
                out.append((pno, m.start(), m.group(1).upper()))
        return out

    def inferred_bbox(self, pno: int, q_tokens: set[str], q_compact: str) -> list[float] | None:
        words = self.page_words.get(pno) or []
        if not words or not q_compact:
            return None
        head = set(q_compact.split()[:10])
        selected = [w for w in words if compact_tokens(compact_text(w[4])) & (head or q_tokens)]
        if not selected:
            selected = [w for w in words if compact_tokens(compact_text(w[4])) & q_tokens]
        if not selected:
            return None
        y0 = selected[0][1]
        band = [w for w in selected if abs(w[1] - y0) <= 24 or (y0 - 6 <= w[1] <= y0 + 36)]
        if not band:
            band = selected[:20]
        return [
            round(min(w[0] for w in band), 2),
            round(min(w[1] for w in band), 2),
            round(max(w[2] for w in band), 2),
            round(max(w[3] for w in band), 2),
        ]


def ocr_matches(ocr_entries: list[dict], q_compact: str, q_tokens: set[str],
                q_dist: set[str]) -> dict[str, Any] | None:
    """Match a DB question to cached OCR/parse question entries (scanned PDFs only)."""
    best: dict[str, Any] | None = None
    for entry in ocr_entries:
        text = norm_ws(str(entry.get("text") or ""))
        c_text = compact_text(text)
        if not c_text:
            continue
        c_tokens = compact_tokens(c_text)
        coverage = len(q_tokens & c_tokens) / max(1, len(q_tokens))
        dist_cov = len(q_dist & distinctive_tokens(c_text)) / max(1, len(q_dist)) if q_dist else 0.0
        seq = SequenceMatcher(None, q_compact[:1200], c_text[:1200]).ratio() if coverage > 0.25 else 0.0
        score = 0.45 * dist_cov + 0.20 * coverage + 0.35 * seq
        if best is None or score > best["score"]:
            best = {
                "score": round(score, 4),
                "coverage": round(coverage, 4),
                "distinctive_coverage": round(dist_cov, 4),
                "sequence_ratio": round(seq, 4),
                "ocr_text": c_text[:300],
                "ocr_page": entry.get("source_page"),
                "ocr_question_number": str(entry.get("question_number") or ""),
                "ocr_section": str(entry.get("section") or ""),
                "ocr_marks": entry.get("marks"),
            }
    return best


def check_question(
    q: dict,
    paper_evidence: PaperEvidence | None,
    ocr_entries: list[dict] | None,
    snippet_pages: list[int],
    section_markers: list[tuple[int, int, str]],
) -> dict[str, Any]:
    qid = q["id"]
    q_compact = compact_text(q["question_text"])
    q_tokens = compact_tokens(q_compact)
    q_dist = distinctive_tokens(q_compact)
    q_shingles = shingles(q_compact.split())
    db_page = q["source_page"]
    db_bbox = q["bbox"]
    flags: list[str] = []
    downgrade: list[str] = []
    evidence: dict[str, Any] = {
        "pdf_path": str(paper_evidence.pdf_path.relative_to(PROJECT_ROOT)) if paper_evidence else None,
        "pdf_page_count": paper_evidence.page_count if paper_evidence else 0,
        "pdf_embedded_chars": paper_evidence.native_chars if paper_evidence else 0,
        "ocr_cache_entries": len(ocr_entries or []),
        "snippet_source_pages": snippet_pages,
        "snippet_page_matches_db": bool(snippet_pages and db_page in snippet_pages),
    }

    # ---- bbox / snippet coordinate checks -----------------------------------
    if isinstance(db_bbox, (list, tuple)) and len(db_bbox) >= 4:
        bbox_status = "PRESENT_IN_DB"
        rect = paper_evidence.page_rect.get(db_page) if paper_evidence else None
        if rect and (float(db_bbox[2]) <= rect[0] + 1 and float(db_bbox[3]) <= rect[1] + 1):
            bbox_status = "PRESENT_IN_DB_WITHIN_PAGE"
        else:
            flags.append("BBOX_OUTSIDE_PAGE")
            downgrade.append("BBOX_OUTSIDE_PAGE")
    else:
        bbox_status = "MISSING_IN_DB"  # universal; evidence note, not a status downgrade
        flags.append("BBOX_MISSING_IN_DB")

    if snippet_pages and db_page not in snippet_pages:
        flags.append("SNIPPET_PAGE_MISMATCH")
        downgrade.append("SNIPPET_PAGE_MISMATCH")

    if paper_evidence is None or paper_evidence.error or paper_evidence.page_count == 0:
        flags.append("SOURCE_PDF_UNAVAILABLE")
        return _result(qid, "UNVERIFIABLE", "insufficient_evidence", 0.0, None,
                       flags, downgrade, evidence, None, False)

    if db_page is not None and not (1 <= int(db_page) <= paper_evidence.page_count):
        flags.append("SOURCE_PAGE_OUT_OF_RANGE")
        downgrade.append("SOURCE_PAGE_OUT_OF_RANGE")

    inferred_bbox: list[float] | None = None
    best_page = db_page
    exact = False
    score = 0.0
    coverage = 0.0
    dist_cov = 0.0
    shingle = 0.0
    substantive = len(q_dist) >= SUBSTANTIVE_DISTINCT_TOKENS

    # ---- text evidence: embedded PDF text, else cached OCR -------------------
    if paper_evidence.is_native and len(q_tokens) >= MIN_QUESTION_TOKENS:
        evidence_source = "pdf_embedded_text"
        base = db_page if isinstance(db_page, int) and 1 <= db_page <= paper_evidence.page_count else 1
        candidates = [p for p in (base, base - 1, base + 1, base - 2, base + 2)
                      if 1 <= p <= paper_evidence.page_count]
        best: dict[str, Any] | None = None
        for pno in candidates:
            e, dc, cov, sh, sc = similarity_to_compact(
                q_compact, q_tokens, q_dist, q_shingles,
                paper_evidence.page_compact[pno], paper_evidence.page_tokens[pno],
                paper_evidence.page_distinctive[pno],
            )
            if best is None or sc > best["score"]:
                best = {"page": pno, "exact": e, "dist_cov": dc, "coverage": cov,
                        "shingle": sh, "score": sc}
        assert best is not None
        best_page = best["page"]
        exact, dist_cov, coverage, shingle, score = (
            best["exact"], best["dist_cov"], best["coverage"], best["shingle"], best["score"]
        )
        if best_page != db_page and score >= PARTIAL_SCORE:
            flags.append("SOURCE_PAGE_MISMATCH")
            downgrade.append("SOURCE_PAGE_MISMATCH")
        if exact:
            evidence["text_match"] = "exact_normalized_substring"
        elif score >= STRONG_SCORE:
            evidence["text_match"] = "high_token_and_shingle_overlap"
        elif score >= PARTIAL_SCORE:
            evidence["text_match"] = "partial_token_overlap"
        else:
            evidence["text_match"] = "low_token_overlap"
        inferred_bbox = paper_evidence.inferred_bbox(best_page, q_tokens, q_compact)
        if inferred_bbox is None:
            bbox_status = "NOT_INFERABLE_FROM_PDF_TEXT"

        # question number marker on the matched page
        page_lines = [ln.strip() for ln in paper_evidence.page_text.get(best_page, "").splitlines()]
        number_markers = [
            (m.group(1), m.group(2) or "")
            for ln in page_lines for m in [QNUM_LINE_RE.match(ln)] if m
        ]
        num_core = re.match(r"^(\d{1,3})", q["question_number"] or "")
        number_status = (
            "NOT_CHECKED" if not num_core
            else ("MATCHED" if any(n == num_core.group(1) for n, _ in number_markers)
                  else "MARKER_NOT_FOUND")
        )
        if number_status == "MARKER_NOT_FOUND":
            flags.append("QUESTION_NUMBER_MARKER_NOT_FOUND")

        # section header preceding the matched question
        span = find_text_span(paper_evidence.page_text.get(best_page, ""), q_compact)
        preceding = [
            (p, off, letter) for (p, off, letter) in section_markers
            if p < best_page or (p == best_page and span is not None and off <= span[0])
        ]
        sec_letter = re.search(r"([a-e])", (q["section"] or "").lower())
        if sec_letter and preceding:
            nearest = preceding[-1][2]
            section_status = "CONSISTENT" if nearest == sec_letter.group(1).upper() else "INCONSISTENT"
            if section_status == "INCONSISTENT":
                flags.append("SECTION_PAGE_INCONSISTENT")
        else:
            section_status = "LABEL_NOT_FOUND"

        # marks label near the matched question span
        raw_page = paper_evidence.page_text.get(best_page, "")
        window_text = ""
        if span is not None:
            window_text = raw_page[max(0, span[0] - 120) : min(len(raw_page), span[1] + 200)]
        found_marks = sorted({int(m.group(1) or m.group(2) or m.group(3))
                              for m in MARK_LABEL_RE.finditer(window_text)})
        db_marks = q["marks"]
        if db_marks is None or db_marks <= 0:
            if len(found_marks) == 1:
                marks_status = "MISSING_IN_DB_BUT_VISIBLE_IN_PDF"
                flags.append("MARKS_VISIBLE_IN_PDF_MISSING_IN_DB")
            else:
                marks_status = "DB_MISSING_NO_UNAMBIGUOUS_PDF_LABEL"
        elif found_marks:
            if int(db_marks) in found_marks:
                marks_status = "MATCHED_PDF_LABEL"
            else:
                marks_status = "PDF_LABEL_DIFFERS"
                flags.append("MARKS_MISMATCH_WITH_PDF")
                downgrade.append("MARKS_MISMATCH_WITH_PDF")
        else:
            marks_status = "NO_MARKS_LABEL_FOUND"
        evidence_level = "pdf_embedded_text"
        evidence.update({
            "matched_page": best_page,
            "exact_substring": exact,
            "distinctive_coverage": round(dist_cov, 4),
            "token_coverage": round(coverage, 4),
            "shingle_ratio": round(shingle, 4),
            "question_number_markers": number_markers[:30],
            "marks_labels_near_question": found_marks[:15],
        })
    elif ocr_entries:
        evidence_source = "cached_ocr_parse"
        match = ocr_matches(ocr_entries, q_compact, q_tokens, q_dist)
        if match is None:
            flags.append("OCR_CACHE_NO_TEXT")
            return _result(qid, "UNVERIFIABLE", "insufficient_evidence", 0.0, None,
                           flags, downgrade, evidence, None, substantive)
        score = match["score"]
        coverage = match["coverage"]
        dist_cov = match["distinctive_coverage"]
        exact = match["sequence_ratio"] >= 0.98
        best_page = match["ocr_page"] if isinstance(match["ocr_page"], int) else db_page
        if best_page and db_page and best_page != db_page and score >= PARTIAL_SCORE:
            flags.append("SOURCE_PAGE_MISMATCH")
            downgrade.append("SOURCE_PAGE_MISMATCH")
        num_core = re.match(r"^(\d{1,3})", q["question_number"] or "")
        ocr_core = re.match(r"^(\d{1,3})", match["ocr_question_number"] or "")
        if num_core and ocr_core:
            number_status = "MATCHED" if num_core.group(1) == ocr_core.group(1) else "MISMATCH"
            if number_status == "MISMATCH":
                flags.append("QUESTION_NUMBER_MISMATCH_WITH_OCR_CACHE")
                downgrade.append("QUESTION_NUMBER_MISMATCH_WITH_OCR_CACHE")
        else:
            number_status = "NOT_CHECKED"
        sec_letter = re.search(r"([a-e])", (q["section"] or "").lower())
        if sec_letter and match["ocr_section"]:
            section_status = (
                "CONSISTENT" if sec_letter.group(1).lower() in match["ocr_section"].lower()
                else "INCONSISTENT"
            )
            if section_status == "INCONSISTENT":
                flags.append("SECTION_MISMATCH_WITH_OCR_CACHE")
                downgrade.append("SECTION_MISMATCH_WITH_OCR_CACHE")
        else:
            section_status = "NOT_CHECKED"
        ocr_marks = match["ocr_marks"]
        db_marks = q["marks"]
        if isinstance(ocr_marks, int) and ocr_marks > 0 and db_marks and db_marks > 0:
            marks_status = "MATCHED_OCR_CACHE" if int(ocr_marks) == int(db_marks) else "OCR_CACHE_DIFFERS"
            if marks_status == "OCR_CACHE_DIFFERS":
                flags.append("MARKS_MISMATCH_WITH_OCR_CACHE")
                downgrade.append("MARKS_MISMATCH_WITH_OCR_CACHE")
        elif isinstance(ocr_marks, int) and ocr_marks > 0 and (db_marks is None or db_marks <= 0):
            marks_status = "MISSING_IN_DB_BUT_VISIBLE_IN_OCR_CACHE"
            flags.append("MARKS_VISIBLE_IN_OCR_CACHE_MISSING_IN_DB")
        else:
            marks_status = "NO_OCR_CACHE_MARKS_LABEL"
        bbox_status = "MISSING_IN_DB_NOT_INFERABLE_SCANNED_PDF"
        flags.append("BBOX_UNVERIFIABLE_SCANNED_PDF")
        evidence_level = "cached_ocr_parse"
        evidence.update({
            "matched_page": best_page,
            "exact_substring": exact,
            "distinctive_coverage": dist_cov,
            "token_coverage": coverage,
            "ocr_sequence_ratio": match["sequence_ratio"],
            "ocr_question_number": match["ocr_question_number"],
            "ocr_section": match["ocr_section"],
            "ocr_marks": ocr_marks,
        })
    else:
        flags.append("SCANNED_PDF_NO_OCR_CACHE")
        return _result(qid, "UNVERIFIABLE", "insufficient_evidence", 0.0, None,
                       flags, downgrade, evidence, None, substantive)

    evidence.update({
        "evidence_source": evidence_source,
        "bbox_status": bbox_status,
        "inferred_bbox": inferred_bbox,
        "question_number_check": number_status,
        "section_check": section_status,
        "marks_check": marks_status,
    })

    if len(q_tokens) < MIN_QUESTION_TOKENS:
        status = "UNVERIFIABLE"
        flags.append("INSUFFICIENT_QUESTION_TEXT")
    elif exact or score >= STRONG_SCORE:
        status = "VERIFIED_WITH_FLAGS" if downgrade else "VERIFIED_MATCH"
    elif score >= PARTIAL_SCORE:
        status = "PARTIAL_MATCH"
    else:
        status = "UNVERIFIABLE"
        flags.append("LOW_TEXT_CONFIDENCE")

    return _result(qid, status, evidence_level, score, best_page, flags, downgrade,
                   evidence, inferred_bbox, substantive)


def _result(
    qid: int, status: str, evidence_level: str, score: float,
    matched_page: int | None, flags: list[str], downgrade: list[str],
    evidence: dict[str, Any], inferred_bbox: list[float] | None,
    substantive: bool,
) -> dict[str, Any]:
    assert status in STAGE_B_STATUSES
    return {
        "id": f"q:{qid}",
        "question_id": qid,
        "stage_b_status": status,
        "evidence_level": evidence_level,
        "match_score": round(score, 4),
        "matched_page": matched_page,
        "inferred_bbox": inferred_bbox,
        "stage_b_flags": sorted(set(flags)),
        "status_downgrade_flags": sorted(set(downgrade)),
        "evidence": evidence,
        "substantive_for_paper_alignment": substantive,
        "llm_called": False,
        "checked_at": utc_now(),
    }


def apply_paper_alignment_guard(results: list[dict]) -> dict[str, Any]:
    """Flag papers whose linked PDF does not match their DB question content."""
    by_paper: dict[int, list[dict]] = defaultdict(list)
    for res in results:
        by_paper[int(res["evidence"].get("paper_id") or -1)].append(res)
    mismatched_papers: list[int] = []
    affected_questions = 0
    for pid, rows in by_paper.items():
        substantive = [r for r in rows if r["substantive_for_paper_alignment"]]
        if len(substantive) < PAPER_MISMATCH_MIN_Q:
            continue
        matched = sum(
            1 for r in substantive
            if r["evidence"].get("exact_substring")
            or (r["evidence"].get("distinctive_coverage") or 0.0) >= ALIGNED_DISTINCT_COV
        )
        rate = matched / len(substantive)
        if rate > PAPER_MISMATCH_MAX_RATE:
            continue
        mismatched_papers.append(pid)
        for r in rows:
            r["stage_b_flags"] = sorted(set(r["stage_b_flags"]) | {"SOURCE_PDF_CONTENT_MISMATCH"})
            r["status_downgrade_flags"] = sorted(
                set(r["status_downgrade_flags"]) | {"SOURCE_PDF_CONTENT_MISMATCH"}
            )
            r["stage_b_status"] = "UNVERIFIABLE"
            r["evidence_level"] = "insufficient_evidence"
            r["evidence"]["paper_alignment_match_rate"] = round(rate, 4)
            r["evidence"]["paper_alignment_substantive_questions"] = len(substantive)
            affected_questions += 1
    return {
        "mismatched_papers": len(mismatched_papers),
        "affected_questions": affected_questions,
        "method": (
            f"paper distinctive-term alignment rate (>= {ALIGNED_DISTINCT_COV} distinctive "
            f"coverage or exact match over questions with >= {SUBSTANTIVE_DISTINCT_TOKENS} "
            f"distinctive tokens) <= {PAPER_MISMATCH_MAX_RATE} with >="
            f"{PAPER_MISMATCH_MIN_Q} substantive questions"
        ),
    }


def merge_into_question_results(results_by_id: dict[str, dict]) -> dict[str, Any]:
    """Enrich Stage A QUESTION_RESULTS.jsonl in place, preserving every Stage A field."""
    lines = QUESTION_RESULTS_PATH.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    seen: set[str] = set()
    for line in lines:
        raw = line.strip()
        if not raw:
            out.append(line)
            continue
        obj = json.loads(raw)
        rid = str(obj["id"])
        stage_b = results_by_id.get(rid)
        if stage_b is None:
            raise RuntimeError(f"Stage B result missing for {rid}")
        obj["stage_b_status"] = stage_b["stage_b_status"]
        obj["stage_b_evidence_level"] = stage_b["evidence_level"]
        obj["stage_b_match_score"] = stage_b["match_score"]
        obj["stage_b_matched_page"] = stage_b["matched_page"]
        obj["stage_b_inferred_bbox"] = stage_b["inferred_bbox"]
        obj["stage_b_flags"] = stage_b["stage_b_flags"]
        obj["stage_b_status_downgrade_flags"] = stage_b["status_downgrade_flags"]
        obj["stage_b_evidence"] = stage_b["evidence"]
        obj["evidence_level"] = stage_b["evidence_level"]
        obj["stage_b_checked_at"] = stage_b["checked_at"]
        obj["stage_b_llm_called"] = False
        out.append(json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
        seen.add(rid)
    missing = set(results_by_id) - seen
    if missing:
        raise RuntimeError(f"Stage A QUESTION_RESULTS.jsonl missing {len(missing)} IDs")
    tmp = QUESTION_RESULTS_PATH.with_name(QUESTION_RESULTS_PATH.name + ".tmp")
    tmp.write_text("\n".join(out) + "\n", encoding="utf-8")
    os.replace(tmp, QUESTION_RESULTS_PATH)
    return {"lines_before": len(lines), "lines_after": len(out), "records_enriched": len(seen)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=0, help="Smoke test: process only first N questions")
    parser.add_argument("--no-merge", action="store_true", help="Write STAGE_B_RESULTS.jsonl only")
    args = parser.parse_args(argv)

    started = datetime.now(UTC)
    source_docs, paper_doc, questions, snippet_pages = load_stage_b_rows()
    ocr_cache = load_ocr_cache()
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    inventory_questions = (inventory.get("totals") or {}).get("questions") or (
        inventory.get("counts") or {}
    ).get("questions")
    print(
        f"[STAGE B] questions={len(questions)} papers={len(paper_doc)} "
        f"source_docs={len(source_docs)} ocr_cache_checksums={len(ocr_cache)} "
        f"inventory_questions={inventory_questions}",
        flush=True,
    )

    paper_rows: dict[int, dict[int, dict]] = defaultdict(dict)
    for qid, q in questions.items():
        if args.limit and qid > args.limit:
            continue
        paper_rows[q["paper_id"]][qid] = q
    paper_paths = {}
    for pid in paper_rows:
        doc_id = paper_doc.get(pid)
        doc = source_docs.get(doc_id) if doc_id is not None else None
        paper_paths[pid] = (
            resolve_source_path(doc[0]) if doc and doc[0] else None,
            (doc[1] or "")[:16] if doc else "",
        )
    ocr_by_paper: dict[int, list[dict]] = {
        pid: ocr_cache.get(ck, []) if ck else [] for pid, (_path, ck) in paper_paths.items()
    }

    results: list[dict] = []
    for batch_idx, (pid, qs) in enumerate(sorted(paper_rows.items()), 1):
        pdf_path, _ck = paper_paths[pid]
        needed = {
            p for q in qs.values() if isinstance(q["source_page"], int)
            for p in (q["source_page"] - 2, q["source_page"] - 1,
                      q["source_page"], q["source_page"] + 1, q["source_page"] + 2)
        }
        evidence = PaperEvidence(pdf_path, needed) if pdf_path else None
        markers = evidence.section_markers() if evidence and evidence.is_native else []
        for qid in sorted(qs):
            res = check_question(
                qs[qid], evidence, ocr_by_paper.get(pid), snippet_pages.get(qid, []), markers
            )
            res["evidence"]["paper_id"] = pid
            results.append(res)
        if batch_idx % 400 == 0 or batch_idx == len(paper_rows):
            elapsed = (datetime.now(UTC) - started).total_seconds()
            print(f"[STAGE B] papers {batch_idx}/{len(paper_rows)} | "
                  f"questions={len(results)} | {elapsed:.1f}s", flush=True)

    results.sort(key=lambda r: r["question_id"])
    alignment = apply_paper_alignment_guard(results)
    for r in results:
        r["evidence"].pop("paper_id", None)

    with STAGE_B_PATH.open("w", encoding="utf-8") as handle:
        for row in results:
            row_out = {k: v for k, v in row.items() if k != "substantive_for_paper_alignment"}
            handle.write(json.dumps(row_out, ensure_ascii=False, separators=(",", ":")) + "\n")

    status_counts = Counter(r["stage_b_status"] for r in results)
    evidence_counts = Counter(r["evidence_level"] for r in results)
    flag_counts = Counter(f for r in results for f in r["stage_b_flags"])
    merge_info = (
        merge_into_question_results({r["id"]: r for r in results})
        if not args.no_merge and not args.limit
        else {"skipped": bool(args.no_merge or args.limit)}
    )
    summary = {
        "stage": "STAGE_B",
        "generated_at": utc_now(),
        "elapsed_seconds": round((datetime.now(UTC) - started).total_seconds(), 3),
        "llm_calls": 0,
        "bulk_re_ocr": False,
        "db_transaction": "SET TRANSACTION READ ONLY",
        "records": len(results),
        "status_counts": dict(sorted(status_counts.items())),
        "evidence_levels": dict(sorted(evidence_counts.items())),
        "flag_counts": dict(sorted(flag_counts.items())),
        "paper_alignment_guard": alignment,
        "merge": merge_info,
    }
    atomic_write_json(AUDIT_DIR / "STAGE_B_SUMMARY.json", summary)
    if not args.limit:
        cp = json.loads(CHECKPOINT_PATH.read_text(encoding="utf-8"))
        cp["stage_b"] = summary
        cp["reconciliation"]["stage_b_questions_exact"] = (
            len(results) == merge_info["lines_after"]
            and (inventory_questions is None or len(results) == inventory_questions)
        )
        atomic_write_json(CHECKPOINT_PATH, cp)
    print(json.dumps(summary, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
