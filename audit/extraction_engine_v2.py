"""PDF-driven layout extraction engine (v2) for KTU question papers.

This module is intentionally independent of the current database text.  It
reconstructs the printed paper structure from:
- native PDF text/word geometry when the text layer is usable,
- RapidOCR (cached) for image-only or badly corrupted text-layer pages,
- a targeted margin-digit OCR fallback for the left question-number column and
  the right marks column (RapidOCR's detector often drops isolated 1-9 digits),
- printed PART/Module/OR headings, sub-parts a)/b), marks columns, page and
  vertical geometry, continuation across pages, tables and figure regions.

The output is a list of question specifications plus validation/diagnostics.
Ambiguous extractions are flagged instead of being silently guessed.
"""
from __future__ import annotations

import hashlib
import io
import json
import math
import os
import re
import sys
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import numpy as np
import pymupdf
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))
STATE_ROOT = PROJECT_ROOT / "audit" / "extraction_repair"
OCR_CACHE_DIR = STATE_ROOT / "ocr_cache"

# ---------------------------------------------------------------------------
# Patterns / small helpers
# ---------------------------------------------------------------------------

PART_RE = re.compile(r"^\s*PART\s*[-–—]?\s*([A-E8])\b", re.I)
_PART_HEAD_SEARCH_RE = re.compile(r"\bPART\s*[-–—:.]?\s*([A-E8])\b", re.I)
QUESTION_STARTER_RE = re.compile(
    r"^(Define|Explain|Describe|Discuss|Compare|Differentiate|Distinguish|List|State|Write|"
    r"What|How|Why|Draw|Show|Find|Determine|Calculate|Derive|Prove|Construct|Design|"
    r"Consider|Given|Let|Identify|Name|Classify|Mention|Outline|Illustrate|Sketch|"
    r"Analyze|Analyse|Justify|Evaluate|Solve|Compute|Obtain|Apply|Examine|Prepare|"
    r"Develop|Formulate|Demonstrate|Interpret|Summarize|Summarise|Create)\b", re.I)

MODULE_RE = re.compile(r"^\s*Modu\w*\b[\s\-–—*_|.:!?]*([IVXl1|i]+|\d{1,2})\b", re.I)
_MODULE_PREFIX_RE = re.compile(
    r"^\s*[^A-Za-z0-9]{0,6}\s*M[o0]d(?:ule|u1e|ul|u1|uI|e|[a-z]{1,3})?", re.I)
OR_RE = re.compile(r"^[\s'\"“”‘’\-–—_.]*OR[\s'\"“”‘’\-–—_.]*$", re.I)
MARK_WORD_RE = re.compile(r"^\(?\s*(\d{1,2})\s*\)?$")
PAREN_MARK_RE = re.compile(r"\((\d{1,2})\)")
INSTRUCTION_RE = re.compile(
    r"(answer\s+(all|any|one|one\s+full|full)\b|each\s+question\s+carries|"
    r"each\s+carries|answer\s+one\s+full\s+question|maximum\s+marks|"
    r"all\s+questions\s+are\s+compulsory)",
    re.I,
)
PAGE_HEADER_PATTERNS = [
    re.compile(r"^\s*[0-9]{1,4}[A-Z]{2,6}[0-9A-Z]{5,}\s*$"),
    re.compile(r"^\s*[0-9]{4}[A-Z]{2,6}\d{4,}\s*$"),
    re.compile(r"^\s*Pages?\s*[:\-]?\s*\d*\s*$", re.I),
    re.compile(r"^\s*Page\s*\d+\s*(of|/)\s*\d+\s*$", re.I),
    re.compile(r"^\s*\d+\s*of\s*\d+\s*$", re.I),
    re.compile(r"^\s*Reg\.?\s*No\.?\b.*$", re.I),
    re.compile(r"^\s*Name\s*[:\-].*$", re.I),
    re.compile(r"^\s*APJ\s*ABDUL.*$", re.I),
    re.compile(r"^\s*APJ\b.*$", re.I),
    re.compile(r"^\s*.*TECHNOLOGICAL\s+UNIVERSIT.*$", re.I),
    re.compile(r"^\s*.*DEGREE\s+EXAMINATION.*$", re.I),
    re.compile(r"^\s*B\.?\s*Tech\b.*$", re.I),
    re.compile(r"^\s*(fifth|sixth|seventh|eighth|s8|s[1-8])\b.*\bexamination\b.*$", re.I),
    re.compile(r"^\s*[A-Za-z ]*\bDegree\b.*\bExamination\b.*$", re.I),
    re.compile(r"^\s*Course\s*Code\s*[:\-]?.*$", re.I),
    re.compile(r"^\s*Course\s*Name\s*[:\-]?.*$", re.I),
    re.compile(r"^\s*Max\.?\s*Marks?\s*[:\-]?.*$", re.I),
    re.compile(r"^\s*Duration\s*[:\-]?.*$", re.I),
    re.compile(r"^\s*Time\s*[:\-]?.*$", re.I),
    re.compile(r"^\s*\(?\s*Scheme\b.*$", re.I),
    re.compile(r"^\s*Maximum\s*[:\-]?\s*\d*\s*$", re.I),
    re.compile(r"^\s*\*{2,}\s*$"),
]
FOOTER_END_RE = re.compile(r"^\s*\*{2,}\s*$")
HEADER_BAND = 0.085
FOOTER_BAND = 0.93

COMMON_WORDS = {
    "the", "and", "of", "is", "a", "to", "in", "for", "with", "what", "explain",
    "module", "part", "marks", "question", "answer", "write", "find", "consider",
    "number", "paper", "pages", "university", "course", "code", "name", "max",
    "duration", "hours", "how", "why", "define", "draw", "describe", "compare",
    "differentiate", "list", "state", "give", "show", "calculate", "determine",
    "design", "if", "by", "from", "on", "be", "are", "was", "that", "this", "it",
    "as", "at", "or", "an", "which", "using", "following", "any", "all", "each",
    "carries", "full", "one", "questions", "question", "marks", "answer",
}

STOPWORDS = COMMON_WORDS | {
    "about", "above", "after", "again", "against", "also", "between", "both",
    "but", "can", "could", "did", "do", "does", "doing", "down", "during",
    "few", "further", "had", "has", "have", "having", "here", "her", "him",
    "his", "into", "its", "just", "more", "most", "no", "nor", "not", "now",
    "off", "once", "only", "other", "our", "out", "over", "own", "same", "she",
    "should", "so", "some", "such", "than", "their", "theirs", "them", "then",
    "there", "these", "they", "those", "through", "too", "under", "until", "up",
    "very", "were", "while", "who", "whom", "your", "yours", "you", "its",
}


def _norm_space(text: str) -> str:
    t = (text or "").replace("\u00ad", "")
    t = (t.replace("\uff0c", ", ").replace("\u3002", ".")
         .replace("\uff1a", ":").replace("\uff1b", ";")
         .replace("\uff1f", "?").replace("\uff01", "!"))
    t = re.sub(r"\s+", " ", t)
    t = re.sub(r"\s+([,.;:?!])", r"\1", t)
    t = re.sub(r"([,.;:?!])(?=[A-Za-z])", r"\1 ", t)
    t = re.sub(r",{2,}", ",", t)
    t = re.sub(r";{2,}", ";", t)
    return t.strip()


def _strip_punct_marker(text: str) -> str:
    return text.strip().strip(" .;:,-–—'\"“”‘’")


def _is_or_line(text: str) -> bool:
    t = (text or "").strip()
    if not t or len(t) > 14:
        return False
    t2 = t.upper().replace("0", "O")
    letters = re.sub(r"[^A-Za-z]", "", t2)
    return letters == "OR" or t2.strip(" .-–—'\"“”‘’") == "OR"


def _match_part_heading(text: str) -> str | None:
    """Return the printed part letter (A/B/C...) if the line is a PART heading.

    Tolerates OCR junk before/around the heading (e.g. ', ii PART A') but not
    question sentences that merely mention "part B".
    """
    t = (text or "").strip()
    if not t or len(t) > 60 or "?" in t:
        return None
    m = _PART_HEAD_SEARCH_RE.search(t)
    if not m:
        return None
    prefix = t[:m.start()].strip(" ,.;:'\"[()|-_*")
    suffix = t[m.end():].strip(" ,.;:'\"[()|-_*")
    # Only short OCR junk may precede/follow a standalone heading.
    if prefix:
        pw = re.findall(r"[A-Za-z]+", prefix)
        if len(prefix) > 8 or len(prefix.split()) > 2 or any(len(w) > 2 for w in pw):
            return None
    if suffix:
        sw = re.findall(r"[A-Za-z]+", suffix)
        if len(suffix) > 8 or len(suffix.split()) > 2 or any(len(w) > 2 for w in sw):
            return None
    if QUESTION_STARTER_RE.match(t) and not t.upper().startswith("PART"):
        return None
    letter = m.group(1).upper()
    if letter == "8":
        letter = "B"
    return letter


def _match_module_heading(text: str) -> dict[str, Any] | None:
    """Match OCR-noisy module headings like 'Module -1', 'Module!', 'Modulelll'."""
    t = (text or "").strip()
    if not t or len(t) > 48:
        return None
    m = _MODULE_PREFIX_RE.match(t)
    if not m:
        return None
    rest = t[m.end():].strip(" -–—*_|.:!'\",")
    if len(rest) > 8:
        return None
    if rest and not re.fullmatch(r"[IVXlLi1|]{1,5}|\d{1,2}", rest):
        return None
    if not rest:
        return {"value": None, "raw": t, "token": None}
    val = _norm_module_token(rest)
    if val is None:
        return None
    return {"value": val, "raw": t, "token": rest}


_MARK_DIGIT_TRANS = str.maketrans({
    "l": "1", "I": "1", "|": "1", "!": "1", "i": "1", "t": "1", "T": "1",
    "O": "0", "o": "0", "S": "5", "s": "5", "B": "8", "E": "8",
})


def _parse_declared_marks(text: str) -> int | None:
    """Parse 'each carries N marks' tolerating OCR digit confusions (I4/IS/2O)."""
    t = unicodedata.normalize("NFKC", text or "")
    mark_word_re = re.compile(
        r"(?:marks?|m[o0]r[kl]s?|marls?|morhs?|morks?|rnarks?|rnar\w*|mar\w*)\b",
        re.I,
    )
    allowed_tok = re.compile(r"[0-9lIi|!OoSsBbTtE]{1,3}")
    found = None
    for m in mark_word_re.finditer(t):
        pref = t[max(0, m.start() - 14):m.start()].rstrip()
        # Check trailing 3/2/1-char OCR number tokens (e.g. 'carries20' ->
        # 's20' invalid 520, then '20' valid 20; 'carries IS marks' -> 15).
        for length in (3, 2, 1):
            if len(pref) < length:
                continue
            tok = pref[-length:]
            if not allowed_tok.fullmatch(tok):
                continue
            norm = tok.translate(_MARK_DIGIT_TRANS)
            if norm.isdigit():
                v = int(norm)
                if 1 <= v <= 100:
                    found = v
                    break
    if found is not None:
        return found
    # Last-resort: last plain digit run in the line.
    nums = [int(x) for x in re.findall(r"(?<![A-Za-z0-9])(\d{1,2})(?![A-Za-z0-9])", t)
            if 1 <= int(x) <= 100]
    return nums[-1] if nums else None


def _is_full_question_instruction(text: str) -> bool:
    """True when a part's instruction says answer N full question(s)."""
    c = re.sub(r"[^a-z0-9]", "", (text or "").lower())
    if "fullquestion" in c:
        return True
    if "full" in c and re.search(r"answer(?:any|all)?(?:one|two|three|four|five|\d+)", c):
        return True
    return False


def _norm_module_token(token: str) -> int | None:
    token = (token or "").strip()
    if token.isdigit():
        v = int(token)
        return v if 1 <= v <= 20 else None
    t = token.upper().replace("L", "I").replace("|", "I").replace("1", "I")
    roman = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7,
             "VIII": 8, "IX": 9, "X": 10}
    return roman.get(t)


def _normalize_qnum_token(token: str) -> str | None:
    if token is None:
        return None
    s = unicodedata.normalize("NFKC", str(token)).strip()
    s = re.sub(r"[\s.()\[\]:;,\-–—'\"“”‘’]+", "", s)
    if not s:
        return None
    # OCR confusions seen in the left margin.
    trans = str.maketrans({
        "l": "1", "I": "1", "|": "1", "!": "1", "i": "1",
        "O": "0", "o": "0", "S": "5", "s": "5", "B": "8",
        "g": "9", "G": "9", "J": "3", "t": "1", "T": "1",
        "E": "8",
    })
    s2 = s.translate(trans)
    if s2.isdigit():
        v = int(s2)
        if 1 <= v <= 60:
            return str(v)
    return None


def _normalize_mark_token(text: str) -> int | None:
    s = unicodedata.normalize("NFKC", text or "").strip()
    s = s.strip(".,;: '`\"’‘")
    # OCR substitutions for mark-column digits (e.g. l0 -> 10, (T) -> (7))
    s2 = (s.replace("l", "1").replace("I", "1").replace("|", "1")
           .replace("!", "1").replace("O", "0").replace("o", "0")
           .replace("S", "5").replace("B", "8").replace("T", "7")
           .replace("E", "8"))
    m = re.fullmatch(r"\(?\s*(\d{1,2})\s*\)?", s2)
    if not m:
        return None
    v = int(m.group(1))
    if 1 <= v <= 30:
        return v
    return None


def _leading_qnum(text: str) -> str | None:
    t = (text or "").strip()
    m = re.match(r"^\(?\s*([0-9lIi|!OSBtE]{1,2})\s*(?:[.)]\s*)?(?:[a-dA-D]\s*[.)]\s*)?", t)
    if not m:
        return None
    token = m.group(1)
    if len(token) == 2 and not re.match(r"^\d{2}$", token) and t[m.end():m.end()+1] and not t[m.end():m.end()+1].isspace():
        pass
    return _normalize_qnum_token(token)


def _norm_tokens(text: str) -> list[str]:
    text = (text or "").lower()
    text = re.sub(r"\s+", " ", text)
    return re.findall(r"[a-z0-9]+", text)


def _content_tokens(text: str) -> list[str]:
    toks = _norm_tokens(text)
    out = []
    for t in toks:
        if t in STOPWORDS:
            continue
        if len(t) <= 1 and not t.isdigit():
            continue
        # tiny stem to make plural/ing matching more forgiving
        if len(t) > 4 and t.endswith("ies"):
            t = t[:-3] + "y"
        elif len(t) > 4 and t.endswith("ing"):
            t = t[:-3]
        elif len(t) > 4 and t.endswith("es"):
            t = t[:-2]
        elif len(t) > 3 and t.endswith("s"):
            t = t[:-1]
        out.append(t)
    return out


