"""Extract embedded figures from question-paper PDFs.

Only images that occupy less than 70% of a page are treated as figures; a full-page
scan is the page itself, not a diagram. Figures are stored under
data/extracted-figures/ and linked to questions on the same page.
"""

import sys
from pathlib import Path

import pymupdf

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    ExaminationPaper,
    Question,
    QuestionFigure,
    SourceDocument,
    Subject,
)
from ingestion.config import EXTRACTED_FIGURES_DIR  # noqa: E402


def extract_figures_from_pdf(pdf_path: Path, out_dir: Path) -> list[dict]:
    doc = pymupdf.open(pdf_path)
    found = []
    for page_index, page in enumerate(doc, start=1):
        page_area = abs(page.rect)
        for image_index, image in enumerate(page.get_images(full=True), start=1):
            xref = image[0]
            rects = page.get_image_rects(xref)
            if not rects:
                continue
            rect = rects[0]
            if page_area and abs(rect) / page_area > 0.7:
                continue  # full-page scan background
            pix = pymupdf.Pixmap(doc, xref)
            if pix.n - pix.alpha >= 4:
                pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
            out_dir.mkdir(parents=True, exist_ok=True)
            target = out_dir / f"page-{page_index:03d}-img-{image_index}.png"
            pix.save(target)
            found.append({"page": page_index, "path": target,
                          "width": pix.width, "height": pix.height})
    return found


def run() -> dict:
    stats = {"documents": 0, "figures": 0, "linked": 0}
    with SessionLocal() as db:
        papers = db.query(ExaminationPaper).all()
        for paper in papers:
            doc = db.get(SourceDocument, paper.source_document_id)
            subject = db.get(Subject, paper.subject_id)
            if not doc or not subject or not Path(doc.file_path).exists():
                continue
            out_dir = (EXTRACTED_FIGURES_DIR / subject.code.lower()
                       / f"{paper.exam_year}-{paper.exam_month.lower()}")
            figures = extract_figures_from_pdf(Path(doc.file_path), out_dir)
            stats["documents"] += 1
            for fig in figures:
                stats["figures"] += 1
                relative = fig["path"].relative_to(EXTRACTED_FIGURES_DIR)
                questions = db.query(Question).filter(
                    Question.paper_id == paper.id,
                    Question.source_page == fig["page"],
                ).all()
                if not questions:
                    continue
                for question in questions:
                    question.has_figure = True
                    db.add(QuestionFigure(
                        question_id=question.id,
                        file_path=str(relative),
                        caption=f"Figure from page {fig['page']} of the original paper",
                        kind="image",
                        source_page=fig["page"],
                        verification_status="auto_extracted",
                    ))
                    stats["linked"] += 1
            db.commit()
    return stats


if __name__ == "__main__":
    import json

    print(json.dumps(run(), indent=2))
