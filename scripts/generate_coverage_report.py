"""Generate dataset coverage and missing-resource reports from the database.

Outputs:
  documentation/DATASET_COVERAGE.md
  documentation/MISSING_RESOURCES.md
"""

import sys
from collections import defaultdict
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    ExaminationPaper,
    PredictedPaper,
    Question,
    Scheme,
    SourceDocument,
    Subject,
    Syllabus,
)

DOCS = PROJECT_ROOT / "documentation"
DOCS.mkdir(exist_ok=True)


def main() -> None:
    with SessionLocal() as db:
        schemes = db.scalars(select(Scheme).order_by(Scheme.code)).all()
        rows = []
        for scheme in schemes:
            subjects = db.scalars(
                select(Subject).where(Subject.scheme_id == scheme.id).order_by(Subject.code)
            ).all()
            for subject in subjects:
                papers = db.scalar(
                    select(func.count(ExaminationPaper.id)).where(
                        ExaminationPaper.subject_id == subject.id)
                ) or 0
                supp = db.scalar(
                    select(func.count(ExaminationPaper.id)).where(
                        ExaminationPaper.subject_id == subject.id,
                        ExaminationPaper.exam_type == "Supplementary")
                ) or 0
                questions = db.scalar(
                    select(func.count(Question.id))
                    .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
                    .where(ExaminationPaper.subject_id == subject.id)
                ) or 0
                answers = db.scalar(
                    select(func.count(Answer.id))
                    .join(Question, Answer.question_id == Question.id)
                    .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
                    .where(ExaminationPaper.subject_id == subject.id)
                ) or 0
                reviewed = db.scalar(
                    select(func.count(Answer.id))
                    .join(Question, Answer.question_id == Question.id)
                    .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
                    .where(ExaminationPaper.subject_id == subject.id,
                           Answer.review_status == "approved")
                ) or 0
                syllabus = db.scalar(
                    select(func.count(Syllabus.id)).where(Syllabus.subject_id == subject.id)
                ) or 0
                predicted = db.scalar(
                    select(func.count(PredictedPaper.id)).where(
                        PredictedPaper.subject_id == subject.id)
                ) or 0
                rows.append({
                    "scheme": scheme.code, "code": subject.code, "name": subject.name,
                    "papers": papers, "supp": supp, "questions": questions,
                    "answers": answers, "reviewed": reviewed, "syllabus": bool(syllabus),
                    "predicted": predicted,
                })
        docs_total = db.scalar(select(func.count(SourceDocument.id))) or 0
        docs_verified = db.scalar(
            select(func.count(SourceDocument.id)).where(
                SourceDocument.verification_status.in_(
                    ["parsed", "parsed_archive", "verified", "verified_mirror"]))
        ) or 0
        storage = db.scalar(select(func.sum(SourceDocument.size_bytes))) or 0

    lines = [
        "# Dataset Coverage Report", "",
        f"Generated from the live database on {__import__('datetime').date.today().isoformat()}.",
        "",
        "## Summary", "",
        f"- Source documents stored: **{docs_total}** ({docs_verified} verified/parsed)",
        f"- Original document storage: **{storage / (1024*1024):.1f} MB**",
        f"- Schemes indexed: **{len(schemes)}**",
        "",
        "> Full academic coverage is reported separately from application readiness.",
        "> A subject with 0 papers is *not covered*, not 'complete'.",
        "",
        "## Subject coverage matrix", "",
        "| Scheme | Subject | Syllabus | Papers | Supplementary | Questions | Answers | Reviewed | Predicted |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['scheme']} | {r['code']} {r['name'][:45]} | {'yes' if r['syllabus'] else 'no'} "
            f"| {r['papers']} | {r['supp']} | {r['questions']} | {r['answers']} | {r['reviewed']} | {r['predicted']} |"
        )
    lines += ["", "## Scheme notes", "",
              "- **2016**: pre-2019 regulation set. No verified curriculum document ingested yet.",
              "- **2019**: CSE S5/S6 official curriculum ingested; supplementary papers for CSE S5 subjects.",
              "- **2024**: newer regulation set. No verified curriculum document ingested yet.",
              ""]
    (DOCS / "DATASET_COVERAGE.md").write_text("\n".join(lines))

    missing_lines = [
        "# Missing Resources Report", "",
        "Resources that are **not** available in the dataset. Nothing here is fabricated or",
        "silently substituted.", "",
        "## By scheme", "",
        "| Scheme | Missing |", "|---|---|",
    ]
    grouped = defaultdict(list)
    for r in rows:
        miss = []
        if not r["syllabus"]:
            miss.append("syllabus")
        if r["supp"] == 0:
            miss.append("supplementary papers")
        if r["questions"] and r["answers"] < r["questions"]:
            miss.append(f"answers ({r['answers']}/{r['questions']})")
        if r["answers"] and r["reviewed"] == 0:
            miss.append("human-reviewed answers")
        if r["supp"] and r["predicted"] == 0:
            miss.append("predicted papers")
        if miss:
            grouped[r["scheme"]].append(f"- `{r['code']}` {r['name']}: " + ", ".join(miss))
    for scheme, entries in grouped.items():
        missing_lines.append(f"### {scheme} Scheme")
        missing_lines.append("")
        missing_lines += entries
        missing_lines.append("")
    missing_lines += [
        "## Platform-level gaps", "",
        "- Google OAuth credentials are not configured in this environment (integration implemented).",
        "- Official KTU answer keys: none published in the collected papers.",
        "- Extracted diagrams: scanned papers have no separable embedded figures (full-page scans).",
        "- 2016 and 2024 scheme curricula: no verified public source ingested yet.",
        "- Examination date calendar: no officially verified supplementary timetable loaded.",
        "",
    ]
    (DOCS / "MISSING_RESOURCES.md").write_text("\n".join(missing_lines))
    print(f"wrote coverage for {len(rows)} subjects")


if __name__ == "__main__":
    main()
