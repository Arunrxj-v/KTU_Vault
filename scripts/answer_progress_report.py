"""Generate ANSWER_GENERATION_PROGRESS.md from the database.

Coverage = questions with a valid stored answer / total eligible questions
(questions with usable text). Predicted papers are reported separately.
"""

import json
import sys
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    Branch,
    ContentReviewJob,
    CurriculumMapping,
    ExaminationPaper,
    PredictedPaper,
    PredictedQuestion,
    Question,
    Scheme,
    Semester,
    Subject,
)

OUT = PROJECT_ROOT / "ANSWER_GENERATION_PROGRESS.md"
CHECKPOINT = PROJECT_ROOT / "data" / "generated-answers" / "checkpoint.json"


def pct(part: int, total: int) -> str:
    return f"{(part / total * 100):.1f}%" if total else "n/a"


def main() -> None:
    with SessionLocal() as db:
        eligible = db.scalar(
            select(func.count(Question.id)).where(func.length(Question.question_text) > 30)
        ) or 0
        answered = db.scalar(
            select(func.count(func.distinct(Answer.question_id)))
            .join(Question, Question.id == Answer.question_id)
            .where(func.length(Question.question_text) > 30)
        ) or 0
        requires_review = db.scalar(
            select(func.count(func.distinct(Answer.question_id)))
            .where(Answer.quality_status == "requires_review")
        ) or 0
        human_reviewed = db.scalar(
            select(func.count(func.distinct(Answer.question_id)))
            .where(Answer.quality_status == "human_reviewed")
        ) or 0
        predicted_total = db.scalar(select(func.count(PredictedQuestion.id))) or 0
        predicted_answered = db.scalar(
            select(func.count(PredictedQuestion.id))
            .where(PredictedQuestion.answer_id.is_not(None))
        ) or 0

        # per scheme / branch / subject / paper
        rows = db.execute(
            select(Scheme.code, Branch.name, Subject.id, Subject.code, Subject.name,
                   ExaminationPaper.id, ExaminationPaper.exam_year,
                   ExaminationPaper.exam_month, ExaminationPaper.exam_type)
            .join(Subject, Subject.scheme_id == Scheme.id)
            .join(CurriculumMapping, CurriculumMapping.subject_id == Subject.id)
            .join(Branch, Branch.id == CurriculumMapping.branch_id)
            .join(ExaminationPaper, ExaminationPaper.subject_id == Subject.id)
            .distinct()
        ).all()

        by_scheme: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        by_branch: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        by_subject: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        by_paper: dict[str, list[int]] = defaultdict(lambda: [0, 0])
        for scheme, branch, subject_id, code, name, paper_id, year, month, etype in rows:
            total = db.scalar(select(func.count(Question.id)).where(
                Question.paper_id == paper_id,
                func.length(Question.question_text) > 30)) or 0
            done = db.scalar(
                select(func.count(func.distinct(Answer.question_id)))
                .join(Question, Question.id == Answer.question_id)
                .where(Question.paper_id == paper_id)) or 0
            label = f"{code} {name}"
            paper_label = f"{code} · {month} {year} ({etype})"
            for bucket, key in ((by_scheme, scheme), (by_branch, branch),
                                (by_subject, label), (by_paper, paper_label)):
                bucket[key][0] += done
                bucket[key][1] += total

        open_jobs = db.scalar(
            select(func.count(ContentReviewJob.id)).where(ContentReviewJob.status == "open")
        ) or 0
        checkpoint = json.loads(CHECKPOINT.read_text()) if CHECKPOINT.exists() else {}

    lines = [
        "# Answer Generation Progress",
        "",
        f"Updated: {datetime.now(UTC).strftime('%Y-%m-%d %H:%M UTC')}",
        "",
        "Answers are authored during content preparation and stored permanently in",
        "PostgreSQL. The running application never calls an AI model: \"See Answer\"",
        "only reveals stored content.",
        "",
        "## Overall",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Total eligible questions | {eligible} |",
        f"| Questions with stored answers | {answered} |",
        f"| Answer coverage | **{pct(answered, eligible)}** |",
        f"| Answers requiring review | {requires_review} |",
        f"| Human-reviewed answers | {human_reviewed} |",
        f"| Remaining unanswered | {eligible - answered} |",
        f"| Predicted questions answered | {predicted_answered} / {predicted_total} ({pct(predicted_answered, predicted_total)}) |",
        f"| Open review jobs | {open_jobs} |",
        "",
        "## Scheme coverage",
        "",
        "| Scheme | Answered | Eligible | Coverage |",
        "|---|---|---|---|",
    ]
    for key in sorted(by_scheme):
        done, total = by_scheme[key]
        lines.append(f"| {key} | {done} | {total} | {pct(done, total)} |")
    lines += ["", "## Branch coverage", "", "| Branch | Answered | Eligible | Coverage |", "|---|---|---|---|"]
    for key in sorted(by_branch):
        done, total = by_branch[key]
        lines.append(f"| {key} | {done} | {total} | {pct(done, total)} |")
    lines += ["", "## Subject coverage", "", "| Subject | Answered | Eligible | Coverage |", "|---|---|---|---|"]
    for key in sorted(by_subject):
        done, total = by_subject[key]
        lines.append(f"| {key} | {done} | {total} | {pct(done, total)} |")
    lines += ["", "## Paper coverage", "", "| Paper | Answered | Eligible | Coverage |", "|---|---|---|---|"]
    for key in sorted(by_paper):
        done, total = by_paper[key]
        lines.append(f"| {key} | {done} | {total} | {pct(done, total)} |")
    lines += [
        "",
        "## Checkpoint",
        "",
        f"- Last processed batch: {checkpoint.get('last_batch', 'none')}",
        f"- Last batch file: {checkpoint.get('last_batch_file', 'none')}",
        f"- Updated at: {checkpoint.get('updated_at', 'none')}",
        f"- Generator: {checkpoint.get('generated_by', 'none')}",
        "",
        "## Notes",
        "",
        "- Only schemes/branches with verified curriculum and papers can be answered;",
        "  2016 and 2024 scheme papers are not yet in the dataset.",
        "- Answers are AI-assisted model answers, not official KTU answer keys.",
        "- Coverage is never rounded up: unanswered questions keep the percentage below 100.",
        "",
    ]
    OUT.write_text("\n".join(lines))
    print(f"wrote {OUT} (coverage {pct(answered, eligible)})")


if __name__ == "__main__":
    main()
