"""Render original-paper image snippets for every stored question.

Parallel, resumable and idempotent:
- image files under KTU-SupplyPrep/data/extracted-figures/snippets/paper-<id>/
- metadata checkpoint in this audit directory
- QuestionFigure rows with kind='snippet'
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import UTC, datetime
from pathlib import Path

import pymupdf

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

AUDIT = Path(__file__).resolve().parent
OUT_ROOT = PROJECT / "data" / "extracted-figures" / "snippets"
RECORDS = AUDIT / "question_snippets.jsonl"
LOG = AUDIT / "question_snippets.log"

_cache: dict[tuple[str, int], tuple[list[tuple[tuple[float, float, float, float], str]], list[tuple[float, float, float, float]], float]] = {}
_docs: dict[str, pymupdf.Document] = {}
_ocr_cache: dict[tuple[str, int], list[tuple[tuple[float, float, float, float], str]]] = {}
OCR_CACHE_DIR = AUDIT / "ocr-page-boxes"
QUESTION_STARTER = re.compile(
    r"^(Is|Are|What|Why|How|Explain|Define|Discuss|Describe|Draw|Show|Find|Determine|"
    r"Calculate|List|State|Write|Compare|Differentiate|Illustrate|Give|Derive|Prove|"
    r"Design|Construct|Justify|Analyse|Analyze|Consider|Examine|Apply|Establish|"
    r"Prepare|Develop|Outline|Summarize|Summarise|Sketch|Demonstrate|Evaluate|"
    r"Formulate|Solve|Compute|Elaborate|Create)\b",
    re.I,
)


def log(message: str) -> None:
    line = f"{datetime.now(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')} {message}"
    print(line, flush=True)
    with LOG.open("a") as fh:
        fh.write(line + "\n")


def words(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


def page_data(path: str, page_no: int):
    key = (path, page_no)
    if key in _cache:
        return _cache[key]
    doc = _docs.get(path)
    if doc is None:
        doc = pymupdf.open(path)
        _docs[path] = doc
    page = doc[page_no - 1]
    lines: list[tuple[tuple[float, float, float, float], str]] = []
    images: list[tuple[float, float, float, float]] = []
    for block in page.get_text("dict")["blocks"]:
        if block.get("type") == 1:
            images.append(tuple(block["bbox"]))
            continue
        if block.get("type") != 0:
            continue
        for line in block["lines"]:
            text = "".join(span["text"] for span in line["spans"]).strip()
            if text:
                lines.append((tuple(line["bbox"]), text))
    lines.sort(key=lambda item: (item[0][1], item[0][0]))
    if not lines:
        cache_key = (path, page_no)
        if cache_key not in _ocr_cache:
            cache_file = OCR_CACHE_DIR / (
                hashlib.sha256(f"{path}:{page_no}".encode()).hexdigest()[:16] + ".json"
            )
            if cache_file.exists():
                cached = json.loads(cache_file.read_text())
            else:
                from ingestion.ocr import ocr_page

                ocr_result = ocr_page(page, page_no)
                scale = 72 / 220
                cached = []
                for ocr_line in ocr_result.lines:
                    if not ocr_line.box:
                        continue
                    xs = [float(point[0]) * scale for point in ocr_line.box]
                    ys = [float(point[1]) * scale for point in ocr_line.box]
                    cached.append({
                        "bbox": [min(xs), min(ys), max(xs), max(ys)],
                        "text": ocr_line.text,
                        "confidence": ocr_line.confidence,
                    })
                OCR_CACHE_DIR.mkdir(parents=True, exist_ok=True)
                cache_file.write_text(json.dumps(cached))
            _ocr_cache[cache_key] = [
                (tuple(item["bbox"]), item["text"]) for item in cached
            ]
        lines = _ocr_cache[cache_key]
    result = (lines, images, page.rect.width, page.rect.height)
    _cache[key] = result
    return result


def _render(task: tuple[int, int, str, int, str, bool, str | None, str, int | None]) -> dict:
    question_id, paper_id, text, page_no, path, force, section, next_text, next_page = task
    destination = OUT_ROOT / f"paper-{paper_id}" / f"q{question_id}.png"
    url = f"/figures/snippets/paper-{paper_id}/q{question_id}.png"
    if destination.exists() and not force:
        return {
            "question_id": question_id, "paper_id": paper_id, "url": url,
            "path": str(destination), "page": page_no, "resumed": True,
            "fallback": False, "match_score": None,
        }

    lines, images, width, height = page_data(path, page_no)
    fallback = False
    matched = 0
    if lines:
        needle = set(words(text)[:10])
        best = max(range(len(lines)),
                   key=lambda i: len(needle & set(words(lines[i][1]))))
        matched = len(needle & set(words(lines[best][1])))
        if matched < 2:
            fallback = True
        else:
            left = min(item[0][0] for item in lines)
            sy = lines[best][0][1]
            cut = height - 24
            if section == "Part A":
                for bbox, line_text in lines[best + 1:]:
                    if bbox[1] <= sy + 6:
                        continue
                    if line_text[:1].isupper() and QUESTION_STARTER.match(line_text):
                        cut = min(cut, bbox[1] - 2)
                        break
            if next_text and next_page == page_no:
                next_needle = set(words(next_text)[:10])
                next_best = max(
                    range(len(lines)),
                    key=lambda i: len(next_needle & set(words(lines[i][1]))),
                )
                next_score = len(next_needle & set(words(lines[next_best][1])))
                if next_score >= 2 and lines[next_best][0][1] > sy + 6:
                    cut = min(cut, lines[next_best][0][1] - 3)
            for index in range(best + 1, len(lines)):
                bbox, line_text = lines[index]
                if bbox[1] <= sy + 6:
                    continue
                stripped = line_text.strip()
                marker = False
                if bbox[0] <= left + 12 and re.fullmatch(r"\d{1,2}", stripped):
                    marker = True
                elif bbox[0] <= left + 40 and re.match(r"^[a-d]\s*\)", stripped):
                    marker = True
                elif bbox[0] <= left + 12 and re.match(r"^\d{1,2}\s+[a-d]?\)", stripped):
                    marker = True
                if marker:
                    nearby = [
                        item[0][1]
                        for item in lines[index:index + 5]
                        if bbox[1] - 12 <= item[0][1] <= bbox[1] + 15
                    ]
                    cut = min(cut, bbox[1] - 2, *(value - 2 for value in nearby))
            if cut <= sy + 8:
                cut = min(height - 24, sy + 40)
            # Even when the DB row's next sibling is missing/merged, stop at an
            # internal printed question marker that is not part of this row's text.
            lowered_text = text.lower()
            normalized_text = " ".join(words(text))
            for bbox, line_text in lines:
                if bbox[1] <= sy + 6 or bbox[1] >= cut - 2:
                    continue
                stripped = line_text.strip()
                token = None
                if bbox[0] <= left + 12 and re.fullmatch(r"\d{1,2}", stripped):
                    token = stripped
                else:
                    sub = re.match(r"^([a-d])\s*\)", stripped)
                    if sub and bbox[0] <= left + 40:
                        token = sub.group(1) + ")"
                if token is None:
                    continue
                present = (
                    re.search(rf"\b{re.escape(token)}\b", lowered_text)
                    if token.isdigit()
                    else token in lowered_text
                )
                if not present:
                    cut = min(cut, bbox[1] - 2)
                    break
            for bbox, line_text in lines:
                if bbox[1] <= sy + 6 or bbox[1] >= cut - 2:
                    continue
                stripped = line_text.strip()
                if not stripped[:1].isupper() or not QUESTION_STARTER.match(stripped):
                    continue
                head = " ".join(words(stripped)[:6])
                if head and head not in normalized_text:
                    cut = min(cut, bbox[1] - 2)
                    break
            needle_all = set(words(text)[:10])
            start = end = best
            while start > 0:
                previous = lines[start - 1]
                if lines[best][0][1] - previous[0][1] > 80:
                    break
                if set(words(previous[1])) & needle_all:
                    start -= 1
                else:
                    break
            while end + 1 < len(lines):
                following = lines[end + 1]
                if following[0][1] - lines[end][0][3] > 28:
                    break
                if set(words(following[1])) & needle_all:
                    end += 1
                else:
                    break
            y0 = max(0, lines[start][0][1] - 2)
            target_bottom = lines[end][0][3] + 4
            y1 = max(target_bottom, min(cut, target_bottom + 40))
            if y1 - y0 < 20:
                y1 = min(height - 24, y0 + 40)
            region = [(b, t) for b, t in lines if b[1] >= y0 - 2 and b[1] < y1]
            x0 = max(0, left - 3)
            x1 = min(width - 18, max([b[2] for b, _ in region] + [width * 0.85]))
            if x1 - x0 < 120:
                x1 = min(width - 18, x0 + 220)
            for image_box in images:
                if image_box[1] >= y0 - 15 and image_box[1] <= y1 + 30:
                    x0 = min(x0, image_box[0] - 4)
                    x1 = max(x1, image_box[2] + 4)
                    y1 = max(y1, image_box[3] + 4)
            rect = pymupdf.Rect(x0, max(0, y0), x1, min(height, y1))
    else:
        fallback = True
    if fallback:
        rect = pymupdf.Rect(20, 20, width - 20, height - 20)

    doc = _docs[path]
    page = doc[page_no - 1]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=rect, alpha=False)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp = destination.with_name(destination.stem + ".part.png")
    pix.save(temp)
    os.replace(temp, destination)
    return {
        "question_id": question_id, "paper_id": paper_id, "url": url,
        "path": str(destination), "page": page_no, "resumed": False,
        "fallback": fallback, "match_score": matched,
        "bbox": [round(v, 2) for v in rect],
    }


def render(task: tuple[int, int, str, int, str, bool, str | None, str, int | None]) -> dict:
    """Never let a PyMuPDF exception object cross the process-pool boundary."""
    try:
        return _render(task)
    except Exception as exc:  # noqa: BLE001
        return {
            "question_id": task[0], "paper_id": task[1],
            "error": f"{type(exc).__name__}: {exc}",
            "resumed": False, "fallback": False,
        }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--start-id", type=int, default=0)
    parser.add_argument("--end-id", type=int, default=0)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--exam-type", default="")
    args = parser.parse_args()

    from sqlalchemy import select

    from app.db import SessionLocal
    from app.models import ExaminationPaper, Question, QuestionFigure, SourceDocument

    with SessionLocal() as db:
        statement = (
            select(Question.id, Question.paper_id, Question.question_text,
                   Question.source_page, SourceDocument.file_path, Question.section)
            .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
            .join(SourceDocument, SourceDocument.id == ExaminationPaper.source_document_id)
            .where(Question.source_page.is_not(None),
                   SourceDocument.file_path.is_not(None),
                   SourceDocument.file_path != "")
        )
        if args.exam_type:
            statement = statement.where(ExaminationPaper.exam_type == args.exam_type)
        rows = db.execute(
            statement.order_by(Question.paper_id, Question.source_page, Question.id)
        ).all()
        existing = set(db.scalars(
            select(QuestionFigure.question_id).where(QuestionFigure.kind == "snippet")
        ))
    tasks = [
        (qid, pid, text or "", int(page), path, args.force, section)
        for qid, pid, text, page, path, section in rows
        if (not args.start_id or qid >= args.start_id)
        and (not args.end_id or qid <= args.end_id)
    ]
    if args.limit:
        tasks = tasks[:args.limit]
    ordered = sorted(rows, key=lambda row: (row[1], row[0]))
    next_by_id = {}
    for index, row in enumerate(ordered):
        following = ordered[index + 1] if index + 1 < len(ordered) else None
        next_by_id[row[0]] = (
            (following[2] or "", int(following[3]))
            if following and following[1] == row[1] else ("", None)
        )
    tasks = [task + next_by_id.get(task[0], ("", None)) for task in tasks]
    log(f"start tasks={len(tasks)} existing_db_snippets={len(existing)} workers={args.workers}")

    started = time.monotonic()
    rendered = loaded = skipped = 0
    buffer = []
    seen = set(existing)
    with RECORDS.open("a") as records, ProcessPoolExecutor(max_workers=args.workers) as pool:
        for result in pool.map(render, tasks, chunksize=20):
            records.write(json.dumps(result, ensure_ascii=False) + "\n")
            records.flush()
            rendered += 1
            if result.get("resumed"):
                skipped += 1
            if result.get("error"):
                continue
            if result["question_id"] not in seen:
                buffer.append(result)
                seen.add(result["question_id"])
            if len(buffer) >= 200:
                with SessionLocal() as db:
                    for item in buffer:
                        db.add(QuestionFigure(
                            question_id=item["question_id"],
                            file_path=item["url"],
                            caption=f"Original question paper snippet (page {item['page']})",
                            kind="snippet",
                            source_page=item["page"],
                            verification_status="auto_cropped",
                        ))
                    db.commit()
                loaded += len(buffer)
                buffer.clear()
            if rendered % 200 == 0:
                elapsed = time.monotonic() - started
                rate = rendered / max(elapsed, 1)
                log(f"rendered={rendered}/{len(tasks)} loaded={loaded} "
                    f"resumed={skipped} rate={rate:.1f}/s")
    if buffer:
        with SessionLocal() as db:
            for item in buffer:
                db.add(QuestionFigure(
                    question_id=item["question_id"],
                    file_path=item["url"],
                    caption=f"Original question paper snippet (page {item['page']})",
                    kind="snippet",
                    source_page=item["page"],
                    verification_status="auto_cropped",
                ))
            db.commit()
        loaded += len(buffer)
    log(f"complete rendered={rendered} loaded={loaded} resumed={skipped} "
        f"elapsed={time.monotonic()-started:.0f}s")


if __name__ == "__main__":
    main()