def _native_text_garbled(text: str) -> bool:
    """Detect badly corrupted OCR text layers (not just low dictionary ratio)."""
    lines = [ln for ln in (text or "").splitlines() if ln.strip()]
    body = "\n".join(lines)
    weird = 0
    tokens = re.findall(r"\S+", body)
    for tok in tokens:
        letters = re.findall(r"[A-Za-z]", tok)
        if len(letters) < 2:
            continue
        if (re.search(r"[A-Za-z]['\"`][A-Za-z]", tok)
                or re.search(r"[A-Za-z]\.[a-z]{2,}", tok)
                or re.search(r"[A-Za-z]-\.|[a-z]\.[A-Z]|[A-Za-z]\.,", tok)):
            weird += 1
    if weird >= 3 and weird / max(1, len(tokens)) >= 0.012:
        return True
    # also catch joined/underscored OCR garbage in body lines
    weird2 = sum(1 for t in tokens if re.search(r"[a-z]_[a-z]|[a-z]\.[a-z]", t))
    return weird2 >= 4 and weird2 / max(1, len(tokens)) >= 0.02


def english_ratio(text: str) -> float:
    words = re.findall(r"[A-Za-z]{2,}", text or "")
    if not words:
        return 0.0
    hits = sum(1 for w in words if w.lower() in COMMON_WORDS)
    return hits / len(words)


def _looks_like_page_noise(text: str, bbox: tuple[float, float, float, float],
                           width: float, height: float) -> bool:
    t = _norm_space(text)
    if not t:
        return True
    low = t.lower()
    if low in {"marks", "mark"} and bbox[0] > width * 0.55:
        return True
    if FOOTER_END_RE.match(t):
        # star separator, but not question content
        return True
    for pat in PAGE_HEADER_PATTERNS:
        if pat.match(t):
            return True
    y0, y1 = bbox[1], bbox[3]
    yc = (y0 + y1) / 2.0
    # OCR-garbled running course-code header (single alphanumeric token near top).
    if yc < height * 0.17 and len(t) >= 8 and " " not in t and len(t) <= 40:
        if re.search(r"\d", t) and re.search(r"[A-Za-z]", t):
            return True
    if (y0 + y1) / 2.0 <= height * 0.05 and len(t) < 70:
        # A very top running-header line; never a question.
        if not PART_RE.match(t) and not MODULE_RE.match(t):
            return True
    if y0 >= height * FOOTER_BAND or ((y0 + y1) / 2.0 >= height * 0.925 and len(t) < 60):
        if len(t) < 80 or PAGE_HEADER_PATTERNS[2].match(t) or re.search(r"page", t, re.I):
            return True
    if re.match(r"^\s*Page\s*[lI1]?\s*of\s*\d+\s*$", t, re.I):
        return True
    if not re.search(r"[A-Za-z0-9]", t):
        return True
    alnum = re.findall(r"[A-Za-z0-9]", t)
    if len(alnum) <= 2 and not any(c.isdigit() for c in t):
        # stray scan artefacts / margin ticks
        if bbox[0] < width * 0.17 or bbox[0] > width * 0.58 or y0 < height * 0.12 or y0 > height * 0.90:
            if not re.fullmatch(r"[a-dA-D]\s*[.)]?", t) and not _is_or_line(t):
                return True
    if len(alnum) <= 1:
        if not re.fullmatch(r"\d{1,2}", t) and not re.fullmatch(r"\(?[a-dA-D]\)?[.)]?", t) and not _is_or_line(t):
            if not PART_RE.match(t) and not MODULE_RE.match(t):
                return True
    return False


# ---------------------------------------------------------------------------
# OCR / geometry loading
# ---------------------------------------------------------------------------


OCR_DPI = int(os.environ.get("EXTRACTION_OCR_DPI", "300"))
MARGIN_DPI = int(os.environ.get("EXTRACTION_MARGIN_DPI", "220"))


def _page_cache_key(path: str, page_no: int, dpi: int = OCR_DPI) -> str:
    try:
        st = Path(path).stat()
        raw = f"{Path(path).resolve()}:{st.st_size}:{int(st.st_mtime)}:{page_no}:{dpi}"
    except OSError:
        raw = f"{path}:{page_no}:{dpi}"
    return hashlib.sha256(raw.encode()).hexdigest()[:24]


def _rapidocr_predict(engine, img):
    """Run RapidOCR's pipeline in fault-tolerant batches.

    The upstream RapidOCR __call__ passes all detected crops to the recognizer
    at once in some versions; one pathological crop or oversized batch can
    crash ONNX Runtime with a huge Conv allocation. Process detection/crops
    manually and fall back to per-crop recognition on error.
    """
    try:
        dt, _ = engine.text_detector(img)
    except Exception:
        return None
    if dt is None or len(dt) < 1:
        return None
    try:
        dt = engine.sorted_boxes(dt)
        crops = engine.get_crop_img_list(img, dt)
    except Exception:
        return None
    if getattr(engine, "use_angle_cls", False):
        try:
            crops, _, _ = engine.text_cls(crops)
        except Exception:
            pass
    rec_results = []
    batch_size = max(1, int(getattr(engine.text_recognizer, "rec_batch_num", 6) or 6))
    for st in range(0, len(crops), batch_size):
        batch = crops[st:st + batch_size]
        try:
            rec, _ = engine.text_recognizer(batch)
            if rec is None:
                raise ValueError("empty recognition")
        except Exception:
            rec = []
            for c in batch:
                try:
                    r, _ = engine.text_recognizer([c])
                    rec.append(r[0] if r else ("", 0.0))
                except Exception:
                    rec.append(("", 0.0))
        rec_results.extend(rec)
    score_thr = float(getattr(engine, "text_score", 0.5) or 0.5)
    out = []
    for box, rec in zip(dt, rec_results):
        try:
            txt, score = rec[0], float(rec[1])
        except Exception:
            continue
        if score >= score_thr and str(txt).strip():
            out.append([box.tolist(), str(txt), str(score)])
    return out or None


def _ocr_raw_cached(doc: pymupdf.Document, page_no: int, path: str, dpi: int) -> list[dict]:
    cache_dir = OCR_CACHE_DIR
    cache_dir.mkdir(parents=True, exist_ok=True)
    cache_file = cache_dir / f"{_page_cache_key(path, page_no, dpi)}.json"
    if cache_file.exists():
        try:
            data = json.loads(cache_file.read_text(encoding="utf-8"))
            return data.get("lines", [])
        except Exception:
            pass
    if dpi < 300:
        alt_file = cache_dir / f"{_page_cache_key(path, page_no, 300)}.json"
        if alt_file.exists():
            try:
                data = json.loads(alt_file.read_text(encoding="utf-8"))
                return data.get("lines", [])
            except Exception:
                pass
    from ingestion.ocr import _get_engine

    page = doc[page_no - 1]
    engine = _get_engine()
    result = None
    last_err: Exception | None = None
    scale = 72.0 / dpi
    # RapidOCR's detector occasionally emits a pathological crop that
    # overflows the recognizer Conv buffer at one rasterization DPI; retry at
    # an alternate DPI before failing the page.
    for try_dpi in [dpi] + [d for d in (170, 150, 200, 140) if d != dpi]:
        try:
            pix = page.get_pixmap(dpi=try_dpi, alpha=False)
            samples = np.frombuffer(pix.samples, dtype=np.uint8)
            if pix.n == 1:
                img = samples.reshape(pix.height, pix.width)
                img = np.stack([img, img, img], axis=-1)
            else:
                img = samples.reshape(pix.height, pix.width, pix.n)[:, :, :3]
            result = _rapidocr_predict(engine, img)
            scale = 72.0 / try_dpi
            last_err = None
            break
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            result = None
            continue
    if result is None and last_err is not None:
        raise last_err
    lines: list[dict] = []
    for box, text, conf in (result or []):
        try:
            c = float(conf)
        except (TypeError, ValueError):
            c = 0.0
        t = _norm_space(str(text))
        if not t:
            continue
        xs = [float(p[0]) * scale for p in box]
        ys = [float(p[1]) * scale for p in box]
        lines.append({
            "text": t,
            "bbox": [min(xs), min(ys), max(xs), max(ys)],
            "conf": c,
            "source": "ocr",
        })
    payload = {"page": page_no, "dpi": dpi, "lines": lines,
               "note": "RapidOCR cached transcription; verify against source PDF"}
    tmp = cache_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    tmp.replace(cache_file)
    return lines


def _bbox_overlap_ratio(a: list[float], b: list[float]) -> tuple[float, float]:
    # returns (vertical center diff, horizontal overlap / min width)
    ay = (a[1] + a[3]) / 2.0
    by = (b[1] + b[3]) / 2.0
    ov = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    mw = max(1.0, min(a[2] - a[0], b[2] - b[0]))
    return abs(ay - by), ov / mw


def _merge_ocr_lines(primary: list[dict], secondary: list[dict]) -> list[dict]:
    """Merge OCR detections from two resolutions, preferring primary text.

    A lower-resolution pass is used only to recover lines the primary detector
    missed, or a line that contains more text than a primary marker-only
    fragment at the same visual position.
    """
    merged: list[dict] = [dict(l) for l in primary]
    for cand in secondary:
        ctext = _norm_space(cand.get("text", ""))
        if not ctext:
            continue
        overlaps = []
        for idx, cur in enumerate(merged):
            dy, hov = _bbox_overlap_ratio(cur["bbox"], cand["bbox"])
            if dy <= 8.0 and hov >= 0.25:
                overlaps.append((idx, cur))
        if not overlaps:
            merged.append(dict(cand))
            continue
        cnorm = re.sub(r"\s+", "", ctext.lower())
        primary_texts = [re.sub(r"\s+", "", cur.get("text", "").lower()) for _, cur in overlaps]
        replace = False
        if all(cnorm.startswith(pt) and len(cnorm) > len(pt) for pt in primary_texts):
            replace = True
        elif all(len(re.findall(r"[A-Za-z0-9]", cur.get("text", ""))) <= 4 for _, cur in overlaps) and len(re.findall(r"[A-Za-z0-9]", ctext)) >= 10:
            replace = True
        if replace:
            drop = {i for i, _ in overlaps}
            merged = [m for i, m in enumerate(merged) if i not in drop]
            merged.append(dict(cand))
            continue
        # otherwise keep primary; skip the duplicate secondary line
    return merged


def _ocr_lines_cached(doc: pymupdf.Document, page_no: int, path: str,
                      secondary_ocr: bool = False) -> tuple[list[dict], float]:
    """Return OCR lines in 72-dpi coordinates plus mean confidence, cached."""
    primary = _ocr_raw_cached(doc, page_no, path, OCR_DPI)
    if secondary_ocr:
        secondary = _ocr_raw_cached(doc, page_no, path, 220)
        lines = _merge_ocr_lines(primary, secondary)
    else:
        lines = [dict(l) for l in primary]
    mean_conf = (sum(float(l.get("conf", 0.0)) for l in primary) / len(primary)) if primary else 0.0
    return lines, mean_conf


def _native_lines(page: pymupdf.Page) -> tuple[list[dict], list[dict]]:
    """Extract native words grouped into lines; separate right-column marks.

    Returns (lines, mark_tokens). Lines are in PDF points, source='native'.
    """
    width = float(page.rect.width)
    words = page.get_text("words") or []
    groups: dict[tuple[int, int], list[tuple]] = {}
    for w in words:
        x0, y0, x1, y1, word, block_no, line_no, word_no = w
        if not str(word).strip():
            continue
        groups.setdefault((int(block_no), int(line_no)), []).append(
            (float(word_no), str(word), float(x0), float(y0), float(x1), float(y1))
        )
    lines: list[dict] = []
    marks: list[dict] = []
    for key, group in groups.items():
        group.sort(key=lambda item: item[0])
        text_words = []
        xs0, ys0, xs1, ys1 = [], [], [], []
        first_word_bbox = None
        first_word_text = None
        for _, word, x0, y0, x1, y1 in group:
            mark_val = _normalize_mark_token(word)
            if (mark_val is not None and x0 >= width * 0.78
                    and re.fullmatch(r"\(?[0-9lIi|!OoSsBbTt]{1,2}\)?[.,;:'`\"’‘]*", word.strip())):
                marks.append({"page": None, "bbox": [x0, y0, x1, y1],
                              "value": mark_val, "source": "native"})
                continue
            if first_word_bbox is None:
                first_word_bbox = [x0, y0, x1, y1]
                first_word_text = word
            text_words.append(word)
            xs0.append(x0); ys0.append(y0); xs1.append(x1); ys1.append(y1)
        text = _norm_space(" ".join(text_words))
        if not text:
            continue
        # Keep native text spacing a little tidier around punctuation.
        text = text.replace(" .", ".").replace(" ,", ",").replace(" :", ":")
        text = text.replace(" ;", ";").replace(" ?", "?").replace(" !", "!")
        lines.append({
            "text": text,
            "bbox": [min(xs0), min(ys0), max(xs1), max(ys1)],
            "conf": 1.0,
            "source": "native",
            "first_word_bbox": first_word_bbox,
            "first_word_text": first_word_text,
        })
    return lines, marks


def _normalize_digit_text(raw: str) -> str:
    s = unicodedata.normalize("NFKC", raw or "")
    s = re.sub(r"\s+", "", s)
    s = s.replace("O", "0").replace("o", "0").replace("l", "1").replace("I", "1")
    s = s.replace("S", "5").replace("B", "8").replace("T", "7").replace("Z", "2")
    return s


