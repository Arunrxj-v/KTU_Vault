"""Administration APIs (role-protected) and user error reporting."""

from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import (
    AdminAuditLog,
    Answer,
    AnswerVersion,
    Branch,
    ContentReviewJob,
    CurriculumMapping,
    ErrorReport,
    ExaminationPaper,
    IngestionJob,
    PredictedPaper,
    Question,
    Scheme,
    Semester,
    SourceDocument,
    Subject,
    Syllabus,
    User,
)
from app.security import get_current_user, require_admin

router = APIRouter(tags=["admin"])

ANSWER_VERIFICATION_STATUSES = frozenset({
    "ai_generated_unverified", "auto_checked", "needs_review", "human_verified",
})
ERROR_REPORT_CATEGORIES = frozenset({
    "incorrect_answer",
    "incorrect_question_number",
    "wrong_marks",
    "wrong_syllabus_module",
    "incomplete_answer",
    "incorrect_diagram",
    "other",
    "video_poor_audio",
    "video_unclear_explanation",
    "video_unreadable_writing",
    "video_wrong_topic",
    "video_incorrect_teaching",
    "video_broken_link",
})


def _audit(db: Session, admin: User, action: str, entity_type: str | None = None,
           entity_id: int | None = None, details: dict | None = None) -> None:
    db.add(AdminAuditLog(admin_user_id=admin.id, action=action,
                         entity_type=entity_type, entity_id=entity_id, details=details))


