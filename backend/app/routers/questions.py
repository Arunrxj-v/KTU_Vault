"""Question browsing, search, answers, and per-question study actions."""

from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import Integer, cast, func, or_, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import (
    Answer,
    Bookmark,
    ExaminationPaper,
    HistoricalQuestionStat,
    Question,
    RevisionSchedule,
    User,
    UserQuestionProgress,
)
from app.security import get_current_user, get_optional_user

router = APIRouter(tags=["questions"])

VALID_STATUSES = {"not_started", "studying", "completed", "needs_revision", "confident"}


def _serialize_question(db: Session, q: Question, user: User | None,
                        include_answers: bool = True) -> dict:
    paper = q.paper
    progress = None
    bookmarked = False
    revision = None
    if user:
        row = db.scalar(
            select(UserQuestionProgress).where(
                UserQuestionProgress.user_id == user.id,
                UserQuestionProgress.question_id == q.id,
            )
        )
        progress = row.status if row else "not_started"
        bookmarked = db.scalar(
            select(func.count(Bookmark.id)).where(
                Bookmark.user_id == user.id, Bookmark.question_id == q.id
            )
        ) > 0
        rev = db.scalar(
            select(RevisionSchedule).where(
                RevisionSchedule.user_id == user.id,
                RevisionSchedule.question_id == q.id,
            )
        )
        if rev:
            revision = {"due_at": rev.due_at, "status": rev.status,
                        "repetitions": rev.repetitions}
    answer = db.scalar(
        select(Answer).where(Answer.question_id == q.id).order_by(Answer.id.desc())
    )
    stat = None
    if q.semantic_cluster_id:
        s = db.scalar(
            select(HistoricalQuestionStat).where(
                HistoricalQuestionStat.semantic_cluster_id == q.semantic_cluster_id
            )
        )
        if s:
            stat = {"appearances": s.appearances, "importance_score": s.importance_score,
                    "years": s.years, "evidence": s.evidence}
    return {
        "id": q.id,
        "paper_id": q.paper_id,
        "exam_year": paper.exam_year,
        "exam_month": paper.exam_month,
        "exam_type": paper.exam_type,
        "section": q.section,
        "question_number": q.question_number,
        "subquestion": q.subquestion,
        "choice_group": q.choice_group,
        "question_text": q.question_text,
        "marks": q.marks,
        "module": q.module_number,
        "topic": q.topic,
        "question_type": q.question_type,
        "has_figure": q.has_figure,
        "figures": [{"id": f.id, "file_path": f.file_path, "caption": f.caption,
                     "kind": f.kind} for f in q.figures],
        "verification_status": q.verification_status,
        "review_flags": q.review_flags or [],
        "answer_available": answer is not None,
        "answer_quality": answer.quality_status if answer else None,
        "answer": {
            "id": answer.id,
            "content_md": answer.content_md,
            "provider": answer.provider,
            "model": answer.model,
            "quality_status": answer.quality_status,
            "review_status": answer.review_status,
            "verification_status": answer.verification_status,
            "verified_at": answer.verified_at,
            "references": answer.references or [],
            "generated_at": answer.generated_at,
            "is_official": False,
            "notice": "AI-assisted model answer for study support. Not an official KTU answer key.",
        } if (answer is not None and include_answers) else None,
        "user_progress": progress,
        "bookmarked": bookmarked,
        "revision": revision,
        "history": stat,
    }


@router.get("/subjects/{subject_id}/questions")
def list_questions(
    subject_id: int,
    paper_id: int | None = None,
    year: int | None = None,
    session: str | None = None,
    module: int | None = None,
    topic: str | None = None,
    marks: int | None = None,
    question_type: str | None = None,
    min_repetitions: int | None = None,
    status: str | None = None,
    bookmarked: bool | None = None,
    revision: bool | None = None,
    search: str | None = None,
    include_answers: bool = True,
    limit: int = Query(25, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    user: User | None = Depends(get_optional_user),
):
    stmt = (
        select(Question)
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
    )
    if paper_id:
        stmt = stmt.where(Question.paper_id == paper_id)
    if year:
        stmt = stmt.where(ExaminationPaper.exam_year == year)
    if session:
        stmt = stmt.where(ExaminationPaper.exam_month == session)
    if module:
        stmt = stmt.where(Question.module_number == module)
    if topic:
        stmt = stmt.where(Question.topic.ilike(f"%{topic}%"))
    if marks:
        stmt = stmt.where(Question.marks == marks)
    if question_type:
        stmt = stmt.where(Question.question_type == question_type)
    if search:
        term = f"%{search.strip()}%"
        stmt = stmt.where(
            or_(Question.question_text.ilike(term), Question.topic.ilike(term))
        )
    if min_repetitions:
        stmt = stmt.join(
            HistoricalQuestionStat,
            HistoricalQuestionStat.semantic_cluster_id == Question.semantic_cluster_id,
        ).where(HistoricalQuestionStat.appearances >= min_repetitions)
    if user:
        if status:
            if status == "not_started":
                stmt = stmt.outerjoin(
                    UserQuestionProgress,
                    (UserQuestionProgress.question_id == Question.id)
                    & (UserQuestionProgress.user_id == user.id),
                ).where(UserQuestionProgress.id.is_(None))
            else:
                stmt = stmt.join(
                    UserQuestionProgress,
                    (UserQuestionProgress.question_id == Question.id)
                    & (UserQuestionProgress.user_id == user.id),
                ).where(UserQuestionProgress.status == status)
        if bookmarked is not None:
            bk = select(Bookmark.question_id).where(Bookmark.user_id == user.id)
            stmt = stmt.where(Question.id.in_(bk) if bookmarked else Question.id.not_in(bk))
        if revision is not None:
            rv = select(RevisionSchedule.question_id).where(
                RevisionSchedule.user_id == user.id,
                RevisionSchedule.status == "active",
            )
            stmt = stmt.where(Question.id.in_(rv) if revision else Question.id.not_in(rv))

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    question_number_int = cast(
        func.nullif(func.regexp_replace(Question.question_number, r"[^0-9]", "", "g"), ""),
        Integer,
    )
    questions = db.scalars(
        stmt.order_by(
            ExaminationPaper.exam_year.desc(),
            Question.paper_id,
            question_number_int.asc().nulls_last(),
            Question.subquestion.asc().nulls_last(),
            Question.id,
        ).limit(limit).offset(offset)
    ).all()
    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "items": [_serialize_question(db, q, user, include_answers)
                  for q in questions],
    }


