"""Student account APIs: onboarding, backlog subjects, dashboard, revision."""

import json
from datetime import UTC, datetime
from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import (
    Answer,
    Bookmark,
    CurriculumMapping,
    ExaminationPaper,
    PredictedPaper,
    Question,
    RevisionSchedule,
    Scheme,
    Semester,
    SourceDocument,
    Subject,
    User,
    UserProfile,
    UserQuestionProgress,
    UserSubject,
)
from app.security import get_current_user

router = APIRouter(tags=["me"])


def subject_progress(db: Session, user_id: int, subject_id: int) -> dict:
    """Unique-cluster based progress. Repeats of the same cluster count once."""
    total = db.scalar(
        select(func.count(func.distinct(func.coalesce(Question.semantic_cluster_id, -Question.id))))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
    ) or 0
    completed = db.scalar(
        select(func.count(func.distinct(func.coalesce(Question.semantic_cluster_id, -Question.id))))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .join(UserQuestionProgress, UserQuestionProgress.question_id == Question.id)
        .where(
            ExaminationPaper.subject_id == subject_id,
            UserQuestionProgress.user_id == user_id,
            UserQuestionProgress.status.in_(["completed", "confident"]),
        )
    ) or 0
    return {
        "completed_unique": completed,
        "total_unique": total,
        "percentage": min(100.0, round(completed / total * 100, 1)) if total else 0.0,
    }


