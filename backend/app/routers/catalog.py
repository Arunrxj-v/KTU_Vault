"""Catalog APIs: schemes, branches, semesters, subjects, syllabus."""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import (
    Branch,
    CurriculumMapping,
    ExaminationPaper,
    Module,
    Question,
    Scheme,
    Semester,
    Subject,
    Syllabus,
)

router = APIRouter(tags=["catalog"])


def _subject_counts(db: Session, subject_id: int) -> dict:
    papers = db.scalar(
        select(func.count(ExaminationPaper.id)).where(
            ExaminationPaper.subject_id == subject_id
        )
    ) or 0
    questions = db.scalar(
        select(func.count(Question.id))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
    ) or 0
    supplementary = db.scalar(
        select(func.count(ExaminationPaper.id)).where(
            ExaminationPaper.subject_id == subject_id,
            ExaminationPaper.exam_type == "Supplementary",
        )
    ) or 0
    syllabus = db.scalar(
        select(func.count(Syllabus.id)).where(Syllabus.subject_id == subject_id)
    ) or 0
    return {
        "paper_count": papers,
        "supplementary_paper_count": supplementary,
        "question_count": questions,
        "syllabus_available": syllabus > 0,
    }


@router.get("/catalog/schemes")
def list_schemes(db: Session = Depends(get_db)):
    schemes = db.scalars(select(Scheme).where(Scheme.is_active).order_by(Scheme.code)).all()
    out = []
    for s in schemes:
        branch_count = db.scalar(
            select(func.count()).select_from(Subject)
            .where(Subject.scheme_id == s.id)
        )
        out.append({
            "id": s.id, "code": s.code, "name": s.name,
            "description": s.description, "is_active": s.is_active,
            "branch_count": len(s.branches),
            "subject_count": branch_count or 0,
        })
    return out


@router.get("/catalog/branches")
def list_branches(scheme_id: int = Query(...), db: Session = Depends(get_db)):
    scheme = db.get(Scheme, scheme_id)
    if scheme is None:
        raise HTTPException(404, "Scheme not found")
    return [
        {"id": b.id, "code": b.code, "name": b.name, "short_name": b.short_name,
         "verification_status": b.verification_status}
        for b in sorted(scheme.branches, key=lambda b: b.name)
    ]


@router.get("/catalog/semesters")
def list_semesters(db: Session = Depends(get_db)):
    return [{"id": s.id, "number": s.number} for s in
            db.scalars(select(Semester).order_by(Semester.number))]


@router.get("/catalog/subjects")
def list_subjects(
    scheme_id: int = Query(...),
    branch_id: int | None = None,
    semester: int | None = None,
    db: Session = Depends(get_db),
):
    stmt = select(Subject).where(Subject.scheme_id == scheme_id, Subject.is_active)
    if branch_id is not None or semester is not None:
        stmt = stmt.join(CurriculumMapping, CurriculumMapping.subject_id == Subject.id)
        if branch_id is not None:
            stmt = stmt.where(CurriculumMapping.branch_id == branch_id)
        if semester is not None:
            stmt = stmt.join(Semester, Semester.id == CurriculumMapping.semester_id).where(
                Semester.number == semester
            )
    subjects = db.scalars(stmt.order_by(Subject.code)).unique().all()
    paper_meta: dict[int, list[tuple[int, int | None, str | None]]] = {}
    if subjects:
        rows = db.execute(
            select(ExaminationPaper.subject_id, ExaminationPaper.id,
                   ExaminationPaper.exam_year, ExaminationPaper.exam_month)
            .where(ExaminationPaper.subject_id.in_([s.id for s in subjects]))
            .order_by(ExaminationPaper.exam_year.desc().nullslast(),
                      ExaminationPaper.id.desc())
        ).all()
        for subject_id, paper_id, year, month in rows:
            paper_meta.setdefault(subject_id, []).append((paper_id, year, month))
    out = []
    for subj in subjects:
        mapping = subj.curriculum_mappings[0] if subj.curriculum_mappings else None
        sem = db.get(Semester, mapping.semester_id) if mapping else None
        counts = _subject_counts(db, subj.id)
        sessions: list[str] = []
        for _paper_id, year, month in paper_meta.get(subj.id, []):
            label = f"{month or 'Unknown'} {year or ''}".strip()
            if label not in sessions:
                sessions.append(label)
        meta = paper_meta.get(subj.id, [])
        out.append({
            "id": subj.id, "code": subj.code, "name": subj.name,
            "credits": subj.credits, "category": subj.category,
            "semester": sem.number if sem else None,
            "branch_id": mapping.branch_id if mapping else None,
            "latest_exam": sessions[0] if sessions else None,
            "latest_paper_id": meta[0][0] if meta else None,
            "recent_sessions": sessions[:3],
            **counts,
        })
    return out


