"""OCR fallback for question papers that are scans without a usable text layer.

Uses RapidOCR (ONNX runtime, CPU) so no system packages are required. Every OCR
result carries a mean confidence and low-confidence pages are flagged for review.
The OCR text is never treated as ground truth: it is stored next to the source
document and marked as machine transcription.
"""

import io
import json
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image
from rapidocr_onnxruntime import RapidOCR

from ingestion.config import EXTRACTED_TEXT_DIR

_engine: RapidOCR | None = None


def _limit_onnx_threads(n_threads: int) -> None:
    """RapidOCR's OrtInferSession leaves ONNX thread counts at all-cores.

    In worker pools this oversubscribes badly; allow a bounded per-process
    thread count via EXTRACTION_OCR_THREADS (0/empty keeps library default).
    """
    if n_threads <= 0:
        return
    import rapidocr_onnxruntime.utils as _rou
    if getattr(_rou, "_thread_limit_applied", None) == n_threads:
        return
    orig_so = getattr(_rou, "_orig_SessionOptions", None) or _rou.SessionOptions
    _rou._orig_SessionOptions = orig_so

    class _LimitedSessionOptions(orig_so):  # type: ignore[misc, valid-type]
        def __init__(self):
            super().__init__()
            self.intra_op_num_threads = n_threads
            self.inter_op_num_threads = 1

    _rou.SessionOptions = _LimitedSessionOptions
    _rou._thread_limit_applied = n_threads


def _get_engine() -> RapidOCR:
    global _engine
    if _engine is None:
        import os
        try:
            threads = int(os.environ.get("EXTRACTION_OCR_THREADS", "0") or 0)
        except ValueError:
            threads = 0
        _limit_onnx_threads(threads)
        _engine = RapidOCR()
    return _engine


@dataclass
class OcrLine:
    text: str
    confidence: float
    box: list[list[float]] = field(default_factory=list)


@dataclass
class OcrPage:
    page: int
    text: str
    mean_confidence: float
    lines: list[OcrLine]

    @property
    def low_confidence(self) -> bool:
        return self.mean_confidence < 0.70


def _render(page: pymupdf.Page, dpi: int = 220) -> np.ndarray:
    pix = page.get_pixmap(dpi=dpi)
    img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    return np.array(img)


def _reading_order(lines: list[OcrLine]) -> list[OcrLine]:
    def key(line: OcrLine) -> tuple[float, float]:
        y = min(p[1] for p in line.box) if line.box else 0.0
        x = min(p[0] for p in line.box) if line.box else 0.0
        return (round(y / 18), x)

    return sorted(lines, key=key)


def ocr_page(page: pymupdf.Page, page_number: int) -> OcrPage:
    result, _ = _get_engine()(_render(page))
    lines: list[OcrLine] = []
    for box, text, confidence in result or []:
        try:
            conf = float(confidence)
        except (TypeError, ValueError):
            conf = 0.0
        lines.append(OcrLine(text=str(text).strip(), confidence=conf,
                             box=[[float(x), float(y)] for x, y in box]))
    lines = _reading_order([ln for ln in lines if ln.text])
    mean_conf = (sum(ln.confidence for ln in lines) / len(lines)) if lines else 0.0
    return OcrPage(
        page=page_number,
        text="\n".join(ln.text for ln in lines),
        mean_confidence=round(mean_conf, 4),
        lines=lines,
    )


def ocr_pdf(path: Path, pages: list[int] | None = None,
            dpi: int = 220) -> dict[int, OcrPage]:
    doc = pymupdf.open(path)
    wanted = pages or list(range(1, len(doc) + 1))
    out: dict[int, OcrPage] = {}
    for number in wanted:
        if 1 <= number <= len(doc):
            out[number] = ocr_page(doc[number - 1], number)
    return out


def persist_ocr(document_id: str, pages: dict[int, OcrPage]) -> Path:
    target = EXTRACTED_TEXT_DIR / document_id / "ocr"
    target.mkdir(parents=True, exist_ok=True)
    for number, page in pages.items():
        (target / f"page-{number:03d}.txt").write_text(page.text)
        (target / f"page-{number:03d}.json").write_text(json.dumps({
            "page": number,
            "mean_confidence": page.mean_confidence,
            "low_confidence": page.low_confidence,
            "lines": [
                {"text": ln.text, "confidence": ln.confidence, "box": ln.box}
                for ln in page.lines
            ],
            "note": "Machine OCR transcription. Verify against the original page.",
        }, indent=2))
    return target