@router.get("/questions/{question_id}")
def question_detail(
    question_id: int,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_optional_user),
):
    q = db.get(Question, question_id)
    if q is None:
        raise HTTPException(404, "Question not found")
    return _serialize_question(db, q, user)


@router.get("/questions/{question_id}/answer")
def question_answer(
    question_id: int,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_optional_user),
):
    q = db.get(Question, question_id)
    if q is None:
        raise HTTPException(404, "Question not found")
    answer = db.scalar(
        select(Answer).where(Answer.question_id == question_id).order_by(Answer.id.desc())
    )
    if answer is None:
        raise HTTPException(404, "No answer available for this question")
    return {
        "id": answer.id,
        "content_md": answer.content_md,
        "provider": answer.provider,
        "model": answer.model,
        "quality_status": answer.quality_status,
        "review_status": answer.review_status,
        "verification_status": answer.verification_status,
        "verified_at": answer.verified_at,
        "is_official": False,
        "references": answer.references or [],
        "generated_at": answer.generated_at,
        "notice": "AI-assisted answer for study support. Not an official KTU answer key.",
    }


class ProgressUpdate(BaseModel):
    status: str


@router.put("/questions/{question_id}/progress")
def set_progress(
    question_id: int,
    payload: ProgressUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if payload.status not in VALID_STATUSES:
        raise HTTPException(422, f"status must be one of {sorted(VALID_STATUSES)}")
    if db.get(Question, question_id) is None:
        raise HTTPException(404, "Question not found")
    row = db.scalar(
        select(UserQuestionProgress).where(
            UserQuestionProgress.user_id == user.id,
            UserQuestionProgress.question_id == question_id,
        )
    )
    if row is None:
        row = UserQuestionProgress(user_id=user.id, question_id=question_id)
        db.add(row)
    row.status = payload.status
    row.completed_at = (
        datetime.now(UTC) if payload.status in ("completed", "confident") else None
    )
    db.commit()
    return {"question_id": question_id, "status": row.status}


@router.put("/questions/{question_id}/bookmark")
def add_bookmark(
    question_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    exists = db.scalar(
        select(Bookmark).where(
            Bookmark.user_id == user.id, Bookmark.question_id == question_id
        )
    )
    if exists is None:
        db.add(Bookmark(user_id=user.id, question_id=question_id))
        db.commit()
    return {"question_id": question_id, "bookmarked": True}


@router.delete("/questions/{question_id}/bookmark")
def remove_bookmark(
    question_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    row = db.scalar(
        select(Bookmark).where(
            Bookmark.user_id == user.id, Bookmark.question_id == question_id
        )
    )
    if row:
        db.delete(row)
        db.commit()
    return {"question_id": question_id, "bookmarked": False}


class RevisionAction(BaseModel):
    quality: int | None = Field(default=None, ge=0, le=5)


@router.post("/questions/{question_id}/revision")
def add_to_revision(
    question_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    row = db.scalar(
        select(RevisionSchedule).where(
            RevisionSchedule.user_id == user.id,
            RevisionSchedule.question_id == question_id,
        )
    )
    if row is None:
        row = RevisionSchedule(user_id=user.id, question_id=question_id,
                               due_at=datetime.now(UTC))
        db.add(row)
        db.commit()
    return {"question_id": question_id, "revision": True, "due_at": row.due_at}


@router.post("/revision/{revision_id}/review")
def review_revision(
    revision_id: int,
    payload: RevisionAction,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    row = db.get(RevisionSchedule, revision_id)
    if row is None or row.user_id != user.id:
        raise HTTPException(404, "Revision item not found")
    quality = payload.quality if payload.quality is not None else 3
    # SM-2 inspired interval update
    ease = row.ease
    if quality < 3:
        row.repetitions = 0
        row.interval_days = 1
    else:
        if row.repetitions == 0:
            row.interval_days = 1
        elif row.repetitions == 1:
            row.interval_days = 6
        else:
            row.interval_days = max(1, round(row.interval_days * ease))
        row.repetitions += 1
        ease = max(1.3, ease + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02)))
    row.ease = ease
    row.last_reviewed_at = datetime.now(UTC)
    row.due_at = datetime.now(UTC) + timedelta(days=row.interval_days)
    db.commit()
    return {"id": row.id, "interval_days": row.interval_days, "due_at": row.due_at}