@router.get("/subjects/{subject_id}")
def subject_detail(subject_id: int, db: Session = Depends(get_db)):
    subj = db.get(Subject, subject_id)
    if subj is None:
        raise HTTPException(404, "Subject not found")
    mappings = []
    for m in subj.curriculum_mappings:
        branch = db.get(Branch, m.branch_id)
        sem = db.get(Semester, m.semester_id)
        mappings.append({
            "branch_id": m.branch_id,
            "branch_name": branch.name if branch else None,
            "semester": sem.number if sem else None,
        })
    syllabus = db.scalar(
        select(Syllabus).where(Syllabus.subject_id == subj.id).order_by(Syllabus.id.desc())
    )
    return {
        "id": subj.id, "code": subj.code, "name": subj.name,
        "scheme": subj.scheme.code, "credits": subj.credits,
        "category": subj.category, "subject_type": subj.subject_type,
        "curriculum": mappings,
        "syllabus": {
            "id": syllabus.id,
            "official_url": syllabus.official_url,
            "credits": syllabus.credits,
            "course_objectives": syllabus.course_objectives,
            "course_outcomes": syllabus.course_outcomes,
            "prerequisites": syllabus.prerequisites,
            "assessment_pattern": syllabus.assessment_pattern,
            "exam_pattern": syllabus.exam_pattern,
            "textbooks": syllabus.textbooks,
            "reference_books": syllabus.reference_books,
            "verification_status": syllabus.verification_status,
            "module_count": len(syllabus.modules),
        } if syllabus else None,
        **_subject_counts(db, subj.id),
    }


@router.get("/subjects/{subject_id}/syllabus")
def subject_syllabus(subject_id: int, db: Session = Depends(get_db)):
    syllabus = db.scalar(
        select(Syllabus).where(Syllabus.subject_id == subject_id).order_by(Syllabus.id.desc())
    )
    if syllabus is None:
        raise HTTPException(404, "No syllabus available for this subject")
    modules = []
    for mod in syllabus.modules:
        q_count = db.scalar(
            select(func.count(Question.id))
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .where(ExaminationPaper.subject_id == subject_id,
                   Question.module_number == mod.number)
        ) or 0
        modules.append({
            "id": mod.id, "number": mod.number, "title": mod.title,
            "content": mod.content, "hours": mod.hours,
            "question_count": q_count,
            "topics": [{"id": t.id, "name": t.name, "slug": t.slug} for t in mod.topics],
        })
    return {
        "id": syllabus.id,
        "official_url": syllabus.official_url,
        "course_objectives": syllabus.course_objectives,
        "course_outcomes": syllabus.course_outcomes,
        "prerequisites": syllabus.prerequisites,
        "assessment_pattern": syllabus.assessment_pattern,
        "exam_pattern": syllabus.exam_pattern,
        "textbooks": syllabus.textbooks,
        "reference_books": syllabus.reference_books,
        "modules": modules,
    }


@router.get("/subjects/{subject_id}/papers")
def subject_papers(subject_id: int, db: Session = Depends(get_db)):
    papers = db.scalars(
        select(ExaminationPaper).where(ExaminationPaper.subject_id == subject_id)
        .order_by(ExaminationPaper.exam_year.desc())
    ).all()
    out = []
    for p in papers:
        q_count = db.scalar(
            select(func.count(Question.id)).where(Question.paper_id == p.id)
        ) or 0
        out.append({
            "id": p.id, "exam_year": p.exam_year, "exam_month": p.exam_month,
            "exam_type": p.exam_type, "duration_minutes": p.duration_minutes,
            "max_marks": p.max_marks, "question_count": q_count,
            "verification_status": p.verification_status,
            "source_document_id": p.source_document_id,
        })
    return out


@router.get("/papers/recent")
def recent_papers(limit: int = Query(10, ge=1, le=50), db: Session = Depends(get_db)):
    """Most recent examination papers with subject and format metadata."""
    rows = db.execute(
        select(ExaminationPaper, Subject)
        .join(Subject, Subject.id == ExaminationPaper.subject_id)
        .order_by(ExaminationPaper.exam_year.desc().nullslast(),
                  ExaminationPaper.id.desc())
        .limit(limit)
    ).all()
    out = []
    for paper, subject in rows:
        question_count = db.scalar(
            select(func.count(Question.id)).where(Question.paper_id == paper.id)
        ) or 0
        out.append({
            "paper_id": paper.id, "subject_id": subject.id,
            "subject_code": subject.code, "subject_name": subject.name,
            "exam_year": paper.exam_year, "exam_month": paper.exam_month,
            "exam_type": paper.exam_type, "max_marks": paper.max_marks,
            "duration_minutes": paper.duration_minutes,
            "question_count": question_count,
            "verification_status": paper.verification_status,
        })
    return out