@router.put("/me/onboarding")
def complete_onboarding(
    scheme_id: int,
    branch_id: int,
    semester: int | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if db.get(Scheme, scheme_id) is None:
        raise HTTPException(404, "Scheme not found")
    mapping_exists = db.scalar(
        select(func.count(CurriculumMapping.id))
        .join(Subject, Subject.id == CurriculumMapping.subject_id)
        .where(Subject.scheme_id == scheme_id, CurriculumMapping.branch_id == branch_id)
    )
    if not mapping_exists:
        raise HTTPException(422, "That branch has no verified curriculum under this scheme yet")
    profile = user.profile or UserProfile(user_id=user.id)
    profile.scheme_id = scheme_id
    profile.branch_id = branch_id
    profile.semester_number = semester
    profile.onboarding_completed = True
    db.add(profile)
    db.commit()
    return {"ok": True, "scheme_id": scheme_id, "branch_id": branch_id,
            "semester": semester}


class SubjectSelection(BaseModel):
    subject_ids: list[int]


class ProfileUpdate(BaseModel):
    name: str


@router.patch("/me/profile")
def update_profile(
    payload: ProfileUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    name = payload.name.strip()
    if not name:
        raise HTTPException(422, "Name cannot be empty")
    if len(name) > 120:
        raise HTTPException(422, "Name is too long")
    user.name = name
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"id": user.id, "name": user.name, "email": user.email}


@router.get("/me/subjects")
def my_subjects(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = db.scalars(
        select(UserSubject).where(UserSubject.user_id == user.id).order_by(UserSubject.id)
    ).all()
    out = []
    for row in rows:
        subj = db.get(Subject, row.subject_id)
        if not subj:
            continue
        out.append({
            "id": subj.id, "code": subj.code, "name": subj.name,
            "scheme": subj.scheme.code,
            "added_at": row.added_at,
            "progress": subject_progress(db, user.id, subj.id),
        })
    return out


@router.put("/me/subjects")
def set_my_subjects(
    payload: SubjectSelection,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    valid = db.scalars(
        select(Subject.id).where(Subject.id.in_(payload.subject_ids))
    ).all()
    invalid = set(payload.subject_ids) - set(valid)
    if invalid:
        raise HTTPException(422, f"Unknown subject ids: {sorted(invalid)}")
    existing = db.scalars(select(UserSubject).where(UserSubject.user_id == user.id)).all()
    existing_ids = {e.subject_id for e in existing}
    for e in existing:
        if e.subject_id not in payload.subject_ids:
            db.delete(e)
    for sid in payload.subject_ids:
        if sid not in existing_ids:
            db.add(UserSubject(user_id=user.id, subject_id=sid))
    db.commit()
    return {"ok": True, "subject_ids": payload.subject_ids}


@router.get("/me/dashboard")
def dashboard(
    scope: str = Query("backlog", pattern="^(backlog|regular)$"),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    profile = user.profile
    scheme = db.get(Scheme, profile.scheme_id) if profile and profile.scheme_id else None
    backlog_ids = set(db.scalars(
        select(UserSubject.subject_id).where(UserSubject.user_id == user.id)
    ).all())
    if scope == "regular":
        subject_rows = []
        if profile and profile.scheme_id and profile.branch_id:
            stmt = (
                select(Subject, Semester.number)
                .join(CurriculumMapping, CurriculumMapping.subject_id == Subject.id)
                .join(Semester, Semester.id == CurriculumMapping.semester_id)
                .where(
                    Subject.scheme_id == profile.scheme_id,
                    CurriculumMapping.branch_id == profile.branch_id,
                )
            )
            if profile.semester_number:
                stmt = stmt.where(Semester.number == profile.semester_number)
            subject_rows = db.execute(
                stmt.distinct().order_by(Semester.number, Subject.code)
            ).all()
    else:
        subject_ids = sorted(backlog_ids)
        semester_map = {}
        if subject_ids:
            semester_stmt = (
                select(CurriculumMapping.subject_id, Semester.number)
                .join(Semester, Semester.id == CurriculumMapping.semester_id)
                .where(CurriculumMapping.subject_id.in_(subject_ids))
            )
            if profile and profile.branch_id:
                semester_stmt = semester_stmt.where(
                    CurriculumMapping.branch_id == profile.branch_id
                )
            semester_map = dict(db.execute(semester_stmt).all())
        subject_rows = [
            (subject, semester_map.get(subject_id))
            for subject_id in subject_ids
            if (subject := db.get(Subject, subject_id)) is not None
        ]
    subjects = []
    class_store = {}
    classes_path = Path(__file__).resolve().parents[3] / "data" / "youtube-classes.json"
    if classes_path.exists():
        try:
            class_store = json.loads(classes_path.read_text())
        except Exception:  # noqa: BLE001
            class_store = {}
    totals = {"completed_unique": 0, "total_unique": 0}
    for subj, subject_semester in subject_rows:
        prog = subject_progress(db, user.id, subj.id)
        totals["completed_unique"] += prog["completed_unique"]
        totals["total_unique"] += prog["total_unique"]
        next_q = db.scalar(
            select(Question)
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .outerjoin(
                UserQuestionProgress,
                (UserQuestionProgress.question_id == Question.id)
                & (UserQuestionProgress.user_id == user.id),
            )
            .where(
                ExaminationPaper.subject_id == subj.id,
                (UserQuestionProgress.id.is_(None))
                | (UserQuestionProgress.status.in_(["not_started", "studying"])),
            )
            .order_by(ExaminationPaper.exam_year.desc(), Question.id)
        )
        note_count = db.scalar(
            select(func.count(SourceDocument.id)).where(
                SourceDocument.subject_id == subj.id,
                SourceDocument.document_type == "module_notes",
            )
        ) or 0
        class_count = sum(
            len(videos) for videos in
            ((class_store.get(subj.code) or {}).get("modules") or {}).values()
        )
        subjects.append({
            "id": subj.id, "code": subj.code, "name": subj.name,
            "semester": subject_semester,
            "in_backlog": subj.id in backlog_ids,
            "progress": prog,
            "note_count": note_count,
            "class_count": class_count,
            "has_predicted": db.scalar(
                select(func.count(PredictedPaper.id)).where(PredictedPaper.subject_id == subj.id)
            ) > 0,
            "continue_question_id": next_q.id if next_q else None,
        })
    overall = (
        min(100.0, round(totals["completed_unique"] / totals["total_unique"] * 100, 1))
        if totals["total_unique"] else 0.0
    )
    recent = db.execute(
        select(UserQuestionProgress, Question.question_text)
        .join(Question, Question.id == UserQuestionProgress.question_id)
        .where(UserQuestionProgress.user_id == user.id)
        .order_by(UserQuestionProgress.updated_at.desc())
        .limit(5)
    ).all()
    bookmark_count = db.scalar(
        select(func.count(Bookmark.id)).where(Bookmark.user_id == user.id)
    ) or 0
    revision_count = db.scalar(
        select(func.count(RevisionSchedule.id)).where(
            RevisionSchedule.user_id == user.id, RevisionSchedule.status == "active"
        )
    ) or 0
    return {
        "user": {"id": user.id, "name": user.name, "email": user.email,
                 "avatar_url": user.avatar_url},
        "scheme": {"id": scheme.id, "code": scheme.code, "name": scheme.name} if scheme else None,
        "branch_id": profile.branch_id if profile else None,
        "semester": profile.semester_number if profile else None,
        "scope": scope,
        "overall": {**totals, "percentage": overall},
        "subjects": subjects,
        "recently_studied": [
            {"question_id": p.question_id, "status": p.status,
             "updated_at": p.updated_at, "question_text": text[:160]}
            for p, text in recent
        ],
        "bookmark_count": bookmark_count,
        "revision_count": revision_count,
        "upcoming_exams": [],  # only populated from officially verified exam calendars
        "upcoming_exams_note": "No officially verified supplementary exam dates loaded yet.",
    }


@router.get("/me/revision")
def revision_workspace(
    db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    now = datetime.now(UTC)
    due = db.execute(
        select(RevisionSchedule, Question)
        .join(Question, Question.id == RevisionSchedule.question_id)
        .where(RevisionSchedule.user_id == user.id, RevisionSchedule.status == "active")
        .order_by(RevisionSchedule.due_at)
        .limit(100)
    ).all()
    items = []
    for rev, q in due:
        answer = db.scalar(
            select(Answer).where(Answer.question_id == q.id).order_by(Answer.id.desc())
        )
        items.append({
            "revision_id": rev.id,
            "question_id": q.id,
            "question_text": q.question_text,
            "marks": q.marks,
            "module": q.module_number,
            "due_at": rev.due_at,
            "is_due": rev.due_at <= now,
            "interval_days": rev.interval_days,
            "repetitions": rev.repetitions,
            "answer_available": answer is not None,
        })
    bookmarked = db.execute(
        select(Question)
        .join(Bookmark, Bookmark.question_id == Question.id)
        .where(Bookmark.user_id == user.id)
        .order_by(Bookmark.created_at.desc())
        .limit(100)
    ).scalars().all()
    return {
        "due_items": items,
        "bookmarked": [
            {"id": q.id, "question_text": q.question_text, "marks": q.marks,
             "module": q.module_number}
            for q in bookmarked
        ],
        "spaced_repetition_note":
            "Intervals follow an SM-2 inspired schedule and are not a guarantee of retention.",
    }


@router.get("/me/bookmarks")
def my_bookmarks(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = db.execute(
        select(Bookmark, Question, ExaminationPaper, Subject)
        .join(Question, Question.id == Bookmark.question_id)
        .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
        .join(Subject, Subject.id == ExaminationPaper.subject_id)
        .where(Bookmark.user_id == user.id)
        .order_by(Bookmark.created_at.desc())
    ).all()
    return [
        {"question_id": q.id, "question_text": q.question_text, "marks": q.marks,
         "module": q.module_number, "bookmarked_at": b.created_at,
         "subject_id": paper.subject_id, "subject_code": subject.code,
         "subject_name": subject.name, "paper_id": paper.id,
         "exam_year": paper.exam_year, "exam_month": paper.exam_month,
         "exam_type": paper.exam_type, "section": q.section,
         "question_number": q.question_number, "subquestion": q.subquestion}
        for b, q, paper, subject in rows
    ]