@router.get("/admin/coverage")
def coverage_matrix(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    rows = db.execute(
        select(Subject, CurriculumMapping, Branch, Semester, Scheme)
        .join(Scheme, Scheme.id == Subject.scheme_id)
        .outerjoin(CurriculumMapping, CurriculumMapping.subject_id == Subject.id)
        .outerjoin(Branch, Branch.id == CurriculumMapping.branch_id)
        .outerjoin(Semester, Semester.id == CurriculumMapping.semester_id)
        .order_by(Scheme.code, Branch.name, Semester.number, Subject.code)
    ).all()
    out = []
    for subject, mapping, branch, semester, scheme in rows:
        paper_count = db.scalar(
            select(func.count(ExaminationPaper.id)).where(
                ExaminationPaper.subject_id == subject.id
            )
        ) or 0
        supp_count = db.scalar(
            select(func.count(ExaminationPaper.id)).where(
                ExaminationPaper.subject_id == subject.id,
                ExaminationPaper.exam_type == "Supplementary",
            )
        ) or 0
        question_count = db.scalar(
            select(func.count(Question.id))
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .where(ExaminationPaper.subject_id == subject.id)
        ) or 0
        answer_count = db.scalar(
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
        missing = []
        if not syllabus:
            missing.append("syllabus")
        if not supp_count:
            missing.append("supplementary_papers")
        if question_count and answer_count < question_count:
            missing.append("answers")
        out.append({
            "scheme": scheme.code,
            "branch": branch.name if branch else None,
            "semester": semester.number if semester else None,
            "subject_code": subject.code,
            "subject_name": subject.name,
            "subject_id": subject.id,
            "syllabus": bool(syllabus),
            "papers": paper_count,
            "supplementary_papers": supp_count,
            "questions": question_count,
            "answers": answer_count,
            "reviewed_answers": reviewed,
            "missing": missing,
        })
    return out


@router.get("/admin/documents")
def list_documents(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    docs = db.scalars(select(SourceDocument).order_by(SourceDocument.id.desc()).limit(500)).all()
    return [
        {"id": d.id, "url": d.url, "organization": d.source_organization,
         "document_type": d.document_type, "exam_year": d.exam_year,
         "exam_month": d.exam_month, "exam_type": d.exam_type,
         "checksum": d.checksum_sha256, "file_path": d.file_path,
         "downloaded_at": d.downloaded_at, "verification_status": d.verification_status,
         "redistribution_status": d.redistribution_status,
         "subject_id": d.subject_id}
        for d in docs
    ]


@router.get("/admin/jobs")
def list_jobs(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    jobs = db.scalars(select(IngestionJob).order_by(IngestionJob.id.desc()).limit(100)).all()
    return [
        {"id": j.id, "source": j.source, "status": j.status, "started_at": j.started_at,
         "finished_at": j.finished_at, "stats": j.stats, "error": j.error}
        for j in jobs
    ]


class TriggerIngestion(BaseModel):
    task: str  # download_source | parse_pending | generate_predictions
    subject_id: int | None = None
    source_url: str | None = None
    limit: int = 25


@router.post("/admin/ingestion/trigger")
def trigger_ingestion(
    payload: TriggerIngestion,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    allowed = {"download_source", "parse_pending", "generate_predictions"}
    if payload.task not in allowed:
        raise HTTPException(422, f"task must be one of {sorted(allowed)}")
    job = IngestionJob(
        source=f"{payload.task}" + (f":subject={payload.subject_id}" if payload.subject_id else "")
        + (f":{payload.source_url}" if payload.source_url else ""),
        status="queued",
        stats={"task": payload.task, "subject_id": payload.subject_id,
               "source_url": payload.source_url, "limit": payload.limit},
    )
    db.add(job)
    _audit(db, admin, "ingestion.trigger", "ingestion_job", details=job.stats)
    db.commit()
    return {"job_id": job.id, "status": "queued"}


@router.get("/admin/review-queue")
def review_queue(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    jobs = db.scalars(
        select(ContentReviewJob).where(ContentReviewJob.status == "open")
        .order_by(ContentReviewJob.id.desc()).limit(200)
    ).all()
    return [
        {"id": j.id, "entity_type": j.entity_type, "entity_id": j.entity_id,
         "reason": j.reason, "created_at": j.created_at, "status": j.status}
        for j in jobs
    ]


class QuestionEdit(BaseModel):
    question_text: str | None = None
    marks: int | None = None
    module_number: int | None = None
    topic: str | None = None
    verification_status: str | None = None


@router.patch("/admin/questions/{question_id}")
def edit_question(
    question_id: int,
    payload: QuestionEdit,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.get(Question, question_id)
    if q is None:
        raise HTTPException(404, "Question not found")
    changes = payload.model_dump(exclude_unset=True)
    for key, value in changes.items():
        setattr(q, key, value)
    _audit(db, admin, "question.update", "question", q.id, changes)
    db.commit()
    return {"ok": True, "question_id": q.id, "updated": changes}


class AnswerEdit(BaseModel):
    content_md: str | None = None
    change_note: str = ""
    verification_status: str | None = None


@router.patch("/admin/answers/{answer_id}")
def edit_answer(
    answer_id: int,
    payload: AnswerEdit,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    if payload.verification_status is not None and (
        payload.verification_status not in ANSWER_VERIFICATION_STATUSES
    ):
        raise HTTPException(
            422,
            f"verification_status must be one of {sorted(ANSWER_VERIFICATION_STATUSES)}",
        )
    if payload.content_md is not None and not payload.content_md.strip():
        raise HTTPException(422, "content_md cannot be empty")
    answer = db.get(Answer, answer_id)
    if answer is None:
        raise HTTPException(404, "Answer not found")
    previous_status = answer.verification_status
    version = db.scalar(
        select(func.count(AnswerVersion.id)).where(AnswerVersion.answer_id == answer.id)
    ) or 0
    content_changed = payload.content_md is not None and payload.content_md != answer.content_md
    if content_changed:
        db.add(AnswerVersion(answer_id=answer.id, version=version + 1,
                             content_md=answer.content_md, change_note=payload.change_note))
        answer.content_md = payload.content_md
        version += 1
        # Edited content has not been re-verified unless explicitly stated.
        if payload.verification_status is None:
            answer.verification_status = "ai_generated_unverified"
            answer.verified_at = None
    if payload.verification_status is not None:
        answer.verification_status = payload.verification_status
        answer.verified_at = (
            datetime.now(UTC) if payload.verification_status == "human_verified" else None
        )
    if payload.content_md is not None or payload.verification_status == "human_verified":
        answer.review_status = "approved"
        answer.quality_status = "human_reviewed"
        answer.reviewed_by = admin.id
    _audit(db, admin, "answer.update", "answer", answer.id, {
        "change_note": payload.change_note,
        "content_changed": content_changed,
        "version": version,
        "previous_verification_status": previous_status,
        "verification_status": answer.verification_status,
        "verified_at": answer.verified_at.isoformat() if answer.verified_at else None,
    })
    db.commit()
    return {
        "ok": True,
        "answer_id": answer.id,
        "version": version,
        "verification_status": answer.verification_status,
        "verified_at": answer.verified_at,
    }


@router.post("/admin/predicted-papers/{subject_id}/generate")
def queue_prediction(
    subject_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    job = IngestionJob(source=f"generate_predictions:subject={subject_id}", status="queued",
                       stats={"task": "generate_predictions", "subject_id": subject_id})
    db.add(job)
    _audit(db, admin, "prediction.queue", "subject", subject_id)
    db.commit()
    return {"job_id": job.id}


@router.get("/admin/stats")
def admin_stats(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    def count(model):
        return db.scalar(select(func.count()).select_from(model)) or 0

    total_size = db.scalar(select(func.sum(SourceDocument.size_bytes))) or 0
    return {
        "users": count(User),
        "schemes": count(Scheme),
        "branches": count(Branch),
        "subjects": count(Subject),
        "source_documents": count(SourceDocument),
        "examination_papers": count(ExaminationPaper),
        "questions": count(Question),
        "answers": count(Answer),
        "predicted_papers": count(PredictedPaper),
        "open_review_jobs": db.scalar(
            select(func.count(ContentReviewJob.id)).where(ContentReviewJob.status == "open")
        ) or 0,
        "storage_bytes": total_size,
        "storage_mb": round(total_size / (1024 * 1024), 2),
    }


VIDEO_URL_PREFIX = "Video: "
YOUTUBE_URL_PREFIXES = (
    "https://www.youtube.com/watch?v=",
    "https://youtu.be/",
)


def _parse_video_url(description: str | None) -> str | None:
    if not description or not description.startswith(VIDEO_URL_PREFIX):
        return None
    remainder = description[len(VIDEO_URL_PREFIX):]
    if " | " in remainder:
        candidate = remainder.split(" | ", 1)[0]
    else:
        candidate = remainder.split(" |", 1)[0]
    if candidate.startswith(YOUTUBE_URL_PREFIXES):
        return candidate
    return None


class ErrorReportCreate(BaseModel):
    question_id: int | None = None
    answer_id: int | None = None
    category: str | None = None
    description: str = Field(..., min_length=1)
    video_url: str | None = None


@router.post("/error-reports")
def report_error(
    payload: ErrorReportCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if not payload.description.strip():
        raise HTTPException(422, "description is required")
    category = payload.category.strip() if payload.category is not None else None
    if category is not None and category not in ERROR_REPORT_CATEGORIES:
        raise HTTPException(
            422, f"category must be one of {sorted(ERROR_REPORT_CATEGORIES)}"
        )
    video_url = payload.video_url
    if video_url is not None:
        video_url = video_url.strip()
        if (
            len(video_url) > 300
            or not video_url.startswith(YOUTUBE_URL_PREFIXES)
        ):
            raise HTTPException(
                422, "video_url must be a YouTube watch or youtu.be URL (max 300 chars)"
            )
    description = payload.description
    if video_url:
        description = f"Video: {video_url} | {description}"
    report = ErrorReport(user_id=user.id, question_id=payload.question_id,
                         answer_id=payload.answer_id, category=category,
                         description=description)
    db.add(report)
    db.commit()
    return {"id": report.id, "status": "open", "category": category}


@router.get("/admin/error-reports")
def list_error_reports(
    category: str | None = Query(default=None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    if category is not None and category not in ERROR_REPORT_CATEGORIES:
        raise HTTPException(
            422, f"category must be one of {sorted(ERROR_REPORT_CATEGORIES)}"
        )
    stmt = select(ErrorReport)
    if category is not None:
        stmt = stmt.where(ErrorReport.category == category)
    rows = db.scalars(stmt.order_by(ErrorReport.id.desc()).limit(200)).all()
    return [
        {"id": r.id, "question_id": r.question_id, "answer_id": r.answer_id,
         "category": r.category, "description": r.description, "status": r.status,
         "created_at": r.created_at, "video_url": _parse_video_url(r.description)}
        for r in rows
    ]


class ErrorReportUpdate(BaseModel):
    status: str
    admin_note: str | None = None


@router.patch("/admin/error-reports/{report_id}")
def update_error_report(
    report_id: int,
    payload: ErrorReportUpdate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    report = db.get(ErrorReport, report_id)
    if report is None:
        raise HTTPException(404, "Report not found")
    report.status = payload.status
    report.admin_note = payload.admin_note
    _audit(db, admin, "error_report.update", "error_report", report.id,
           {"status": payload.status})
    db.commit()
    return {"ok": True}


@router.get("/admin/audit-logs")
def audit_logs(admin: User = Depends(require_admin), db: Session = Depends(get_db)):
    logs = db.scalars(select(AdminAuditLog).order_by(AdminAuditLog.id.desc()).limit(200)).all()
    return [
        {"id": l.id, "admin_user_id": l.admin_user_id, "action": l.action,
         "entity_type": l.entity_type, "entity_id": l.entity_id, "details": l.details,
         "created_at": l.created_at}
        for l in logs
    ]