def _recognize_margin_crop(engine, crop_gray: np.ndarray) -> tuple[str, float]:
    """Recognize a single digit/marks snippet without relying on the detector."""
    from PIL import ImageFilter

    # normalize contrast
    arr = crop_gray.astype(np.float32)
    lo, hi = float(arr.min()), float(arr.max())
    if hi - lo < 5:
        return "", 0.0
    arr = (arr - lo) / (hi - lo) * 255.0
    base = Image.fromarray(arr.astype(np.uint8), mode="L")
    variants = [(32, 96), (48, 64)]
    results: list[tuple[str, float]] = []

    def valid_digit(s: str) -> bool:
        s2 = _normalize_digit_text(s)
        s2 = s2.strip("().,")
        return bool(re.fullmatch(r"\d{1,2}", s2))

    for H, W in variants:
        canvas = Image.new("L", (W, H), 255)
        scale = min((W - 8) / max(1, base.width), (H - 8) / max(1, base.height))
        nw = max(1, int(base.width * scale))
        nh = max(1, int(base.height * scale))
        resized = base.resize((nw, nh), Image.LANCZOS)
        canvas.paste(resized, ((W - nw) // 2, (H - nh) // 2))
        canvas = canvas.filter(ImageFilter.SHARPEN)
        try:
            rec, _ = engine.text_recognizer([np.array(canvas.convert("RGB"))])
            if not rec:
                continue
            raw, score = rec[0]
            raw_s = str(raw).strip()
            if raw_s:
                results.append((raw_s, float(score)))
                if valid_digit(raw_s) and float(score) >= 0.20:
                    return raw_s, float(score)
        except Exception:
            continue
    if not results:
        return "", 0.0
    valid = [r for r in results if valid_digit(r[0])]
    pool = valid or results
    pool.sort(key=lambda r: r[1], reverse=True)
    return pool[0][0], pool[0][1]


_CROP_REC_CACHE: dict[str, tuple[str, float]] = {}


def _crop_cache_key(crop: np.ndarray) -> str:
    h = hashlib.sha1()
    h.update(str(crop.shape).encode("ascii"))
    h.update(np.ascontiguousarray(crop).tobytes())
    return h.hexdigest()


def _recognize_margin_crops_batch(engine, crops_gray: list[np.ndarray]
                                   ) -> list[tuple[str, float]]:
    """Cached batch wrapper around the digit-crop recognizer."""
    keys = [_crop_cache_key(c) for c in crops_gray]
    missing = [i for i, k in enumerate(keys) if k not in _CROP_REC_CACHE]
    if missing:
        recs = _recognize_margin_crops_batch_uncached(engine, [crops_gray[i] for i in missing])
        for i, rec in zip(missing, recs):
            if len(_CROP_REC_CACHE) > 8192:
                _CROP_REC_CACHE.clear()
            _CROP_REC_CACHE[keys[i]] = rec
    return [_CROP_REC_CACHE[k] for k in keys]


def _recognize_margin_crops_batch_uncached(engine, crops_gray: list[np.ndarray]
                                            ) -> list[tuple[str, float]]:
    """Batch variant of _recognize_margin_crop (same early-accept rules)."""
    from PIL import ImageFilter

    def valid_digit(s: str) -> bool:
        s2 = _normalize_digit_text(s)
        s2 = s2.strip("().,")
        return bool(re.fullmatch(r"\d{1,2}", s2))

    results: list[list[tuple[str, float]]] = [[] for _ in crops_gray]
    bases: list[Image.Image | None] = []
    for crop in crops_gray:
        arr = crop.astype(np.float32)
        lo, hi = float(arr.min()), float(arr.max())
        if hi - lo < 5:
            bases.append(None)
        else:
            arr = (arr - lo) / (hi - lo) * 255.0
            bases.append(Image.fromarray(arr.astype(np.uint8), mode="L"))
    pending = [i for i, b in enumerate(bases) if b is not None]
    chosen: dict[int, tuple[str, float]] = {}
    for H, W in [(32, 96), (48, 64)]:
        if not pending:
            break
        arrays = []
        for i in pending:
            base = bases[i]
            assert base is not None
            canvas = Image.new("L", (W, H), 255)
            scale = min((W - 8) / max(1, base.width), (H - 8) / max(1, base.height))
            nw = max(1, int(base.width * scale))
            nh = max(1, int(base.height * scale))
            resized = base.resize((nw, nh), Image.LANCZOS)
            canvas.paste(resized, ((W - nw) // 2, (H - nh) // 2))
            canvas = canvas.filter(ImageFilter.SHARPEN)
            arrays.append(np.array(canvas.convert("RGB")))
        outs = []
        chunk = 64
        for start in range(0, len(arrays), chunk):
            try:
                rec, _ = engine.text_recognizer(arrays[start:start + chunk])
                outs.extend(rec or [])
            except Exception:
                outs.extend([("", 0.0)] * len(arrays[start:start + chunk]))
        next_pending = []
        for i, rec in zip(pending, outs):
            try:
                raw, score = rec[0], float(rec[1])
            except Exception:
                continue
            raw_s = str(raw).strip()
            if not raw_s:
                next_pending.append(i)
                continue
            results[i].append((raw_s, score))
            if valid_digit(raw_s) and score >= 0.20:
                chosen[i] = (raw_s, score)
            else:
                next_pending.append(i)
        pending = next_pending
    out: list[tuple[str, float]] = []
    for i, res in enumerate(results):
        if i in chosen:
            out.append(chosen[i])
            continue
        if not res:
            out.append(("", 0.0))
            continue
        valid = [r for r in res if valid_digit(r[0])]
        pool = valid or res
        pool.sort(key=lambda r: r[1], reverse=True)
        out.append(pool[0])
    return out


_PAGE_GRAY_CACHE: dict[str, np.ndarray] = {}
_PAGE_IMAGES_CACHE: dict[str, list[list[float]]] = {}
_PAGE_GRAY_ORDER: list[str] = []


def _get_page_gray(doc: pymupdf.Document, page_no: int, path: str, dpi: int) -> np.ndarray:
    key = _page_cache_key(path, page_no, dpi)
    cached = _PAGE_GRAY_CACHE.get(key)
    if cached is not None:
        return cached
    page = doc[page_no - 1]
    pix = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY, alpha=False)
    gray = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).copy()
    _PAGE_GRAY_CACHE[key] = gray
    _PAGE_GRAY_ORDER.append(key)
    while len(_PAGE_GRAY_ORDER) > 6:
        old = _PAGE_GRAY_ORDER.pop(0)
        _PAGE_GRAY_CACHE.pop(old, None)
    return gray


def _margin_digit_fallback(path: str, doc: pymupdf.Document, page_no: int,
                           existing_lines: list[dict], existing_marks: list[dict]
                           ) -> tuple[list[dict], list[dict]]:
    """Recover isolated digits RapidOCR's detector misses in left/right margins."""
    from ingestion.ocr import _get_engine

    page = doc[page_no - 1]
    width = float(page.rect.width)
    height = float(page.rect.height)
    dpi = MARGIN_DPI
    scale = dpi / 72.0
    gray = _get_page_gray(doc, page_no, path, dpi)
    H, W = gray.shape

    # Determine main text left edge from body lines (exclude headers/stamps).
    body_xs = [ln["bbox"][0] for ln in existing_lines
               if len(ln.get("text", "")) > 12
               and ln["bbox"][0] > width * 0.16 and ln["bbox"][0] < width * 0.42
               and (ln["bbox"][1] + ln["bbox"][3]) / 2.0 > height * 0.12
               and (ln["bbox"][1] + ln["bbox"][3]) / 2.0 < height * 0.92
               and not re.match(r"^\s*(max|course|duration|reg|name|apj|b\.?tech|module|part)\b", ln.get("text", ""), re.I)]
    if body_xs:
        body_xs.sort()
        text_left = body_xs[len(body_xs) // 10]
    else:
        text_left = width * 0.19
    # Include the question-number column even on scans with a wide left offset
    # (e.g. text column starts at ~0.25*width and numbers sit at ~0.20*width).
    left_x1_pt = min(width * 0.25, max(width * 0.10, text_left - 2.0))
    left_x0_pt = max(0.0, width * 0.03)
    right_x0_pt = width * 0.79
    right_x1_pt = width * 0.955
    y0_pt = height * 0.06
    y1_pt = height * 0.94

    engine = _get_engine()
    new_lines: list[dict] = []
    new_marks: list[dict] = []
    candidate_specs: list[dict] = []
    candidate_crops: list[np.ndarray] = []

    def split_runs(x0pt: float, x1pt: float, side: str) -> None:
        x0i, x1i = int(x0pt * scale), int(x1pt * scale)
        y0i, y1i = int(y0_pt * scale), int(y1_pt * scale)
        strip = gray[y0i:y1i, x0i:x1i]
        if strip.size == 0:
            return
        ink = strip < 150
        row_has = ink.any(axis=1)
        runs: list[tuple[int, int]] = []
        start = None
        for i, v in enumerate(row_has):
            if v and start is None:
                start = i
            elif not v and start is not None:
                if i - start >= int(3.0 * scale):
                    runs.append((start, i))
                start = None
        if start is not None and len(row_has) - start >= int(3.0 * scale):
            runs.append((start, len(row_has)))
        for a, b in runs:
            height_pt = (b - a) / scale
            if height_pt < 3.5 or height_pt > 26.0:
                continue
            sub = ink[a:b]
            col_has = sub.any(axis=0)
            col_runs: list[tuple[int, int]] = []
            cstart = None
            last = None
            gap_px = max(3, int(5.5 * scale))
            for ci, v in enumerate(col_has):
                if v:
                    if cstart is None:
                        cstart = ci
                    elif last is not None and ci - last > gap_px:
                        col_runs.append((cstart, last + 1))
                        cstart = ci
                    last = ci
            if cstart is not None and last is not None:
                col_runs.append((cstart, last + 1))
            if not col_runs:
                continue
            if side == "left":
                col_sets = col_runs
            else:
                # exclude ink belonging to long question-text lines extending
                # toward the right margin at this y (e.g. "Rs.24.")
                yc_row = (y0i + (a + b) / 2.0) / scale
                max_text_x = 0.0
                for ln in existing_lines:
                    bb = ln["bbox"]
                    lyc = (bb[1] + bb[3]) / 2.0
                    if abs(lyc - yc_row) <= 9.0 and bb[0] < width * 0.74:
                        max_text_x = max(max_text_x, float(bb[2]))
                min_mark_x = max(width * 0.74, max_text_x + 3.0)
                filtered = [(xa, xb) for xa, xb in col_runs
                            if x0pt + (xa + xb) / 2.0 / scale >= min_mark_x]
                if not filtered:
                    continue
                col_sets = sorted(filtered, key=lambda ab: int(sub[:, ab[0]:ab[1]].sum()), reverse=True)[:1]

            added_here = False
            for xa, xb in col_sets:
                if side == "left" and added_here:
                    break
                width_pt = (xb - xa) / scale
                if width_pt > 34.0:
                    continue
                yc_pt = (y0i + (a + b) / 2.0) / scale
                xc_pt = (x0i + (xa + xb) / 2.0) / scale

                # Skip if an existing OCR line/token already covers this spot.
                covered = False
                if side == "left":
                    gx0 = x0pt + xa / scale
                    gx1 = x0pt + xb / scale
                    for ln in existing_lines:
                        bb = ln["bbox"]
                        lyc = (bb[1] + bb[3]) / 2.0
                        y_overlap = min(bb[3], y0_pt + b / scale) - max(bb[1], y0_pt + a / scale)
                        x_overlap = min(bb[2], gx1) - max(bb[0], gx0)
                        if abs(lyc - yc_pt) <= 6.0 or y_overlap >= 0.35 * min(bb[3] - bb[1], height_pt):
                            if x_overlap >= -2.0:
                                ltxt = ln.get("text", "").strip()
                                if (_leading_qnum(ltxt) is not None
                                        or re.match(r"^\(?[a-dA-D]\)?[.)]", ltxt)):
                                    covered = True
                                    break
                else:
                    for mk in existing_marks:
                        bb = mk["bbox"]
                        myc = (bb[1] + bb[3]) / 2.0
                        mxc = (bb[0] + bb[2]) / 2.0
                        if abs(myc - yc_pt) <= 5.0 and abs(mxc - xc_pt) <= 22.0:
                            covered = True
                            break
                    if not covered:
                        for ln in existing_lines:
                            if _normalize_mark_token(ln.get("text", "")) is not None:
                                bb = ln["bbox"]
                                lyc = (bb[1] + bb[3]) / 2.0
                                lxc = (bb[0] + bb[2]) / 2.0
                                if abs(lyc - yc_pt) <= 5.0 and abs(lxc - xc_pt) <= 18.0:
                                    covered = True
                                    break
                if covered:
                    continue

                pad = 4
                ya = max(0, a - pad); yb = min(strip.shape[0], b + pad)
                xa2 = max(0, xa - pad); xb2 = min(strip.shape[1], xb + pad)
                crop = strip[ya:yb, xa2:xb2]
                candidate_specs.append({
                    "side": side, "x0pt": x0pt, "xa": xa, "xb": xb,
                    "a": a, "b": b, "scale": scale, "y0_pt": y0_pt,
                    "yc_pt": yc_pt, "row_key": (side, x0pt, a, b),
                })
                candidate_crops.append(crop)

    split_runs(left_x0_pt, left_x1_pt, "left")
    split_runs(right_x0_pt, right_x1_pt, "right")

    if not candidate_crops:
        return new_lines, new_marks
    rec_results = _recognize_margin_crops_batch(engine, candidate_crops)
    added_rows: set[tuple] = set()
    for spec, (raw, score) in zip(candidate_specs, rec_results):
        side = spec["side"]
        row_key = spec["row_key"]
        if side == "left" and row_key in added_rows:
            continue
        if not raw:
            continue
        x0pt, xa, xb = spec["x0pt"], spec["xa"], spec["xb"]
        a, b, scale, y0_pt, yc_pt = spec["a"], spec["b"], spec["scale"], spec["y0_pt"], spec["yc_pt"]
        if side == "left":
            norm = _normalize_qnum_token(raw)
            if norm is None or score < 0.12:
                continue
            val = int(norm)
            if not (1 <= val <= 50):
                continue
            bbox = [x0pt + xa / scale, y0_pt + a / scale,
                    x0pt + xb / scale, y0_pt + b / scale]
            dup = any(_normalize_qnum_token(l["text"]) == norm
                      and abs((l["bbox"][1] + l["bbox"][3]) / 2 - yc_pt) <= 4
                      for l in new_lines)
            if not dup:
                new_lines.append({"text": norm, "bbox": bbox, "conf": min(1.0, score),
                                  "source": "ocr_digit"})
                added_rows.add(row_key)
        else:
            s2 = _normalize_digit_text(raw)
            m = re.fullmatch(r"\(?(\d{1,2})\)?", s2.strip(".,;:"))
            if not m or score < 0.12:
                continue
            val = int(m.group(1))
            if not (1 <= val <= 30):
                continue
            bbox = [x0pt + xa / scale, y0_pt + a / scale,
                    x0pt + xb / scale, y0_pt + b / scale]
            dup = any(mk["value"] == val and
                      abs((mk["bbox"][1] + mk["bbox"][3]) / 2 - yc_pt) <= 4
                      for mk in new_marks + existing_marks)
            if not dup:
                new_marks.append({"page": page_no, "bbox": bbox, "value": val,
                                  "source": "ocr_digit", "conf": min(1.0, score)})
    return new_lines, new_marks


def _extract_marks_from_ocr_line(line: dict, width: float) -> tuple[dict, dict | None]:
    """Strip a trailing marks token at the right edge from an OCR line."""
    text = line["text"].strip()
    bbox = line["bbox"]
    # Entire line is a mark token (right side or short)
    val = _normalize_mark_token(text)
    if val is not None and bbox[0] >= width * 0.72 and len(text) <= 5:
        # Drop the standalone marks-column line from question text lines.
        return dict(line, text=""), {"page": line["page"], "bbox": list(bbox),
                                     "value": val, "source": line.get("source", "ocr")}
    # Trailing "(N)" near right edge
    m = re.search(r"\s*\((\d{1,2})\)\s*$", text)
    if m and bbox[2] >= width * 0.74:
        try:
            v = int(m.group(1))
        except ValueError:
            v = None
        if v is not None and 1 <= v <= 30:
            # If the OCR line starts at the right mark column, drop the line entirely.
            if bbox[0] >= width * 0.78 and len(text) <= 5:
                return dict(line, text=""), {"page": line["page"], "bbox": list(bbox),
                                             "value": v, "source": line.get("source", "ocr")}
            est_w = max(8.0, min(26.0, bbox[2] - bbox[0]))
            mark_bbox = [max(bbox[0], bbox[2] - est_w), bbox[1], bbox[2], bbox[3]]
            cleaned = dict(line)
            cleaned["text"] = text[:m.start()].rstrip()
            cleaned["bbox"] = [bbox[0], bbox[1], max(bbox[0] + 1, mark_bbox[0] - 1), bbox[3]]
            return cleaned, {"page": line["page"], "bbox": mark_bbox, "value": v,
                             "source": line.get("source", "ocr")}
    return line, None


@dataclass
class PageData:
    page: int
    width: float
    height: float
    lines: list[dict] = field(default_factory=list)
    marks: list[dict] = field(default_factory=list)
    images: list[list[float]] = field(default_factory=list)
    used_ocr: bool = False
    ocr_conf: float = 1.0


_PREFIX_QNUM_RE = re.compile(r"^(\s*\(?\s*)([0-9lIi|!OSBtE]{1,2})(?=\s|[.,;:)]|$)")


def _verify_native_leading_numbers(doc: pymupdf.Document, page_no: int,
                                   lines: list[dict], path: str = "") -> None:
    """Re-read leading question-number glyphs from the scan image.

    Noisy native OCR text layers occasionally misread a printed question
    number (e.g. 6 -> 5). Cropping just the first word's rendered glyph and
    running the digit recognizer corrects it using the PDF image itself.
    """
    page = doc[page_no - 1]
    width = float(page.rect.width)
    cands = []
    for ln in lines:
        m = _PREFIX_QNUM_RE.match(ln.get("text", ""))
        fwb = ln.get("first_word_bbox")
        if not m or not fwb:
            continue
        if fwb[0] > width * 0.25:
            continue
        cands.append((ln, m, fwb))
    if not cands:
        return
    try:
        from ingestion.ocr import _get_engine
        gray = _get_page_gray(doc, page_no, path, MARGIN_DPI)
        scale = MARGIN_DPI / 72.0
        crops = []
        for _ln, _m, fwb in cands:
            xa = max(0, int((float(fwb[0]) - 2.5) * scale))
            ya = max(0, int((float(fwb[1]) - 2.5) * scale))
            xb = min(gray.shape[1], int((float(fwb[2]) + 2.5) * scale))
            yb = min(gray.shape[0], int((float(fwb[3]) + 2.5) * scale))
            crop = gray[ya:yb, xa:xb]
            if crop.size == 0:
                crop = np.full((8, 8), 255, dtype=np.uint8)
            crops.append(crop)
        recs = _recognize_margin_crops_batch(_get_engine(), crops)
    except Exception:
        return
    for (ln, m, _fwb), (raw, score) in zip(cands, recs):
        norm = _normalize_qnum_token(raw)
        if norm is None or score < 0.12:
            continue
        old = _normalize_qnum_token(m.group(2))
        if norm != old:
            t = ln["text"]
            ln["text"] = (t[:m.start(2)] + norm + t[m.end(2):]).strip()
            ln["original_number_text"] = m.group(2)


def load_page_data(path: str, page_no: int, doc: pymupdf.Document,
                   force_ocr: bool | None = None,
                   digit_fallback_native: bool = False,
                   ocr_garbled_native: bool = False,
                   secondary_ocr: bool = False,
                   verify_leading_numbers: bool = False) -> PageData:
    page = doc[page_no - 1]
    width, height = float(page.rect.width), float(page.rect.height)
    native_text = page.get_text("text") or ""
    use_ocr = bool(force_ocr) if force_ocr is not None else False
    ocr_conf = 1.0
    if force_ocr is None:
        if len(native_text.strip()) < 35:
            use_ocr = True
        else:
            ratio = english_ratio(native_text)
            # Low-quality scan text layers (e.g. garbled OCR pages) are replaced.
            if ratio < 0.18 and len(page.get_images(full=True)) > 0:
                use_ocr = True
            elif ratio < 0.08:
                use_ocr = True
            elif (ocr_garbled_native and _native_text_garbled(native_text)
                  and len(page.get_images(full=True)) > 0):
                use_ocr = True

    if use_ocr:
        lines, ocr_conf = _ocr_lines_cached(doc, page_no, path, secondary_ocr=secondary_ocr)
        lines = [dict(l, page=page_no) for l in lines]
        marks: list[dict] = []
        cleaned_lines: list[dict] = []
        for ln in lines:
            ln2, mk = _extract_marks_from_ocr_line(ln, width)
            if mk:
                marks.append(mk)
            if ln2.get("text"):
                cleaned_lines.append(ln2)
        lines = cleaned_lines
        # Keep only lines with plausible text/conf
        lines = [l for l in lines if l.get("text") and l.get("text").strip()]
        new_lines, new_marks = _margin_digit_fallback(path, doc, page_no, lines, marks)
        lines.extend(new_lines)
        marks.extend(new_marks)
    else:
        lines, marks = _native_lines(page)
        for l in lines:
            l["page"] = page_no
        for mk in marks:
            mk["page"] = page_no
        if digit_fallback_native:
            new_lines, new_marks = _margin_digit_fallback(path, doc, page_no, lines, marks)
            lines.extend(new_lines)
            marks.extend(new_marks)

    # Filter page noise/headers/footers and normalize.
    filtered: list[dict] = []
    for ln in lines:
        t = _norm_space(ln.get("text", ""))
        if not t:
            continue
        bbox = tuple(float(v) for v in ln["bbox"])
        if _looks_like_page_noise(t, bbox, width, height):
            continue
        ln = dict(ln)
        ln["text"] = t
        ln["bbox"] = list(bbox)
        filtered.append(ln)
    # Filter marks that lie outside body/header/footer bands or duplicate.
    clean_marks: list[dict] = []
    seen_marks = set()
    for mk in marks:
        bb = mk.get("bbox") or [0, 0, 0, 0]
        if bb[1] < height * 0.06 or bb[3] > height * 0.96:
            continue
        if float(mk.get("value", 0)) < 1:
            continue
        key = (mk.get("value"), round((bb[1] + bb[3]) / 2 / 3))
        if key in seen_marks:
            continue
        seen_marks.add(key)
        clean_marks.append(mk)
    # Keep only the marks column (modal right-column x). Stray numeric table
    # tokens far left of the marks column must not become question marks.
    if len(clean_marks) >= 2:
        from collections import Counter as _C
        modal_bin, _ = _C(round((float(m["bbox"][0]) + float(m["bbox"][2])) / 2.0 / 8.0)
                          for m in clean_marks).most_common(1)[0]
        modal_x = modal_bin * 8.0
        clean_marks = [
            m for m in clean_marks
            if modal_x - 24.0 <= (float(m["bbox"][0]) + float(m["bbox"][2])) / 2.0 <= modal_x + 32.0
        ]
    if verify_leading_numbers and not use_ocr:
        _verify_native_leading_numbers(doc, page_no, filtered, path)
    # Images on the page (cache bboxes; xrefs=False avoids slow image hashing)
    img_key = _page_cache_key(path, page_no, 0)
    cached_imgs = _PAGE_IMAGES_CACHE.get(img_key)
    if cached_imgs is None:
        cached_imgs = []
        try:
            for info in page.get_image_info():
                bb = info.get("bbox")
                if bb and (bb[2] - bb[0]) > 20 and (bb[3] - bb[1]) > 20:
                    cached_imgs.append([float(v) for v in bb])
        except Exception:
            cached_imgs = []
        if len(_PAGE_IMAGES_CACHE) > 256:
            _PAGE_IMAGES_CACHE.clear()
        _PAGE_IMAGES_CACHE[img_key] = cached_imgs
    images = [list(v) for v in cached_imgs]
    return PageData(page=page_no, width=width, height=height, lines=filtered,
                    marks=clean_marks, images=images, used_ocr=use_ocr,
                    ocr_conf=round(float(ocr_conf), 4))


# ---------------------------------------------------------------------------
# Row grouping + structure parsing
# ---------------------------------------------------------------------------


@dataclass
class Row:
    page: int
    pieces: list[dict]
    bbox: list[float]
    center: float
    text: str
    table_like: bool = False
    max_gap: float = 0.0
    image_span: list[float] | None = None


def _group_rows(page_data: PageData) -> list[Row]:
    lines = sorted(page_data.lines, key=lambda l: ((l["bbox"][1] + l["bbox"][3]) / 2, l["bbox"][0]))
    rows: list[Row] = []
    for ln in lines:
        bb = ln["bbox"]
        yc = (bb[1] + bb[3]) / 2.0
        h = max(1.0, bb[3] - bb[1])
        placed = False
        best_idx = None
        best_diff = None
        for idx in range(len(rows) - 1, max(-1, len(rows) - 8), -1):
            r = rows[idx]
            if r.page != page_data.page:
                continue
            rh = max(1.0, r.bbox[3] - r.bbox[1])
            overlap = min(bb[3], r.bbox[3]) - max(bb[1], r.bbox[1])
            diff = abs(yc - r.center)
            tol = max(4.5, 0.25 * min(h, rh))
            if diff <= tol or (overlap >= 0.88 * min(h, rh) and diff <= 7.0):
                best_idx = idx
                best_diff = diff
                break
        if best_idx is not None:
            r = rows[best_idx]
            r.pieces.append(ln)
            r.bbox = [min(r.bbox[0], bb[0]), min(r.bbox[1], bb[1]),
                      max(r.bbox[2], bb[2]), max(r.bbox[3], bb[3])]
            r.center = (r.bbox[1] + r.bbox[3]) / 2.0
            placed = True
        if not placed:
            rows.append(Row(page=page_data.page, pieces=[ln], bbox=list(bb),
                            center=yc, text=ln["text"]))
    out: list[Row] = []
    for r in rows:
        pieces = sorted(r.pieces, key=lambda l: (l["bbox"][0], l["bbox"][1]))
        texts = []
        gap = 0.0
        for i, p in enumerate(pieces):
            txt = p["text"].strip()
            if txt:
                texts.append(txt)
            if i > 0:
                prev_txt = pieces[i - 1]["text"].strip()
                prev_x = pieces[i - 1]["bbox"][0]
                prev_is_marker = (
                    prev_x <= page_data.width * 0.22
                    and re.fullmatch(r"\(?\d{1,2}\)?[.)]?|[a-dA-D]\)?[.)]?", prev_txt) is not None
                )
                if not prev_is_marker:
                    gap = max(gap, p["bbox"][0] - pieces[i - 1]["bbox"][2])
        r.pieces = pieces
        r.text = _norm_space(" ".join(texts))
        r.max_gap = gap
        # Table-like if there is a large horizontal gap between pieces and at
        # least one numeric/currency token or a column-like header.
        has_num = any(re.search(r"\d", t) for t in texts)
        if gap >= 20.0 and (has_num or len(texts) >= 2):
            r.table_like = True
        out.append(r)
    out.sort(key=lambda r: (r.page, r.center, r.bbox[0]))
    return out


@dataclass
class QuestionSpec:
    section: str
    question_number: str
    subquestion: str | None
    text: str
    marks: int | None
    module_number: int | None
    choice_group: str | None
    source_page: int
    bbox: dict
    marks_source: str | None
    question_type: str
    review_flags: list[str] = field(default_factory=list)
    ocr_confidence: float | None = None
    has_figure: bool = False
    rows: list[Row] = field(default_factory=list)
    mark_bboxes: list[list[float]] = field(default_factory=list)

    def key(self):
        return (self.section, self.question_number, self.subquestion)


@dataclass
class Block:
    section: str
    question_number: str
    subquestion: str | None
    module_number: int | None
    choice_group: str | None
    page: int
    rows: list[Row] = field(default_factory=list)
    marks: int | None = None
    marks_source: str | None = None
    mark_bboxes: list[list[float]] = field(default_factory=list)
    start_row: Row | None = None
    review_flags: list[str] = field(default_factory=list)


def _parse_row_marker(row: Row, width: float, current_section: str | None,
                      current_top_number: str | None,
                      indent_limit: float | None = None,
                      marker_left_limit: float | None = None,
                      relaxed_margin: bool = False,
                      allow_subparts: bool = False) -> dict | None:
    """Parse a printed question/subpart marker from the start of a visual row."""
    text = row.text.strip()
    if not text:
        return None
    # Determine whether the row begins in the left/marker margin.
    first_x = row.pieces[0]["bbox"][0] if row.pieces else row.bbox[0]
    left_margin = (relaxed_margin or
                   first_x <= (marker_left_limit if marker_left_limit is not None else width * 0.165))

    # Strip a single stray OCR prefix before a numbered subpart ("n13a) ...").
    m_pref = re.match(r"^[A-Za-z](?=\d{1,2}\s*[a-dA-D]\s*[.)])", text)
    if m_pref and first_x < width * 0.40:
        text = text[1:].lstrip()

    # OCR sometimes splits/misreads the printed number: "I I a) ...", "lE a) ..."
    m_spaced = re.match(
        r"^((?:[0-9lIi|!OSBtE]{1,2}\s+){1,2})([a-dA-D])\s*[.)]\s*\.?\s*(.*)$", text)
    if m_spaced and left_margin:
        joined = "".join(m_spaced.group(1).split())
        qnum_sp = _normalize_qnum_token(joined)
        if qnum_sp is not None:
            return {"type": "top_sub", "number": qnum_sp,
                    "sub": m_spaced.group(2).lower(), "rest": m_spaced.group(3).strip()}
    # Top-level + subpart: "11 a) ...", "(15 a) ...", "19. a) ...", "14: a)", "16-a)"
    m = re.match(
        r"^\(?\s*([0-9lIi|!OSBtE]{1,2})\s*[.,;:)\-–—]*\s*\(?([a-dA-D])\s*[.)]\s*\.?\s*(.*)$",
        text,
    )
    if m:
        qnum = _normalize_qnum_token(m.group(1))
        if qnum is not None and (left_margin or len(m.group(1)) == 2):
            return {"type": "top_sub", "number": qnum, "sub": m.group(2).lower(),
                    "rest": m.group(3).strip()}
    # Top-level only: "1 Define ...", "10. What ...", "12 Explain ..."
    m = re.match(r"^\(?\s*([0-9lIi|!OSBtE]{1,2})\s*[.,;:)\-–—]?\s+(.*)$", text)
    if m and left_margin:
        qnum = _normalize_qnum_token(m.group(1))
        if qnum is not None:
            return {"type": "top", "number": qnum, "sub": None, "rest": m.group(2).strip()}
    # Top-level with dot no space: "1.What is..." (native rows can join)
    m = re.match(r"^([0-9lIi|!OSBtE]{1,2})\s*[.):]\s*(.*)$", text)
    if m and left_margin:
        qnum = _normalize_qnum_token(m.group(1))
        if qnum is not None:
            rest = m.group(2)
            # subpart immediately after dot: "11.a) ..."
            sm = re.match(r"^([a-dA-D])\s*[.)]\s*(.*)$", rest)
            if sm and (allow_subparts or current_section != "Part A"):
                return {"type": "top_sub", "number": qnum, "sub": sm.group(1).lower(),
                        "rest": sm.group(2).strip()}
            return {"type": "top", "number": qnum, "sub": None, "rest": rest.strip()}
    # Subpart only: "a) ...", "(b). ..."  Sub-subpart lists like "(a)" are
    # indented deeper than the normal question text column and must stay in
    # the question body.  Subparts only exist in full-question sections.
    m = re.match(r"^\(?([a-dA-D])\s*[.)]\s*\.?\s*(.*)$", text)
    if m and allow_subparts and len(text) > 1:
        lim = indent_limit if indent_limit is not None else width * 0.20
        # Subpart markers sit at (or slightly left of) the normal question text
        # column; indented sub-subpart lists deeper in the body are excluded.
        sub_ok = first_x <= lim + 2.0
        if m.group(1).isupper() and first_x > lim - 4.0:
            sub_ok = False
        if sub_ok:
            return {"type": "sub", "number": None, "sub": m.group(1).lower(),
                    "rest": m.group(2).strip()}
    return None


def _clean_block_text(block: Block) -> str:
    parts: list[str] = []
    prev_table = False
    for row in block.rows:
        t = _norm_space(row.text)
        if not t:
            continue
        # remove leftovers from leading marker if marker parsing kept them
        t = re.sub(r"^[.,;:\-–—]+\s*", "", t).strip()
        if not parts and block.subquestion and re.match(r"^[1Il|]\s+[A-Z]", t):
            # OCR sometimes reads a stray mark next to b) as "1 "
            t = re.sub(r"^[1Il|]\s+", "", t).strip()
        if block.marks is not None:
            t = re.sub(rf"\s*\(\s*{block.marks}\s*\)\s*$", "", t).strip()
        if not t:
            continue
        is_table = row.table_like
        if parts:
            if is_table or prev_table:
                parts.append("\n" + t)
            else:
                parts.append(" " + t)
        else:
            parts.append(t)
        prev_table = is_table
    text = "".join(parts)
    text = re.sub(r"(?<=[a-z])\s+[1Il]\s+(?=[a-z])", " ", text)
    # Light OCR punctuation cleanups (never remove content).
    text = re.sub(r"\.{2,}", ".", text)
    text = re.sub(r"(?<=[a-z])\.\s*(?=[a-z])", " ", text)
    text = re.sub(r"\.\s+(?=[a-z])", " ", text)
    text = re.sub(r"(?<=[a-z])\.(?=[a-z])", " ", text)
    text = re.sub(r"^byGiven\s*[.:]?\s*a[:.]?\s*", "Given a ", text, flags=re.I)
    text = re.sub(r",\.", ",", text)
    text = re.sub(r"\s+,", ",", text)
    # tidy whitespace but preserve intentional newlines (tables)
    lines = [_norm_space(x) for x in text.split("\n")]
    text = "\n".join(x for x in lines if x).strip()
    text = re.sub(r"[ \t]{2,}", " ", text)
    return text.strip()


def _classify_question_type(text: str) -> str:
    low = (text or "").lower()
    if any(k in low for k in ("write a program", "write a c program", "algorithm", "code", "program to")):
        return "program"
    if any(k in low for k in ("diagram", "draw", "sketch", "graph", "figure")):
        return "diagram"
    if any(k in low for k in ("calculate", "find the value", "compute", "solve", "estimate", "determine the")):
        return "numerical"
    return "theory"


def parse_paper(path: str, *, force_ocr: bool | None = None,
                max_pages: int | None = None,
                digit_fallback_native: bool = False,
                ocr_garbled_native: bool = False,
                secondary_ocr: bool = False,
                verify_leading_numbers: bool = False) -> dict[str, Any]:
    """Parse a PDF into structured questions plus diagnostics."""
    path = str(path)
    doc = pymupdf.open(path)
    pages: list[PageData] = []
    n_pages = len(doc) if max_pages is None else min(len(doc), max_pages)
    for pno in range(1, n_pages + 1):
        pages.append(load_page_data(path, pno, doc, force_ocr=force_ocr,
                                    digit_fallback_native=digit_fallback_native,
                                    ocr_garbled_native=ocr_garbled_native,
                                    secondary_ocr=secondary_ocr,
                                    verify_leading_numbers=verify_leading_numbers))

    # Collect rows and marks per page.
    all_rows: list[Row] = []
    marks_by_page: dict[int, list[dict]] = {}
    images_by_page: dict[int, list[list[float]]] = {}
    ocr_pages: list[int] = []
    ocr_confs: list[float] = []
    for pd in pages:
        rows = _group_rows(pd)
        all_rows.extend(rows)
        marks_by_page[pd.page] = sorted(pd.marks, key=lambda m: (m["bbox"][1], m["bbox"][0]))
        images_by_page[pd.page] = pd.images
        if pd.used_ocr:
            ocr_pages.append(pd.page)
            ocr_confs.append(pd.ocr_conf)
    all_rows.sort(key=lambda r: (r.page, r.center, r.bbox[0]))

    section: str | None = None
    module: int | None = None
    current_block: Block | None = None
    current_top: dict | None = None
    pending_or = False
    last_top_number: str | None = None
    blocks: list[Block] = []
    declared_part_a: int | None = None
    declared_part_b_total: int | None = None
    declared_by_section: dict[str, int | None] = {}
    full_sections: set[str] = set()
    sections_with_modules: set[str] = set()
    parse_issues: list[str] = []
    used_mark_ids: set[tuple[int, int, int]] = set()
    dangerous_lines: list[str] = []

    def new_mark_id(pg: int, mk: dict) -> tuple[int, int, int]:
        bb = mk["bbox"]
        return (pg, int(round((bb[1] + bb[3]) / 2)), int(mk["value"]))

    def find_nearby_marks(pg: int, row: Row) -> list[dict]:
        out = []
        for mk in marks_by_page.get(pg, []):
            mid = new_mark_id(pg, mk)
            if mid in used_mark_ids:
                continue
            bb = mk["bbox"]
            myc = (bb[1] + bb[3]) / 2.0
            diff = abs(myc - row.center)
            in_y = (row.bbox[1] - 5.0) <= myc <= (row.bbox[3] + 5.0)
            if diff <= 12.0 or in_y:
                out.append((diff, mk))
        out.sort(key=lambda x: x[0])
        return [mk for _, mk in out]

    def attach_mark(block: Block, row: Row, only_if_missing: bool = False) -> None:
        if only_if_missing and block.marks is not None:
            return
        candidates = find_nearby_marks(row.page, row)
        if not candidates:
            return
        mk = candidates[0]
        used_mark_ids.add(new_mark_id(row.page, mk))
        block.marks = int(mk["value"])
        block.marks_source = "extracted"
        block.mark_bboxes.append(list(mk["bbox"]))

    def row_with_text(row: Row, text: str) -> Row:
        return Row(page=row.page, pieces=row.pieces, bbox=list(row.bbox),
                   center=row.center, text=text, table_like=row.table_like,
                   max_gap=row.max_gap, image_span=row.image_span)

    def finalize_block() -> None:
        nonlocal current_block
        if current_block is None:
            return
        text = _clean_block_text(current_block)
        if not text or len(re.findall(r"[A-Za-z0-9]", text)) < 2:
            parse_issues.append(
                f"empty_question_text:{current_block.section}:{current_block.question_number}:{current_block.subquestion}"
            )
        current_block.rows = list(current_block.rows)
        current_block._text = text  # type: ignore[attr-defined]
        blocks.append(current_block)
        current_block = None

    def start_block(marker: dict, row: Row, top_info: dict | None) -> None:
        nonlocal current_block, current_top, pending_or, last_top_number
        finalize_block()
        if section is None:
            return
        if marker["type"] in ("top", "top_sub"):
            num = marker["number"]
            last_top_number = num
            sub = marker.get("sub")
            if section == "Part A" and sub is not None and section not in full_sections:
                # Standard Part A short questions do not have a)/b) subparts;
                # keep the marker text as part of the question body.
                sub = None
            current_top = {
                "number": num,
                "module": module if section != "Part A" else None,
                "choice_group": None,
            }
            choice = None
            if section != "Part A" and pending_or:
                mnum = module if module is not None else 0
                choice = f"M{mnum}-OR"
                current_top["choice_group"] = choice
            pending_or = False
            rest_text = marker.get("rest", "")
            first_row = row_with_text(row, rest_text) if rest_text else row_with_text(row, "")
            blk = Block(section=section, question_number=num, subquestion=sub,
                        module_number=None if section == "Part A" else module,
                        choice_group=choice, page=row.page, rows=[first_row], start_row=row)
            current_block = blk
            attach_mark(blk, row)
        else:
            # subpart of current top-level question
            if section == "Part A" and section not in full_sections:
                # likely continuation text starting with a)/b); append instead
                if current_block is not None:
                    current_block.rows.append(row)
                    attach_mark(current_block, row, only_if_missing=True)
                return
            if current_top is None:
                # Recover a missing top-level question number from continuation:
                # the printed subpart a) belongs to the next question number.
                base = None
                if last_top_number and str(last_top_number).isdigit():
                    base = int(last_top_number)
                inferred_num = str((base + 1) if base is not None else (11 if section == "Part B" else 1))
                current_top = {
                    "number": inferred_num,
                    "module": module if section != "Part A" else None,
                    "choice_group": None,
                    "inferred_number": True,
                }
                last_top_number = inferred_num
            num = current_top["number"]
            choice = current_top.get("choice_group")
            rest_text = marker.get("rest", "")
            first_row = row_with_text(row, rest_text) if rest_text else row_with_text(row, "")
            blk = Block(section=section, question_number=num,
                        subquestion=marker.get("sub"),
                        module_number=current_top.get("module"),
                        choice_group=choice, page=row.page, rows=[first_row], start_row=row)
            if current_top.get("inferred_number"):
                blk.review_flags.append("question_number_inferred_from_subpart")
            current_block = blk
            attach_mark(blk, row)

    # Per-page normal question text left edge (used to distinguish top-level
    # subpart markers from indented sub-subpart lists inside a question).
    body_left_by_page: dict[int, float] = {}
    for pg in sorted({r.page for r in all_rows}):
        pg_rows = [r for r in all_rows if r.page == pg]
        cands = []
        for r in pg_rows:
            t = r.text.strip()
            if len(t) < 12:
                continue
            if (_match_part_heading(t) is not None
                    or _match_module_heading(t) is not None
                    or _is_or_line(t)):
                continue
            if re.match(r"^\(?[a-zA-Z][.)]\s", t):
                continue
            # Exclude question-number rows including OCR-garbled leading
            # numbers such as "t2 a)", "l3 a)", "1 I a)", "10. What...".
            if re.match(
                r"^[0-9lIi|!OSBtE]{1,2}\s*[.,;:)\-–—]*\s*"
                r"(?:\(?[a-dA-D][.)])?\s",
                t,
            ):
                continue
            # Exclude instruction lines ("Answer ... each carries N marks").
            if re.match(r"^[\(\s]*(?:answer|aaswer|all\s+questions|each\s+question)",
                        t, re.I):
                continue
            if r.bbox[0] < 40:
                continue
            cands.append(r.bbox[0])
        if cands:
            cands.sort()
            body_left_by_page[pg] = cands[max(0, len(cands) // 5)]
    for row in all_rows:
        text = row.text.strip()
        if not text:
            continue
        # Headings
        part_letter = _match_part_heading(text)
        if part_letter:
            finalize_block()
            section = f"Part {part_letter}"
            module = None
            current_top = None
            pending_or = False
            continue
        mh = _match_module_heading(text)
        if mh and section is not None:
            finalize_block()
            mval = mh["value"]
            if mval is None:
                mval = (module + 1) if module is not None else 1
            elif module is not None and mval <= module:
                # Repeated/misread OCR heading (e.g. 'Module I' for II): the
                # only sensible printed next module is current+1.
                mval = module + 1
            module = mval
            sections_with_modules.add(section)
            current_top = None
            pending_or = False
            continue
        if _is_or_line(text):
            finalize_block()
            pending_or = True
            continue
        low_text = text.lower()
        collapsed_low = re.sub(r"[^a-z0-9]", "", low_text)
        has_answer_word = any(w in collapsed_low for w in (
            "answer", "aaswer", "anwer", "onswer", "answe", "answerall", "answerany",
            "answerone", "eachquestion", "eachcarries", "questioncarries",
        ))
        has_q_or_mark = any(w in collapsed_low for w in (
            "question", "quest", "quioaq", "qioaq", "mark", "mork", "marl", "morks",
            "morh", "rnar",
        ))
        starts_answerish = bool(re.match(
            r"^[\s(]*(?:answer|aaswer|anwer|onswer|answe|all\s+questions|"
            r"each\s+question|question\s+carries)\b",
            low_text,
        ))
        has_carries = any(w in collapsed_low for w in (
            "carries", "caries", "cawies", "eorries", "corries", "eanics"))
        is_instruction = (
            INSTRUCTION_RE.search(text) is not None
            or (starts_answerish and has_q_or_mark and len(text) < 180)
            or (starts_answerish and has_carries and len(text) < 180)
            or (has_answer_word and has_carries and len(text) < 180)
            or ("each" in collapsed_low and has_carries and len(text) < 180)
        )
        if is_instruction and not text.strip().upper().startswith("PART"):
            finalize_block()
            # Some scans lose the printed "PART B" heading entirely; the
            # Part B instruction ("... from each module ...") must not be
            # applied to Part A.
            if (section == "Part A" and "module" in low_text
                    and _is_full_question_instruction(text)):
                section = "Part B"
                module = None
                current_top = None
                pending_or = False
            val = _parse_declared_marks(text)
            if section is not None:
                if _is_full_question_instruction(text):
                    full_sections.add(section)
                if val is not None and 1 <= val <= 100:
                    declared_by_section[section] = val
                    if section == "Part A":
                        declared_part_a = val
                    elif section == "Part B":
                        declared_part_b_total = val
            continue
        if section is None:
            # ignore preamble content before PART A
            continue
        def expected_next_top() -> int:
            if last_top_number and str(last_top_number).isdigit():
                return int(last_top_number) + 1
            if section == "Part A":
                return 1
            return 11

        # Try marker
        page_width = max(pd.width for pd in pages) if pages else 800.0
        body_left = body_left_by_page.get(row.page, page_width * 0.21)
        indent_limit = body_left + 2.0
        marker_left_limit = min(page_width * 0.23, max(page_width * 0.14, body_left - 8.0))
        allow_subparts = (section != "Part A") or (section in full_sections)
        has_near_mark = bool(find_nearby_marks(row.page, row))
        marker = _parse_row_marker(row, page_width, section,
                                   current_top.get("number") if current_top else None,
                                   indent_limit=indent_limit,
                                   marker_left_limit=marker_left_limit,
                                   relaxed_margin=has_near_mark,
                                   allow_subparts=allow_subparts)
        if marker is not None and marker.get("type") in ("top", "top_sub"):
            obs_num = marker["number"]
            exp_num = expected_next_top()
            correct = False
            if str(obs_num) != str(exp_num):
                so, se = str(obs_num), str(exp_num)
                if se.endswith(so):
                    correct = True
                elif so.endswith(se) and (int(obs_num) - int(exp_num)) in (10, 20, 30, 40):
                    correct = True
                elif int(obs_num) >= 10 and int(exp_num) < 10 and int(obs_num) % 10 == int(exp_num):
                    correct = True
            if correct:
                marker = dict(marker)
                marker["number"] = str(exp_num)
                marker["number_corrected"] = True
            start_block(marker, row, current_top)
            if marker.get("number_corrected") and current_block is not None:
                current_block.review_flags.append("question_number_corrected_from_sequence")
            continue
        if marker is not None and marker.get("type") == "sub":
            # OCR sometimes drops the printed top-level number on an "a)"
            # subpart row. If the current top-level question already has an
            # a), this subpart starts the *next* top-level question.
            if (marker.get("sub") == "a" and allow_subparts
                    and current_top is not None):
                cur_num = str(current_top.get("number"))
                has_a = any(
                    b.section == section and str(b.question_number) == cur_num
                    and b.subquestion == "a" for b in blocks
                ) or (current_block is not None
                      and str(current_block.question_number) == cur_num
                      and current_block.subquestion == "a")
                if has_a:
                    exp_num = str(expected_next_top())
                    marker = {"type": "top_sub", "number": exp_num, "sub": "a",
                              "rest": marker.get("rest", "")}
                    start_block(marker, row, current_top)
                    if current_block is not None:
                        current_block.review_flags.append("question_number_inferred_from_subpart")
                    continue
            start_block(marker, row, current_top)
            continue
        # Unmarked question start: recover missing printed number/marker when
        # this row begins a new question (marks-column token, a clear starter,
        # or the first body row after PART A/instruction).
        if current_block is None and section is not None:
            near_marks = find_nearby_marks(row.page, row)
            words = re.findall(r"[A-Za-z]{2,}", text)
            looks_q = (
                bool(QUESTION_STARTER_RE.match(text))
                or bool(re.search(r"\?\s*$", text))
                or (text[:1].isupper() and len(words) >= 2)
            )
            if (len(words) >= 2 and not text.startswith("(")
                    and (near_marks or looks_q or section == "Part A")):
                exp_num = str(expected_next_top())
                m_sub = (re.match(r"^\(?([a-dA-D])\)?[.)]\s*\.?\s*(.*)$", text)
                         if allow_subparts else None)
                if m_sub:
                    marker = {"type": "sub", "number": None, "sub": m_sub.group(1).lower(),
                              "rest": m_sub.group(2).strip()}
                else:
                    marker = {"type": "top", "number": exp_num, "sub": None, "rest": text}
                start_block(marker, row, current_top)
                if current_block is not None:
                    current_block.review_flags.append("question_number_inferred_no_marker")
                    attach_mark(current_block, row)
                continue
        # Continuation row, or a subpart/question boundary whose printed marker
        # was missed by OCR.  A nearby unused marks-column token on a row where
        # the current block already has its mark is a strong boundary cue.
        if current_block is not None and len(text) >= 4:
            boundary_marks = find_nearby_marks(row.page, row)
            at_body_left = row.bbox[0] <= body_left + 6.0
            prev_row_text = (current_block.rows[-1].text.strip()
                             if current_block.rows else "")
            prev_terminal = bool(re.search(r"[.?!:;]\s*$", prev_row_text))
            fused_sub = bool(re.match(r"^[b-d]y[A-Z]", text))
            starts_new = (text[:1].isupper() or text[:1].isdigit()
                          or bool(QUESTION_STARTER_RE.match(text))
                          or (text[:1].islower() and at_body_left
                              and len(re.findall(r"[A-Za-z]{2,}", text)) >= 3
                              and (prev_terminal or fused_sub)
                              and not re.match(r"^[a-z]{1,2}\)$", text)))
            prev_has_mark = current_block.marks is not None
            if (boundary_marks and prev_has_mark and starts_new
                    and not text.startswith("(")):
                if not allow_subparts:
                    if str(current_block.question_number).isdigit():
                        next_num = str(int(current_block.question_number) + 1)
                        start_block({"type": "top", "number": next_num, "sub": None,
                                     "rest": text}, row, current_top)
                        if current_block is not None:
                            current_block.review_flags.append("question_number_inferred_from_marks")
                            attach_mark(current_block, row)
                        continue
                else:
                    prev_sub = current_block.subquestion
                    if prev_sub is None:
                        current_block.subquestion = "a"
                        current_block.review_flags.append("subquestion_a_inferred")
                        next_sub = "b"
                    elif prev_sub in "abcd" and prev_sub != "d":
                        next_sub = chr(ord(prev_sub) + 1)
                    else:
                        next_sub = None
                    if next_sub is not None:
                        start_block({"type": "sub", "number": None, "sub": next_sub,
                                     "rest": text}, row, current_top)
                        if current_block is not None:
                            current_block.review_flags.append("subquestion_inferred_from_marks")
                            attach_mark(current_block, row)
                        continue
            # Standard Part A question whose mark token is vertically centered
            # beside a multi-line/code block (e.g. last row ends far above the
            # mark): a clear imperative starter at the body column begins the
            # next numbered question.
            if (boundary_marks is None and not allow_subparts
                    and prev_has_mark and QUESTION_STARTER_RE.match(text)
                    and not row.table_like and str(current_block.question_number).isdigit()):
                unused_after = [
                    mk for mk in marks_by_page.get(row.page, [])
                    if new_mark_id(row.page, mk) not in used_mark_ids
                    and row.center - 6.0 <= (mk["bbox"][1] + mk["bbox"][3]) / 2.0 <= row.center + 60.0
                ]
                if unused_after:
                    next_num = str(int(current_block.question_number) + 1)
                    start_block({"type": "top", "number": next_num, "sub": None,
                                 "rest": text}, row, current_top)
                    if current_block is not None:
                        current_block.review_flags.append("question_number_inferred_from_marks")
                        attach_mark(current_block, row)
                    continue
            # Fallback for OCR-missed marks/numbers: a new sentence/question
            # starts on a row with a nearby unused mark even when the block's
            # mark was not attached yet (attach_mark will fix the old block).
            infer_text = text.lstrip()
            infer_words = re.findall(r"[A-Za-z]{2,}", infer_text)
            looks_like_start = bool(
                QUESTION_STARTER_RE.match(infer_text)
                or re.match(r"^[A-Z][A-Za-z]{2,}\b", infer_text)
            )
            infer_ok = (
                len(infer_words) >= 2
                and looks_like_start
                and not re.match(r"^[A-Za-z]\s*[=<>-]", infer_text)
                and not infer_text.startswith("(")
                and not row.table_like
            )
            if infer_ok and boundary_marks and current_block.marks is None:
                old_block = current_block
                attach_mark(old_block, old_block.start_row or row, only_if_missing=True)
                if old_block.marks is not None:
                    boundary_marks2 = find_nearby_marks(row.page, row)
                    if boundary_marks2:
                        if not allow_subparts:
                            next_num = str(int(old_block.question_number) + 1)
                            start_block({"type": "top", "number": next_num, "sub": None,
                                         "rest": text}, row, current_top)
                            if current_block is not None:
                                current_block.review_flags.append("question_number_inferred_from_marks")
                                attach_mark(current_block, row)
                            continue
                        else:
                            prev_sub = old_block.subquestion
                            next_sub = (chr(ord(prev_sub) + 1)
                                        if prev_sub and prev_sub in "abc" else None)
                            if prev_sub is None:
                                old_block.subquestion = "a"
                                old_block.review_flags.append("subquestion_a_inferred")
                                next_sub = "b"
                            if next_sub is not None:
                                start_block({"type": "sub", "number": None, "sub": next_sub,
                                             "rest": text}, row, current_top)
                                if current_block is not None:
                                    current_block.review_flags.append("subquestion_inferred_from_marks")
                                    attach_mark(current_block, row)
                                continue
        if current_block is None:
            # Could be stray text from a question whose marker was missed.
            if row.page and len(re.findall(r"[A-Za-z]", text)) >= 3:
                parse_issues.append(f"orphan_row_p{row.page}:{text[:60]}")
            continue
        current_block.rows.append(row)
        attach_mark(current_block, row, only_if_missing=True)
    finalize_block()

    # Assign marks-column tokens that sit beside a diagram/table (far from the
    # question's first text line) to the preceding question block on that page.
    blocks_by_page: dict[int, list[Block]] = {}
    for blk in blocks:
        if blk.start_row is not None:
            blocks_by_page.setdefault(blk.start_row.page, []).append(blk)
    for pg, blist in blocks_by_page.items():
        blist.sort(key=lambda b: b.start_row.center if b.start_row else 0.0)
        for mk in sorted(marks_by_page.get(pg, []), key=lambda m: (m["bbox"][1] + m["bbox"][3]) / 2.0):
            mid = new_mark_id(pg, mk)
            if mid in used_mark_ids:
                continue
            my = (mk["bbox"][1] + mk["bbox"][3]) / 2.0
            preceding = [b for b in blist if b.start_row and b.start_row.center <= my + 8.0]
            if not preceding:
                continue
            cand = preceding[-1]
            if cand.marks is not None:
                # try the next block if the token sits after its start? only if
                # nearer to it than to the preceding block
                nxt = None
                for b in blist:
                    if b.start_row and b.start_row.center > my - 2.0 and b is not cand:
                        nxt = b
                        break
                if nxt is not None and nxt.marks is None and abs((nxt.start_row.center) - my) < abs(cand.start_row.center - my):
                    cand = nxt
                else:
                    continue
            if cand.marks is None:
                # Do not steal a mark that is clearly after the next question's
                # start (would have been attached there already).
                nxt = None
                for b in blist:
                    if b.start_row and b.start_row.center > cand.start_row.center and b is not cand:
                        nxt = b
                        break
                if nxt is not None and my > nxt.start_row.center + 4.0:
                    continue
                used_mark_ids.add(mid)
                cand.marks = int(mk["value"])
                cand.marks_source = "extracted"
                cand.mark_bboxes.append(list(mk["bbox"]))

    # Convert blocks to specs with marks inference, validation fields.
    width_by_page = {pd.page: pd.width for pd in pages}
    height_by_page = {pd.page: pd.height for pd in pages}
    page_conf_by_page = {pd.page: pd.ocr_conf for pd in pages}
    part_a_is_full = "Part A" in full_sections
    specs: list[QuestionSpec] = []
    for blk in blocks:
        text = getattr(blk, "_text", _clean_block_text(blk))
        # remove any lingering leading marker prefix in text
        text = _strip_leading_marker_text(text, blk)
        text = _norm_space_multiline(text)
        marks = blk.marks
        marks_source = blk.marks_source
        pre_flags: list[str] = []
        decl_a = declared_by_section.get("Part A") or declared_part_a
        if (blk.section == "Part A" and not part_a_is_full
                and decl_a is not None and marks is not None and marks != decl_a):
            # Printed instruction "each question carries N marks" governs; a
            # differing mark-column token is an OCR misread.
            marks = decl_a
            marks_source = "declared_part_a"
            pre_flags.append("part_a_mark_corrected_from_instruction")
        if marks is None:
            if blk.section == "Part A" and not part_a_is_full and decl_a is not None:
                marks = decl_a
                marks_source = "inferred_declared_part_a"
            else:
                # try sibling/declared inference below after grouping
                pass
        bbox = _block_bbox(blk, images_by_page)
        flags = list(pre_flags) + list(blk.review_flags)
        if marks_source and marks_source.startswith("inferred"):
            flags.append("marks_inferred")
        specs.append(QuestionSpec(
            section=blk.section,
            question_number=blk.question_number,
            subquestion=blk.subquestion,
            text=text,
            marks=marks,
            module_number=blk.module_number,
            choice_group=blk.choice_group,
            source_page=blk.page,
            bbox=bbox,
            marks_source=marks_source,
            question_type=_classify_question_type(text),
            review_flags=flags,
            ocr_confidence=page_conf_by_page.get(blk.page),
            has_figure=bool(bbox.get("has_image")),
            rows=blk.rows,
            mark_bboxes=blk.mark_bboxes,
        ))

    # If a printed question has subparts b)/c) but no visible "a)" marker, its
    # first block is subpart a).
    by_top: dict[tuple[str, str], list[QuestionSpec]] = {}
    for sp in specs:
        by_top.setdefault((sp.section, sp.question_number), []).append(sp)
    for sp in specs:
        if sp.subquestion is not None:
            continue
        if sp.section == "Part A" and not part_a_is_full:
            continue
        siblings = [o for o in specs if o.section == sp.section
                    and o.question_number == sp.question_number and o is not sp]
        if any(o.subquestion for o in siblings) and not any(o.subquestion == "a" for o in siblings):
            sp.subquestion = "a"
            if "subquestion_a_inferred" not in sp.review_flags:
                sp.review_flags.append("subquestion_a_inferred")
            if sp.choice_group is None:
                for o in siblings:
                    if o.choice_group:
                        sp.choice_group = o.choice_group
                        break

    # Reconcile each section's declared per-question marks with the printed
    # per-question totals (OCR sometimes misreads 14 as I4/11/4).  The modal
    # sum of printed subpart marks is authoritative when it is consistent
    # across most questions in the section.
    for sec in sorted({s.section for s in specs}):
        sums = []
        for (ssec, num), grp in by_top.items():
            if ssec != sec or not grp:
                continue
            if all(g.marks is not None for g in grp):
                sums.append(sum(g.marks or 0 for g in grp))
        if not sums:
            continue
        mode_val, mode_count = Counter(sums).most_common(1)[0]
        # When the printed subpart marks consistently agree on a total across
        # most questions, that modal total fixes OCR misreads in the
        # instruction line (e.g. '14' read as '11').
        if len(sums) >= 2 and mode_count >= max(2, int(0.6 * len(sums))):
            declared_by_section[sec] = mode_val
        elif declared_by_section.get(sec) is None and len(sums) >= 1:
            declared_by_section[sec] = mode_val

    declared_part_a = declared_by_section.get("Part A")
    declared_part_b_total = declared_by_section.get("Part B")

    # Infer missing marks from the declared per-question total when clear.
    for (sec, num), group in by_top.items():
        decl = declared_by_section.get(sec)
        if not decl:
            continue
        if sec == "Part A" and not part_a_is_full:
            for g in group:
                if g.marks is None:
                    g.marks = decl
                    g.marks_source = "inferred_declared_part_a"
                    g.review_flags.append("marks_inferred")
            continue
        known = [g for g in group if g.marks is not None]
        missing = [g for g in group if g.marks is None]
        if not missing:
            continue
        if len(missing) == 1 and len(group) >= 2:
            s = sum((g.marks or 0) for g in known)
            inferred = decl - s
            if 1 <= inferred <= 30:
                missing[0].marks = inferred
                missing[0].marks_source = "inferred_from_question_total"
                missing[0].review_flags.append("marks_inferred_from_total")
        elif len(group) == 1 and len(missing) == 1:
            group[0].marks = decl
            group[0].marks_source = "inferred_declared_section"
            group[0].review_flags.append("marks_inferred")

    # Printed OR lines are preferred. If OCR missed an OR line between the two
    # questions of a module, apply the standard two-question-per-module choice
    # group to the second top-level question (flagged).
    mod_groups: dict[tuple[str, int], list[str]] = {}
    for sp in specs:
        if sp.module_number is None:
            continue
        key = (sp.section, int(sp.module_number))
        lst = mod_groups.setdefault(key, [])
        if sp.question_number not in lst:
            lst.append(sp.question_number)
    for (sec, mod), nums in mod_groups.items():
        if len(nums) != 2:
            continue
        if any(sp.choice_group for sp in specs if sp.section == sec
               and sp.question_number == nums[1]):
            continue
        choice = f"M{mod}-OR"
        for sp in specs:
            if sp.section == sec and sp.question_number == nums[1] and sp.choice_group is None:
                sp.choice_group = choice
                if "or_marker_inferred_from_module_pair" not in sp.review_flags:
                    sp.review_flags.append("or_marker_inferred_from_module_pair")

    # Standard 2019-scheme Part B (Q11-Q20, 5 modules x 2 questions): if OCR
    # missed/misread a module heading, restore module numbers from question order.
    part_b_tops: list[str] = []
    for sp in specs:
        if sp.section == "Part B" and sp.question_number not in part_b_tops:
            part_b_tops.append(sp.question_number)
    if (len(part_b_tops) == 10
            and all(str(x).isdigit() for x in part_b_tops)
            and [int(x) for x in part_b_tops] == list(range(11, 21))
            and any(sp.module_number is not None for sp in specs if sp.section == "Part B")):
        desired_for = {num: (idx // 2) + 1 for idx, num in enumerate(part_b_tops)}
        for sp in specs:
            if sp.section == "Part B" and sp.question_number in desired_for:
                want = desired_for[sp.question_number]
                if sp.module_number != want:
                    sp.module_number = want
                    if "module_assigned_from_question_order" not in sp.review_flags:
                        sp.review_flags.append("module_assigned_from_question_order")
        # choice groups: OR alternative is the second question of each pair
        for num, mod in desired_for.items():
            is_second = (int(num) % 2 == 0)
            for sp in specs:
                if sp.section == "Part B" and sp.question_number == num:
                    if is_second:
                        sp.choice_group = f"M{mod}-OR"
                    elif sp.choice_group and sp.choice_group.endswith("-OR"):
                        sp.choice_group = None

    pages_meta = [{"page": pd.page, "used_ocr": pd.used_ocr, "ocr_conf": pd.ocr_conf,
                   "lines": len(pd.lines)} for pd in pages]
    result = {
        "path": path,
        "page_count": len(doc),
        "specs": specs,
        "pages": pages_meta,
        "page_widths": width_by_page,
        "page_heights": height_by_page,
        "parse_issues": parse_issues,
        "declared_part_a_marks": declared_part_a,
        "declared_part_b_total": declared_part_b_total,
        "declared_section_marks": {k: v for k, v in declared_by_section.items() if v is not None},
        "full_sections": sorted(full_sections),
        "sections_with_modules": sorted(sections_with_modules),
        "ocr_pages": ocr_pages,
        "ocr_min_conf": min(ocr_confs) if ocr_confs else None,
        "ocr_mean_conf": (sum(ocr_confs) / len(ocr_confs)) if ocr_confs else None,
        "images_by_page": images_by_page,
        "marks_by_page": marks_by_page,
        "all_rows": all_rows,
    }
    doc.close()
    return result


def _compute_marker_prefix(marker: dict, row_text: str) -> str:
    mtype = marker.get("type")
    num = marker.get("number")
    sub = marker.get("sub")
    text = row_text.strip()
    if mtype == "top_sub" and num and sub:
        # Find the shortest prefix ending at the subpart marker.
        pat = re.compile(
            rf"^\(?\s*{re.escape(str(num))}\s*[.)]?\s*\(?{re.escape(sub)}\)?\s*[.)]?\s*\.?\s*",
            re.I,
        )
        m = pat.match(text)
        if m:
            return text[:m.end()]
        # fallback pattern from raw OCR token
        m = re.match(r"^\S+\s+\S+\s*", text)
        return m.group(0) if m else ""
    if mtype == "top" and num:
        pat = re.compile(rf"^\(?\s*{re.escape(str(num))}\s*[.)]?\s*", re.I)
        m = pat.match(text)
        if m:
            return text[:m.end()]
    if mtype == "sub" and sub:
        pat = re.compile(rf"^\(?\s*{re.escape(sub)}\)?\s*[.)]?\s*\.?\s*", re.I)
        m = pat.match(text)
        if m:
            return text[:m.end()]
    return ""


def _strip_leading_marker_text(text: str, block: Block) -> str:
    # Remove a leading marker token if it survived the prefix cleanup.
    prefix = getattr(block, "_prefix", "")
    if prefix and text.startswith(prefix.strip()):
        text = text[len(prefix.strip()):].lstrip(" .:-")
    # also generic cleanup: numbered/subpart markers at very start
    num = re.escape(str(block.question_number))
    sub = re.escape(block.subquestion) if block.subquestion else None
    patterns = []
    if sub:
        patterns.append(rf"^\(?\s*{num}\s*[.)]?\s*\(?{sub}\)?\s*[.)]?\s*\.?\s*")
        patterns.append(rf"^\(?\s*{sub}\)?\s*[.)]\s*\.?\s*")
    else:
        patterns.append(rf"^\(?\s*{num}\s*[.)]\s*")
        patterns.append(rf"^\(?\s*{num}\s+")
    for pat in patterns:
        new = re.sub(pat, "", text, count=1, flags=re.I)
        if new != text and re.search(r"[A-Za-z0-9]", new):
            text = new
            break
    return text.lstrip(" .:-").rstrip()


def _norm_space_multiline(text: str) -> str:
    lines = [_norm_space(x) for x in (text or "").split("\n")]
    return "\n".join(x for x in lines if x).strip()


def _block_bbox(block: Block, images_by_page: dict[int, list[list[float]]]) -> dict:
    segments_by_page: dict[int, list[float]] = {}
    for row in block.rows:
        bb = row.bbox
        cur = segments_by_page.get(row.page)
        if cur is None:
            segments_by_page[row.page] = list(bb)
        else:
            cur[0] = min(cur[0], bb[0]); cur[1] = min(cur[1], bb[1])
            cur[2] = max(cur[2], bb[2]); cur[3] = max(cur[3], bb[3])
        for mbb in block.mark_bboxes:
            pass
    # include assigned marks (within any row page)
    # marks do not carry page in mark_bboxes; add to start page or row page if near
    for mbb in block.mark_bboxes:
        # find a page whose row vertical range overlaps the mark
        placed = False
        for pg, cur in segments_by_page.items():
            if mbb[1] >= cur[1] - 15 and mbb[3] <= cur[3] + 15:
                cur[2] = max(cur[2], mbb[2]); cur[0] = min(cur[0], mbb[0])
                cur[1] = min(cur[1], mbb[1]); cur[3] = max(cur[3], mbb[3])
                placed = True
                break
        if not placed and segments_by_page:
            pg = block.page
            cur = segments_by_page.setdefault(pg, list(mbb))
            cur[0] = min(cur[0], mbb[0]); cur[1] = min(cur[1], mbb[1])
            cur[2] = max(cur[2], mbb[2]); cur[3] = max(cur[3], mbb[3])
    # include figures that lie between the block's start/end on each page
    has_image = False
    for pg, seg in list(segments_by_page.items()):
        for ib in images_by_page.get(pg, []):
            # image vertically overlapping the block region (including table/diagram below text)
            if ib[1] >= seg[1] - 10 and ib[1] <= seg[3] + 260:
                # only claim if it overlaps horizontally with text column
                if ib[0] < seg[2] + 80 and ib[2] > seg[0] - 40:
                    # Careful: a full-page scan background image covers everything; ignore
                    if (ib[2] - ib[0]) > 250 and (ib[3] - ib[1]) > 500:
                        continue
                    seg[0] = min(seg[0], ib[0]); seg[1] = min(seg[1], ib[1])
                    seg[2] = max(seg[2], ib[2]); seg[3] = max(seg[3], ib[3])
                    has_image = True
    segments = [{"page": pg, "bbox": [round(v, 2) for v in bb]}
                for pg, bb in sorted(segments_by_page.items())]
    return {"segments": segments, "has_image": has_image}


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def validate_extraction(parsed: dict[str, Any]) -> dict[str, Any]:
    specs: list[QuestionSpec] = parsed["specs"]
    issues: list[str] = list(parsed.get("parse_issues") or [])
    flags: list[str] = []
    if not specs:
        issues.append("no_questions_extracted")
        return {"valid": False, "issues": issues, "flags": flags}

    # OCR confidence guard.
    min_conf = parsed.get("ocr_min_conf")
    if min_conf is not None and min_conf < 0.55:
        flags.append(f"ocr_low_confidence:{min_conf}")
    if any((s.ocr_confidence is not None and s.ocr_confidence < 0.60) for s in specs):
        flags.append("low_confidence_page")

    # Duplicate keys, bad numbers, empty text.
    keys = [s.key() for s in specs]
    dup_keys = sorted({k for k in keys if keys.count(k) > 1}, key=str)
    if dup_keys:
        issues.append(f"duplicate_keys:{dup_keys[:5]}")
    for s in specs:
        if not re.fullmatch(r"\d{1,2}", str(s.question_number)):
            issues.append(f"non_numeric_question_number:{s.question_number}")
        if not re.search(r"[A-Za-z]{2,}", s.text or ""):
            issues.append(f"too_short_text:{s.key()}")
        if len(s.text or "") > 7000:
            issues.append(f"implausibly_long_question:{s.key()}")
        # internal compound markers from merged independent questions
        internal = re.findall(
            r"(?:^|\s)\d{1,2}\s*[.)]\s*(?:Define|Explain|Describe|Discuss|Compare|"
            r"Differentiate|Distinguish|List|State|Write|What|How|Why|Draw|Show|"
            r"Find|Determine|Calculate|Derive|Prove|Construct|Design|Consider|"
            r"Given|Identify|Mention|Illustrate|Sketch|Analyze|Analyse|Justify|"
            r"Evaluate|Solve|Compute|Obtain|Apply|Examine|Prepare|Develop)\b",
            s.text or "", re.I)
        if len(internal) >= 2:
            flags.append(f"suspicious_internal_numbering:{s.key()}")

    # Sections present. KTU papers have Part A and Part B, optionally Part C+.
    section_names = {s.section for s in specs}
    if not any(x.lower() == "part a" for x in section_names):
        issues.append("part_a_missing")
    if not any(x.lower() == "part b" for x in section_names):
        issues.append("part_b_missing")

    by_sec: dict[str, list[QuestionSpec]] = {}
    section_order: list[str] = []
    for s in specs:
        by_sec.setdefault(s.section, []).append(s)
        if s.section not in section_order:
            section_order.append(s.section)

    declared: dict[str, int] = dict(parsed.get("declared_section_marks") or {})
    if not declared:
        if parsed.get("declared_part_a_marks"):
            declared["Part A"] = int(parsed["declared_part_a_marks"])
        if parsed.get("declared_part_b_total"):
            declared["Part B"] = int(parsed["declared_part_b_total"])

    # Section sequence checks (contiguous top-level numbering, continuous
    # across sections: Part A 1..N, Part B N+1.., Part C ...).
    prev_max = 0
    for idx, sec in enumerate(section_order):
        group = by_sec[sec]
        top_nums: list[int] = []
        for s in group:
            if not str(s.question_number).isdigit():
                continue
            n = int(s.question_number)
            if n not in top_nums:
                top_nums.append(n)
        if sec.lower() == "part a":
            if top_nums and top_nums != list(range(1, len(top_nums) + 1)):
                issues.append(f"part_a_number_sequence:{top_nums[:15]}")
        else:
            if top_nums:
                if top_nums != sorted(top_nums):
                    issues.append(f"reading_order:{sec}:{top_nums[:15]}")
                sorted_top = sorted(top_nums)
                if sorted_top != list(range(sorted_top[0], sorted_top[0] + len(sorted_top))):
                    if sec.lower() == "part b":
                        issues.append(f"part_b_number_gap:{sorted_top[:20]}")
                    else:
                        issues.append(f"{sec.lower().replace(' ', '_')}_number_gap:{sorted_top[:20]}")
                if idx > 0 and prev_max and sorted_top[0] != prev_max + 1:
                    if sec.lower() == "part b":
                        issues.append(f"part_b_start_after_part_a:{sorted_top[0]}!=max{prev_max}+1")
                    else:
                        issues.append(
                            f"{sec.lower().replace(' ', '_')}_start_after_previous:"
                            f"{sorted_top[0]}!=max{prev_max}+1"
                        )
        if top_nums:
            prev_max = max(top_nums)
        # subpart sequence per top-level question
        by_num: dict[str, list[QuestionSpec]] = {}
        for s in group:
            by_num.setdefault(s.question_number, []).append(s)
        for num, items in by_num.items():
            subs = [s.subquestion for s in items if s.subquestion]
            if subs:
                expected = [chr(ord("a") + i) for i in range(len(subs))]
                if subs != expected:
                    issues.append(f"subpart_sequence:{sec}:{num}:{subs}")

    # Modules: only validate when the paper prints module headings in a section.
    sections_with_modules = set(parsed.get("sections_with_modules") or [])
    for sec, group in by_sec.items():
        has_modules = (sec in sections_with_modules
                       or any(s.module_number is not None for s in group))
        if not has_modules:
            continue
        missing_module = [s.key() for s in group if s.module_number is None]
        if missing_module:
            issues.append(f"missing_module:{missing_module[:5]}")
        mods_seen = []
        for s in group:
            if s.module_number is not None and (not mods_seen or mods_seen[-1] != s.module_number):
                if s.module_number not in mods_seen:
                    mods_seen.append(s.module_number)
        if mods_seen != sorted(mods_seen):
            issues.append(f"module_order:{mods_seen}")
        if mods_seen and sorted(mods_seen) != list(range(min(mods_seen), max(mods_seen) + 1)):
            issues.append(f"module_gap:{sorted(mods_seen)}")
        # A module normally offers exactly two alternative questions (OR pair).
        # More than two usually means a later module heading was misread.
        for mod in mods_seen:
            nums_in_mod = []
            for s in group:
                if s.module_number == mod and s.question_number not in nums_in_mod:
                    nums_in_mod.append(s.question_number)
            if len(nums_in_mod) > 2:
                issues.append(f"module_too_many_questions:{sec}:{mod}:{len(nums_in_mod)}")

    # Marks validation per section's declared per-question total.
    missing_marks = [s.key() for s in specs if s.marks is None]
    if missing_marks:
        flags.append(f"marks_missing:{len(missing_marks)}")
        issues.append(f"marks_missing:{missing_marks[:5]}")
    for (sec, num), items in by_top_group(specs).items():
        decl = declared.get(sec)
        if not decl:
            continue
        vals = [s.marks for s in items if s.marks is not None]
        if len(vals) == len(items) and vals and sum(vals) != decl:
            flags.append(f"marks_sum_mismatch:{sec}:{num}:{sum(vals)}!={decl}")

    # OR groups: modules with two top-level questions should have an OR marker on
    # the second one; if both lack choice_group flag for review.
    for sec in section_order:
        group = by_sec[sec]
        if not (sec in sections_with_modules or any(s.module_number is not None for s in group)):
            continue
        mods = sorted({s.module_number for s in group if s.module_number is not None})
        for mod in mods:
            mod_items = [s for s in group if s.module_number == mod]
            nums = []
            for s in mod_items:
                if s.question_number not in nums:
                    nums.append(s.question_number)
            if len(nums) >= 2:
                grouped = [n for n in nums
                           if any(s.choice_group for s in mod_items if s.question_number == n)]
                if not grouped and declared.get(sec):
                    flags.append(f"or_marker_missing_module_{mod}")

    if issues:
        return {"valid": False, "issues": issues, "flags": flags}
    return {"valid": True, "issues": [], "flags": flags}


def by_top_group(specs: list[QuestionSpec]) -> dict[tuple[str, str], list[QuestionSpec]]:
    out: dict[tuple[str, str], list[QuestionSpec]] = {}
    for s in specs:
        out.setdefault((s.section, s.question_number), []).append(s)
    return out


# ---------------------------------------------------------------------------
# Snippet rendering
# ---------------------------------------------------------------------------


def _image_dark_ratio(im: Image.Image) -> float:
    arr = np.asarray(im.convert("L"), dtype=np.uint8)
    if arr.size == 0:
        return 0.0
    return float((arr < 220).mean())


def render_snippet(path: str, spec: QuestionSpec, paper_id: int, question_id: int,
                   out_root: Path | None = None) -> dict[str, Any]:
    """Render tight single-question crop(s); stacks pages for multi-page questions."""
    out_root = out_root or (PROJECT_ROOT / "data" / "extracted-figures" / "snippets")
    dest_dir = out_root / f"paper-{paper_id}"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"q{question_id}.png"
    doc = pymupdf.open(path)
    segments = (spec.bbox or {}).get("segments") or []
    if not segments:
        segments = [{"page": spec.source_page or 1,
                     "bbox": [0, 0, doc[0].rect.width, doc[0].rect.height]}]
    rendered: list[Image.Image] = []
    try:
        for seg in segments:
            pno = int(seg.get("page") or spec.source_page or 1)
            if pno < 1 or pno > len(doc):
                continue
            page = doc[pno - 1]
            pw, ph = float(page.rect.width), float(page.rect.height)
            bb = seg.get("bbox") or [0, 0, pw, ph]
            x0 = max(0.0, float(bb[0]) - 4.0)
            y0 = max(0.0, float(bb[1]) - 4.0)
            x1 = min(pw - 2.0, max(float(bb[2]) + 6.0, pw * 0.88))
            y1 = min(ph - 2.0, float(bb[3]) + 4.0)
            if x1 <= x0 + 10 or y1 <= y0 + 5:
                continue
            if x1 < pw * 0.88:
                x1 = min(pw - 2.0, pw * 0.88)
            rect = pymupdf.Rect(x0, y0, x1, y1)
            pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=rect, alpha=False)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            rendered.append(img)
        if not rendered:
            raise ValueError("no_snippet_segments_rendered")
        if len(rendered) == 1:
            final = rendered[0]
        else:
            gap = 12
            w = max(im.width for im in rendered)
            h = sum(im.height for im in rendered) + gap * (len(rendered) - 1)
            final = Image.new("RGB", (w, h), "white")
            y = 0
            for im in rendered:
                final.paste(im, (0, y))
                y += im.height + gap
        tmp = dest.with_name(dest.stem + ".part.png")
        final.save(tmp)
        tmp.replace(dest)
    finally:
        doc.close()
    with Image.open(dest) as im:
        im.verify()
    with Image.open(dest) as im:
        w, h = im.size
        dark = _image_dark_ratio(im)
    ok = w >= 100 and h >= 28 and dark >= 0.003
    return {
        "ok": ok,
        "file_path": str(dest),
        "url": f"/figures/snippets/paper-{paper_id}/q{question_id}.png",
        "width": w, "height": h, "dark_ratio": round(dark, 5),
    }


def serialize_spec(spec: QuestionSpec) -> dict[str, Any]:
    return {
        "section": spec.section,
        "question_number": spec.question_number,
        "subquestion": spec.subquestion,
        "text": spec.text,
        "marks": spec.marks,
        "module_number": spec.module_number,
        "choice_group": spec.choice_group,
        "source_page": spec.source_page,
        "bbox": spec.bbox,
        "marks_source": spec.marks_source,
        "question_type": spec.question_type,
        "review_flags": spec.review_flags,
        "ocr_confidence": spec.ocr_confidence,
        "has_figure": spec.has_figure,
    }


def _pdf_looks_like_scan(path: str) -> bool:
    """True if any page is dominated by a large embedded scan image."""
    try:
        doc = pymupdf.open(path)
    except Exception:
        return False
    try:
        for page in doc:
            w, h = float(page.rect.width), float(page.rect.height)
            if w <= 0 or h <= 0:
                continue
            try:
                infos = page.get_image_info()
            except Exception:
                infos = []
            for info in infos:
                bb = info.get("bbox")
                if not bb:
                    continue
                if (bb[2] - bb[0]) >= w * 0.5 and (bb[3] - bb[1]) >= h * 0.5:
                    return True
    finally:
        doc.close()
    return False


def parse_and_validate(path: str, **kwargs) -> tuple[dict[str, Any], dict[str, Any]]:
    def _vkey(v: dict[str, Any]) -> tuple[int, int, int]:
        return (0 if v.get("valid") else 1,
                len(v.get("issues") or []), len(v.get("flags") or []))

    def _bad_marks_flags(v: dict[str, Any]) -> bool:
        return any(str(f).startswith(("marks_sum_mismatch", "marks_missing"))
                   for f in (v.get("flags") or []))

    def _better(res: dict[str, Any], res_val: dict[str, Any]) -> None:
        nonlocal best
        if _vkey(res_val) < _vkey(best[1]):
            best = (res, res_val)

    bulk_fast = os.environ.get("EXTRACTION_FAST_BULK", "").lower() in ("1", "true", "yes")
    scan_like = _pdf_looks_like_scan(path)
    parsed = parse_paper(path, **kwargs)
    validation = validate_extraction(parsed)
    best = (parsed, validation)
    fast_ocr = os.environ.get("EXTRACTION_FAST_OCR", "").lower() in ("1", "true", "yes")
    n_pages = len(parsed.get("pages", []))
    # A valid parse with marks inconsistencies on a short scan can still be
    # improved by re-reading the scan (otherwise we return immediately).
    need_flag_ocr = bool(
        validation["valid"] and _bad_marks_flags(validation)
        and not kwargs.get("force_ocr") and scan_like
        and n_pages <= 2 and not bulk_fast
    )
    if validation["valid"] and not need_flag_ocr:
        return parsed, validation

    structural_prefixes = (
        "part_a_", "part_b_", "part_c_", "part_d_", "part_e_",
        "duplicate_keys", "reading_order", "subpart_sequence",
        "missing_module", "module_order", "module_gap",
        "empty_question_text", "orphan_row", "too_short_text",
        "non_numeric_question_number", "no_questions_extracted",
    )

    def _can_finish(res_val: dict[str, Any]) -> bool:
        if not res_val.get("valid"):
            return False
        if _bad_marks_flags(res_val) and scan_like and n_pages <= 2 and not kwargs.get("force_ocr"):
            return False
        return True

    # Retry 1: recover missing native margin digits/marks.
    if not kwargs.get("force_ocr"):
        has_native = any(not p["used_ocr"] for p in parsed.get("pages", []))
        if has_native and not kwargs.get("digit_fallback_native"):
            rk = dict(kwargs)
            rk["digit_fallback_native"] = True
            retry = parse_paper(path, **rk)
            retry_val = validate_extraction(retry)
            _better(retry, retry_val)
            if _can_finish(retry_val):
                return retry, retry_val

    # Retry 1b: verify leading question-number glyphs from the scan image only
    # when numbering/duplicate defects remain (e.g. 6 misread as 5).
    numeric_issue_prefixes = (
        "part_a_number_sequence", "part_b_number_gap", "part_c_number_gap",
        "part_d_number_gap", "part_e_number_gap", "part_b_start_after_part_a",
        "duplicate_keys", "reading_order", "non_numeric_question_number",
    )
    if (best and not best[1]["valid"] and not kwargs.get("force_ocr")
            and not kwargs.get("verify_leading_numbers")
            and any(str(iss).startswith(numeric_issue_prefixes)
                    for iss in (best[1].get("issues") or []))
            and any(not p["used_ocr"] for p in best[0].get("pages", []))
            and scan_like):
        rk = dict(kwargs)
        rk["digit_fallback_native"] = True
        rk["verify_leading_numbers"] = True
        retry = parse_paper(path, **rk)
        retry_val = validate_extraction(retry)
        _better(retry, retry_val)
        if _can_finish(retry_val):
            return retry, retry_val

    # Retry 2: merge secondary OCR resolution for OCR pages with short,
    # structural/numbering or marks inconsistencies.
    has_ocr = any(p["used_ocr"] for p in parsed.get("pages", []))
    ocr_pages_initial = parsed.get("ocr_pages") or []
    if (has_ocr and not kwargs.get("secondary_ocr") and not fast_ocr
            and not bulk_fast
            and len(ocr_pages_initial) <= 2
            and len(best[1].get("issues") or []) <= 6):
        r2_issue_ok = any(str(iss).startswith(structural_prefixes)
                          for iss in (best[1].get("issues") or []))
        r2_flag_ok = (not (best[1].get("issues") or [])
                      and _bad_marks_flags(best[1])
                      and len(best[1].get("flags") or []) <= 2)
        if r2_issue_ok or r2_flag_ok:
            rk = dict(kwargs)
            rk["digit_fallback_native"] = True
            rk["secondary_ocr"] = True
            retry = parse_paper(path, **rk)
            retry_val = validate_extraction(retry)
            _better(retry, retry_val)
            if _can_finish(retry_val):
                return retry, retry_val

    # Retry 3: native scan PDFs with a noisy OCR text layer -> re-OCR rendered
    # pages. Expensive: restrict to short papers with structural defects (or
    # up to 3 pages with 4+ structural defects / marks flags on <=2 pages).
    has_native = any(not p["used_ocr"] for p in best[0].get("pages", []))
    bp = len(best[0].get("pages", []))
    b_issues = best[1].get("issues") or []
    best_structural = any(str(iss).startswith(structural_prefixes) for iss in b_issues)
    ocr_eligible = bool(
        not bulk_fast and scan_like and has_native and not kwargs.get("force_ocr")
        and (
            (bp <= 2 and (
                (not best[1]["valid"] and best_structural)
                or need_flag_ocr
                or (not best[1]["valid"] and _bad_marks_flags(best[1])
                    and any(str(iss).startswith(structural_prefixes) for iss in b_issues))
            ))
            or (bp == 3 and len(b_issues) >= 4 and best_structural)
        )
    )
    if ocr_eligible:
        rk = dict(kwargs)
        rk["force_ocr"] = True
        rk["digit_fallback_native"] = False
        rk["secondary_ocr"] = False
        rk["verify_leading_numbers"] = False
        retry = parse_paper(path, **rk)
        retry_val = validate_extraction(retry)
        _better(retry, retry_val)
        if (not retry_val["valid"] and not fast_ocr
                and not kwargs.get("secondary_ocr")
                and len(retry.get("pages", [])) <= 2
                and len(retry_val.get("issues") or []) <= 4
                and any(str(iss).startswith(structural_prefixes)
                        for iss in (retry_val.get("issues") or []))):
            rk["secondary_ocr"] = True
            retry2 = parse_paper(path, **rk)
            retry2_val = validate_extraction(retry2)
            _better(retry2, retry2_val)
    return best


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("usage: python audit/extraction_engine_v2.py <pdf> [...]")
        raise SystemExit(2)
    for p in sys.argv[1:]:
        parsed, val = parse_and_validate(p)
        print(json.dumps({
            "path": p,
            "valid": val["valid"],
            "issues": val["issues"],
            "flags": val["flags"],
            "declared_a": parsed["declared_part_a_marks"],
            "declared_b": parsed["declared_part_b_total"],
            "ocr_pages": parsed["ocr_pages"],
            "count": len(parsed["specs"]),
            "questions": [{
                "section": s.section, "q": s.question_number, "sub": s.subquestion,
                "marks": s.marks, "module": s.module_number, "choice": s.choice_group,
                "page": s.source_page, "text": s.text[:180],
            } for s in parsed["specs"]],
        }, indent=2, ensure_ascii=False))
