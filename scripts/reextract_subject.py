"""Re-extract a subject's papers and repair the stored question records.

For each paper of the subject:
1. Re-parse the original source PDF with the improved parser.
2. Snapshot answers, progress, bookmarks and revision schedules.
3. Replace the questions.
4. Re-attach preserved data to the best-matching new question (exact normalized text,
   else difflib similarity >= threshold).
5. Update the paper verification status.

Usage: python scripts/reextract_subject.py CST307 [--dry-run] [--min-similarity 0.85]
"""

import argparse
import json
import sys
from difflib import SequenceMatcher
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    Bookmark,
    ExaminationPaper,
    Question,
    RevisionSchedule,
    SourceDocument,
    Subject,
    UserQuestionProgress,
)
from ingestion.paper_loader import question_hash  # noqa: E402
from ingestion.question_parser import parse_paper_pdf  # noqa: E402


def norm(text: str) -> str:
    import re

    return re.sub(r"\s+", " ", (text or "").lower()).strip()


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, norm(a), norm(b)).ratio()


def best_match(text: str, candidates: list[Question], used: set[int]) -> tuple[Question | None, float]:
    best, score = None, 0.0
    for candidate in candidates:
        if candidate.id in used:
            continue
        s = 1.0 if norm(candidate.question_text) == norm(text) else similarity(
            text, candidate.question_text)
        if s > score:
            best, score = candidate, s
    return best, score


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("subject_code")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--min-similarity", type=float, default=0.85)
    args = parser.parse_args()

    report = {"subject": args.subject_code, "papers": [], "totals": {
        "old_questions": 0, "new_questions": 0, "answers_migrated": 0,
        "answers_dropped": 0, "progress_migrated": 0, "bookmarks_migrated": 0,
        "revision_migrated": 0,
    }}
    with SessionLocal() as db:
        subject = db.scalar(select(Subject).where(Subject.code == args.subject_code))
        if subject is None:
            raise SystemExit(f"unknown subject {args.subject_code}")
        papers = db.scalars(
            select(ExaminationPaper).where(ExaminationPaper.subject_id == subject.id)
        ).all()
        for paper in papers:
            doc = db.get(SourceDocument, paper.source_document_id)
            pdf_path = Path(doc.file_path) if doc and doc.file_path else None
            if not pdf_path or not pdf_path.exists():
                continue
            parsed = parse_paper_pdf(pdf_path)
            if not parsed.questions:
                continue
            old_questions = db.scalars(
                select(Question).where(Question.paper_id == paper.id)
            ).all()
            old_ids = [q.id for q in old_questions]
            answers = db.scalars(
                select(Answer).where(Answer.question_id.in_(old_ids))
            ).all() if old_ids else []
            progress = db.scalars(
                select(UserQuestionProgress).where(UserQuestionProgress.question_id.in_(old_ids))
            ).all() if old_ids else []
            bookmarks = db.scalars(
                select(Bookmark).where(Bookmark.question_id.in_(old_ids))
            ).all() if old_ids else []
            revisions = db.scalars(
                select(RevisionSchedule).where(RevisionSchedule.question_id.in_(old_ids))
            ).all() if old_ids else []
            snapshot = {
                "answers": [(a.question_id, a.content_md, a.provider, a.model,
                             a.prompt_version, a.quality_status, a.review_status,
                             a.references, a.generation_ms) for a in answers],
                "progress": [(p.user_id, p.question_id, p.status, p.completed_at)
                             for p in progress],
                "bookmarks": [(b.user_id, b.question_id) for b in bookmarks],
                "revisions": [(r.user_id, r.question_id, r.due_at, r.interval_days,
                               r.ease, r.repetitions, r.last_reviewed_at, r.status)
                              for r in revisions],
                "texts": {q.id: q.question_text for q in old_questions},
            }
            if args.dry_run:
                report["papers"].append({
                    "paper": f"{paper.exam_month} {paper.exam_year}",
                    "old": len(old_questions), "would_be_new": len(parsed.questions),
                })
                continue

            for q in old_questions:
                db.delete(q)
            db.flush()

            new_questions = []
            for item in parsed.questions:
                q = Question(
                    paper_id=paper.id, section=item.section,
                    question_number=str(item.question_number),
                    subquestion=item.subquestion, choice_group=item.choice_group,
                    question_text=item.text, marks=item.marks,
                    module_number=item.module_number, question_type=item.question_type,
                    source_page=item.source_page,
                    verification_status=("needs_review" if item.review_flags else "auto_extracted"),
                    review_flags=item.review_flags or None,
                    question_hash=question_hash(item.text),
                )
                db.add(q)
                new_questions.append(q)
            db.flush()

            used: set[int] = set()
            for old_id, content, provider, model, prompt_version, quality, review, refs, gen_ms in snapshot["answers"]:
                text = snapshot["texts"][old_id]
                match, score = best_match(text, new_questions, used)
                if match and score >= args.min_similarity:
                    used.add(match.id)
                    db.add(Answer(
                        question_id=match.id, content_md=content, provider=provider,
                        model=model, prompt_version=prompt_version,
                        quality_status=quality, review_status=review,
                        references=refs, generation_ms=gen_ms,
                    ))
                    report["totals"]["answers_migrated"] += 1
                else:
                    report["totals"]["answers_dropped"] += 1

            used.clear()
            for user_id, old_id, status, completed_at in snapshot["progress"]:
                match, score = best_match(snapshot["texts"][old_id], new_questions, used)
                if match and score >= args.min_similarity:
                    used.add(match.id)
                    db.add(UserQuestionProgress(
                        user_id=user_id, question_id=match.id, status=status,
                        completed_at=completed_at,
                    ))
                    report["totals"]["progress_migrated"] += 1

            used.clear()
            for user_id, old_id in snapshot["bookmarks"]:
                match, score = best_match(snapshot["texts"][old_id], new_questions, used)
                if match and score >= args.min_similarity:
                    used.add(match.id)
                    db.add(Bookmark(user_id=user_id, question_id=match.id))
                    report["totals"]["bookmarks_migrated"] += 1

            used.clear()
            for (user_id, old_id, due_at, interval_days, ease, repetitions,
                 last_reviewed_at, status) in snapshot["revisions"]:
                match, score = best_match(snapshot["texts"][old_id], new_questions, used)
                if match and score >= args.min_similarity:
                    used.add(match.id)
                    db.add(RevisionSchedule(
                        user_id=user_id, question_id=match.id, due_at=due_at,
                        interval_days=interval_days, ease=ease,
                        repetitions=repetitions, last_reviewed_at=last_reviewed_at,
                        status=status,
                    ))
                    report["totals"]["revision_migrated"] += 1

            paper.duration_minutes = parsed.duration_minutes or paper.duration_minutes
            paper.max_marks = parsed.max_marks or paper.max_marks
            paper.structure = {
                **(paper.structure or {}),
                "reparsed_at": __import__("datetime").datetime.now().isoformat(),
                "parser_flags": parsed.review_flags,
                "part_a": sum(1 for q in parsed.questions if q.section == "Part A"),
                "part_b": sum(1 for q in parsed.questions if q.section == "Part B"),
            }
            complete = (
                sum(1 for q in parsed.questions if q.section == "Part A") >= 8
                and sum(1 for q in parsed.questions if q.section == "Part B") >= 10
                and not parsed.review_flags
            )
            paper.verification_status = "verified" if complete else "needs_review"
            report["totals"]["old_questions"] += len(old_questions)
            report["totals"]["new_questions"] += len(new_questions)
            report["papers"].append({
                "paper": f"{paper.exam_month} {paper.exam_year}",
                "old": len(old_questions), "new": len(new_questions),
                "status": paper.verification_status,
                "flags": parsed.review_flags[:6],
            })
            db.commit()

    out = PROJECT_ROOT / "logs" / f"reextract-{args.subject_code}.json"
    out.write_text(json.dumps(report, indent=2, default=str))
    print(json.dumps(report["totals"], indent=1))
    for p in report["papers"]:
        print(p)


if __name__ == "__main__":
    main()
