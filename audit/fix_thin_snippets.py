"""Re-render thin/question-split PDF question snippets using full printed question blocks.

Targets snippets whose height is below a threshold (default 60px at 2x, i.e. <30pt)
or whose captured crop is nearly blank, and uses the page's printed question numbers
to find the correct start line and next-question boundary instead of anchoring only
to OCR word overlap (which breaks on split multi-line OCR rows).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

import pymupdf
from PIL import Image

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

AUDIT = Path(__file__).resolve().parent
sys.path.insert(0, str(AUDIT))
from generate_question_snippets import page_data, words, QUESTION_STARTER  # noqa: E402

from sqlalchemy import select  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import ExaminationPaper, Question, SourceDocument  # noqa: E402

NUMBER_ONLY = re.compile(r"^\s*(\d{1,2})\s*[.)]?\s*$")
NUMBER_PREFIX = re.compile(r"^\s*(\d{1,2})\s*[.)]?\s+\S")
SUB_PREFIX = re.compile(r"^\s*([a-d])\s*[.)]\s+\S")


def load_rows(threshold: int, limit: int = 0) -> list[dict]:
    with SessionLocal() as db:
        rows = db.execute(
            select(Question.id, Question.paper_id, Question.question_text,
                   Question.source_page, Question.question_number, Question.section,
                   SourceDocument.file_path)
            .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
            .join(SourceDocument, SourceDocument.id == ExaminationPaper.source_document_id)
            .where(Question.source_page.is_not(None),
                   SourceDocument.file_path.is_not(None),
                   SourceDocument.file_path != "")
            .order_by(Question.paper_id, Question.source_page, Question.id)
        ).all()
    out = []
    for qid, pid, text, page, qno, section, path in rows:
        img = PROJECT / "data" / "extracted-figures" / "snippets" / f"paper-{pid}" / f"q{qid}.png"
        if not img.exists():
            continue
        try:
            with Image.open(img) as im:
                h = im.height
        except Exception:
            continue
        if h < threshold:
            out.append({"question_id": qid, "paper_id": pid, "question_text": text or "",
                        "page": int(page), "qno": qno, "section": section,
                        "path": path, "height": h})
    if limit:
        out = out[:limit]
    return out


def median_baseline(lines: list, text: str, best: int) -> float:
    """Return the median text baseline of normal-size spans for the anchor line.

    Some PDFs have one oversized final-word span whose bbox extends ~7pt above the
    rest of the line; using the median span baseline avoids dragging the crop up
    into the previous question.
    """
    try:
        import statistics

        target = lines[best][1]
        doc = pymupdf.open(lines._path) if hasattr(lines, "_path") else None
    except Exception:
        return 0.0
    if doc is None:
        return 0.0
    try:
        page = doc[lines._page_no - 1]
        sizes = []
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:
                continue
            for line in block["lines"]:
                joined = "".join(span["text"] for span in line["spans"]).strip()
                if joined == target:
                    sizes = [span["origin"][1] for span in line["spans"]
                             if span["size"] < 14 and span["text"].strip()]
                    break
            if sizes:
                break
        return statistics.median(sizes) if sizes else 0.0
    finally:
        doc.close()


def find_block(lines: list, text: str, qno: int | None, page_width: float,
               baselines: list[float] | None = None) -> tuple[int, int]:
    """Return (start_index, end_index_exclusive) of the printed question block."""
    needle = set(words(text))
    xs = sorted(b[0] for b, _ in lines)
    left = xs[int(0.1 * (len(xs) - 1))] if xs else 120.0
    num_x_max = min(left + 30, page_width * 0.32)

    # Locate printed question numbers on the left margin.
    markers: list[tuple[int, int, float, bool]] = []  # (index, number, y, is_sub)
    for i, (b, t) in enumerate(lines):
        s = t.strip()
        # Number markers sit in the left margin; sub-part markers (a)/b)) are
        # indented further, so the margin gate must not skip them.
        if b[0] <= num_x_max:
            m = NUMBER_ONLY.match(s)
            if m and 1 <= int(m.group(1)) <= 40:
                markers.append((i, int(m.group(1)), b[1], False))
                continue
            m = NUMBER_PREFIX.match(s)
            if m and 1 <= int(m.group(1)) <= 40 and b[0] <= left + 45:
                markers.append((i, int(m.group(1)), b[1], False))
                continue
        m = SUB_PREFIX.match(s)
        if m and b[0] <= left + 90:
            markers.append((i, 0, b[1], True))

    # Prefer the earliest high-scoring line: on pages with repeated topic words,
    # a later question can tie the exact short fragment being located.
    def y_at(i: int) -> float:
        return baselines[i] if baselines and baselines[i] else lines[i][0][1]

    scored = [(len(needle & set(words(t))), i) for i, (_, t) in enumerate(lines)]
    best_score = max((s for s, _ in scored), default=0)
    tied = [i for s, i in scored if s >= max(1, best_score - 1)]
    try:
        qnum = int(qno) if qno not in (None, "") else None
    except (TypeError, ValueError):
        qnum = None
    # Anchor among the top-scoring lines to the earliest one unless the printed
    # question number appears in the left margin (then use the nearest number).
    if qnum and tied:
        qmarkers = [y_at(mi) for mi, n, _, is_sub in markers if n == qnum and not is_sub]
        if qmarkers:
            best = min(tied, key=lambda i: min(abs(y_at(i) - y) for y in qmarkers))
        else:
            best = min(tied)
    else:
        best = min(tied) if tied else 0
    sy = y_at(best)
    start = best

    # If a printed question number matching qno sits in the same visual row as the
    # anchor (or immediately above), start from that number line. This handles OCR
    # rows that are split into several text lines (e.g. continuation fragments).
    if qnum and not re.match(r"^[a-d]\s*\)", lines[best][1].strip()):
        candidates = [(abs(y_at(mi) - sy), mi, y_at(mi)) for mi, n, _, is_sub in markers
                      if n == qnum and not is_sub and y_at(mi) <= sy + 12]
        if candidates:
            _, mi, my = min(candidates)
            # Only snap when the printed number sits on the same question block.
            # A qno marker far above belongs to an earlier sub-question (e.g. 18 a)
            # when this row is 18 b)), and snapping to it crops the wrong question.
            if sy - my <= 20:
                start = mi
                sy = my

    # Next boundary: earliest marker below sy+8 that is a new question or a question starter,
    # or a structural section header (PART A/B, Module N, OR) which must never be part of a question crop.
    cut = y_at(len(lines) - 1) + 10
    next_y = None
    section_head = re.compile(r"^(PART\s+[AB]|Modul[e€]\s*-?\s*(?:\d+|[IVXl]+)\b|OR)\b", re.I)
    block_top = min(lines[j][0][1] for j in range(start, min(start + 3, len(lines))))
    for i in range(start + 1, len(lines)):
        b, t = lines[i]
        by = y_at(i)
        if by <= block_top + 6:
            continue
        s = t.strip()
        if section_head.match(s):
            next_y = by - 2
            break
        is_marker = any(i == mi for mi, _, _, _ in markers)
        if is_marker:
            next_y = by - 2
            break
        if s[:1].isupper() and QUESTION_STARTER.match(s) and b[0] <= left + 90:
            head = " ".join(words(s)[:5])
            if head and head not in " ".join(words(text)):
                next_y = by - 2
                break
    if next_y is not None:
        cut = min(cut, next_y)

    end = start
    for i in range(start + 1, len(lines)):
        if y_at(i) >= cut - 1:
            break
        end = i
    if end == start and end + 1 < len(lines) and y_at(end + 1) - sy < 20:
        next_text = lines[end + 1][1].strip()
        next_is_marker = any(end + 1 == mi for mi, _, _, _ in markers)
        if not next_is_marker and not section_head.match(next_text):
            end += 1
    return start, min(end + 1, len(lines))


def line_baselines(path: str, page: int, lines: list) -> list[float]:
    """Median baseline of normal-size spans for each text line on a PDF page."""
    import statistics

    result = [0.0] * len(lines)
    try:
        doc = pymupdf.open(path)
        try:
            page_obj = doc[page - 1]
            norm: dict[str, list[float]] = {}
            for block in page_obj.get_text("dict")["blocks"]:
                if block.get("type") != 0:
                    continue
                for line in block["lines"]:
                    joined = "".join(span["text"] for span in line["spans"]).strip()
                    vals = [span["origin"][1] for span in line["spans"]
                            if span["size"] < 14 and span["text"].strip()]
                    if joined and vals:
                        norm.setdefault(joined, []).append(statistics.median(vals))
            prev = -1e9
            for i, (b, t) in enumerate(lines):
                # A page can repeat the same text (e.g. "a) What are ...?" twice);
                # keep every candidate and choose the one nearest this line's bbox
                # so a duplicate elsewhere on the page cannot drag the crop.
                candidates = norm.get(t.strip(), [])
                y = 0.0
                if candidates:
                    midpoint = (b[1] + b[3]) / 2
                    y = min(candidates, key=lambda v: abs(v - midpoint))
                # Reject baselines far from the PDF line bbox or out of vertical order.
                # Some PDFs inflate the bbox with an oversized last-word span (~7pt),
                # so allow the median baseline slightly above bbox.y0 as long as it
                # remains inside the bbox and in order.
                if y and (y < b[1] - 10 or y > b[3] + 2 or y < prev - 2):
                    y = 0.0
                result[i] = y
                prev = y if y else b[1]
        finally:
            doc.close()
    except Exception:
        pass
    return result


def render(row: dict) -> dict:
    qid, pid, path, page = row["question_id"], row["paper_id"], row["path"], row["page"]
    dest = PROJECT / "data" / "extracted-figures" / "snippets" / f"paper-{pid}" / f"q{qid}.png"
    url = f"/figures/snippets/paper-{pid}/q{qid}.png"
    try:
        lines, images, width, height = page_data(path, page)
        if not lines:
            return {"question_id": qid, "paper_id": pid, "ok": False, "reason": "no lines"}
        baselines = line_baselines(path, page, lines)
        start, end = find_block(lines, row["question_text"], row["qno"], width, baselines)
        region = lines[start:end]
        x0 = max(0, min(b[0] for b, _ in region) - 4)
        x1 = min(width - 12, max([b[2] for b, _ in region] + [width * 0.85]))
        def y_line(i: int) -> float:
            return baselines[i] if baselines[i] else lines[i][0][1]

        # Keep the pad tight: OCR baselines are unavailable for image-only PDFs
        # (line_baselines returns zeros), and the old 10pt top pad bled into the
        # previous question's descenders. 2.5pt clears the glyphs without overlap.
        top_pad = 2.5
        # A leading printed number marker can have an inflated OCR bbox (22pt tall)
        # that reaches into the previous question's descenders. Anchor the top on the
        # first real text line of the block when it follows the marker in the same row.
        top_index = start
        if len(region) > 1 and re.fullmatch(r"\d{1,2}", lines[start][1].strip()):
            if lines[start + 1][0][1] - lines[start][0][1] < 22:
                top_index = start + 1
        # Text-layer lines report an inflated bbox (~9pt above the glyphs) while
        # their span baseline sits at the true glyph bottom. OCR-only lines have no
        # baseline, so use their tight bbox top.
        if baselines[top_index]:
            y0 = max(0, baselines[top_index] - 10)
        else:
            y0 = max(0, lines[top_index][0][1] - top_pad)
        # Use the lowest text bottom in the block, not just the last line:
        # OCR noise fragments can sit at a higher y with no baseline.
        bottoms = [
            (baselines[i] + 6) if baselines[i] else lines[i][0][3]
            for i in range(start, end)
        ]
        y1 = min(height - 16, max(bottoms) + 2.5)
        if y1 <= y0:
            y0 = max(0, region[0][0][1] - 3)
            y1 = min(height - 16, max(region[-1][0][3] + 4, y0 + 20))
        # clamp to next marker boundary, but never above the last line of this question
        for i in range(end, len(lines)):
            ib, it = lines[i]
            by = y_line(i)
            if by < y1 and (NUMBER_ONLY.match(it.strip()) or NUMBER_PREFIX.match(it.strip())):
                y1 = max(y_line(end - 1) + 6, min(y1, by - 4))
                break
        for ib in images:
            if ib[1] >= y0 - 8 and ib[1] <= y1 + 12:
                x0 = min(x0, ib[0] - 3)
                x1 = max(x1, ib[2] + 3)
                y1 = max(y1, ib[3] + 3)
        if x1 <= x0 or y1 <= y0:
            return {"question_id": qid, "paper_id": pid, "ok": False, "reason": "invalid rect"}
        rect = pymupdf.Rect(x0, y0, x1, y1)
        doc = pymupdf.open(path)
        try:
            pix = doc[page - 1].get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=rect, alpha=False)
            temp = dest.with_name(dest.stem + ".fix.png")
            pix.save(temp)
            os.replace(temp, dest)
        finally:
            doc.close()
        with Image.open(dest) as im:
            new_h = im.height
        return {"question_id": qid, "paper_id": pid, "ok": True,
                "old_h": row["height"], "new_h": new_h, "url": url}
    except Exception as exc:  # noqa: BLE001
        return {"question_id": qid, "paper_id": pid, "ok": False, "reason": str(exc)[:200]}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--threshold", type=int, default=60)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--workers", type=int, default=8)
    args = parser.parse_args()
    rows = load_rows(args.threshold, args.limit)
    print(f"thin snippets (<{args.threshold}px): {len(rows)}", flush=True)
    ok = fail = still_thin = 0
    report = AUDIT / "thin-snippets-fix-report.jsonl"
    t0 = time.monotonic()
    with report.open("w") as fh, ProcessPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(render, r) for r in rows]
        for i, f in enumerate(as_completed(futs), 1):
            res = f.result()
            fh.write(json.dumps(res) + "\n")
            if res["ok"]:
                ok += 1
                if res["new_h"] < 34:
                    still_thin += 1
            else:
                fail += 1
            if i % 2000 == 0:
                fh.flush()
                print(f"progress {i}/{len(rows)} ok={ok} fail={fail} "
                      f"still_thin={still_thin} elapsed={time.monotonic()-t0:.0f}s", flush=True)
    print(f"DONE total={len(rows)} ok={ok} fail={fail} still_thin<34={still_thin} "
          f"elapsed={time.monotonic()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
