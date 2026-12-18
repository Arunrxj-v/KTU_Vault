"""Background answer-generation worker.

Generates and caches answers for historical questions that do not yet have one.
Only the highest-importance questions are processed, in importance order, with a
hard limit so AI cost/time stays bounded. Every answer is validated; failures
become review jobs instead of invented content.

Usage:
  python workers/generate_answers.py --limit 5 [--subject CST303] [--model qwen3:4b]
"""

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "ai-engine"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select  # noqa: E402

from answer_engine import (  # noqa: E402
    ProviderUnavailable,
    generate_answer,
    provider_from_settings,
    validate_answer,
)
from app.config import get_settings  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    ContentReviewJob,
    ExaminationPaper,
    HistoricalQuestionStat,
    Module,
    Question,
    Subject,
    Syllabus,
)


def module_syllabus(db, subject_id: int, module_number: int | None) -> tuple[str | None, str | None]:
    if module_number is None:
        return None, None
    module = db.scalar(
        select(Module)
        .join(Syllabus, Syllabus.id == Module.syllabus_id)
        .where(Syllabus.subject_id == subject_id, Module.number == module_number)
    )
    if module is None:
        return None, None
    return module.title, module.content


def candidate_questions(db, subject_code: str | None, limit: int):
    stmt = (
        select(Question, ExaminationPaper, Subject)
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .join(Subject, Subject.id == ExaminationPaper.subject_id)
        .outerjoin(Answer, Answer.question_id == Question.id)
        .outerjoin(HistoricalQuestionStat,
                   HistoricalQuestionStat.semantic_cluster_id == Question.semantic_cluster_id)
        .where(Answer.id.is_(None))
        .where(func.length(Question.question_text) > 30)
        .order_by(HistoricalQuestionStat.importance_score.desc().nullslast(), Question.id)
        .limit(limit)
    )
    if subject_code:
        stmt = stmt.where(Subject.code == subject_code)
    return db.execute(stmt).all()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--subject", default=None)
    parser.add_argument("--model", default=None)
    parser.add_argument("--max-tokens", type=int, default=1800)
    args = parser.parse_args()

    settings = get_settings()
    provider = provider_from_settings(settings)
    if provider is None:
        print("No AI provider configured. Set AI_PROVIDER in .env. Nothing generated.")
        return
    model = args.model or settings.ai_model

    with SessionLocal() as db:
        rows = candidate_questions(db, args.subject, args.limit)
        print(f"{len(rows)} questions selected (provider={provider.name}, model={model})")
        generated = failed = 0
        for question, paper, subject in rows:
            module_title, syllabus_text = module_syllabus(
                db, subject.id, question.module_number
            )
            try:
                result = generate_answer(
                    provider, model=model,
                    subject_name=subject.name, subject_code=subject.code,
                    module_title=module_title, module_syllabus=syllabus_text,
                    question_text=question.question_text, marks=question.marks,
                    question_type=question.question_type,
                    max_tokens=args.max_tokens,
                )
            except ProviderUnavailable as exc:
                print(f"  provider unavailable: {exc}")
                break
            issues = validate_answer(result.text, question.marks)
            if not result.text or any(
                i.startswith(("answer_too_short", "contains_marker", "answer_too_brief"))
                for i in issues
            ):
                db.add(ContentReviewJob(
                    entity_type="question", entity_id=question.id,
                    reason=f"answer generation rejected: {', '.join(issues) or 'empty'}",
                ))
                db.commit()
                failed += 1
                print(f"  q{question.id}: rejected ({issues})")
                continue
            quality = "ai_generated"
            if issues:
                quality = "requires_review"
                db.add(ContentReviewJob(
                    entity_type="question", entity_id=question.id,
                    reason=f"answer validation warnings: {', '.join(issues)}",
                ))
            answer = Answer(
                question_id=question.id,
                content_md=result.text,
                provider=result.provider,
                model=result.model,
                prompt_version=result.prompt_version,
                quality_status=quality,
                review_status="not_reviewed",
                references=[{"kind": "syllabus", "title": f"{subject.code} Module {question.module_number}"}]
                if question.module_number else [],
                generation_ms=result.latency_ms,
            )
            db.add(answer)
            db.commit()
            generated += 1
            print(f"  q{question.id} [{subject.code}] {question.marks}m -> answer "
                  f"{len(result.text.split())} words in {result.latency_ms / 1000:.0f}s ({quality})")
        print(f"done: generated={generated} rejected={failed}")


if __name__ == "__main__":
    main()
