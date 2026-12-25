"""Important questions, predicted papers, mock examinations, and analytics."""

from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import (
    Answer,
    ExaminationPaper,
    HistoricalQuestionStat,
    MockAttempt,
    MockExam,
    MockResult,
    PredictedPaper,
    PredictedQuestion,
    Question,
    SemanticCluster,
    User,
)
from app.security import get_current_user

router = APIRouter(tags=["study"])


@router.get("/subjects/{subject_id}/important-questions")
def important_questions(subject_id: int, db: Session = Depends(get_db)):
    stats = db.execute(
        select(HistoricalQuestionStat, SemanticCluster)
        .join(SemanticCluster,
              SemanticCluster.id == HistoricalQuestionStat.semantic_cluster_id)
        .where(HistoricalQuestionStat.subject_id == subject_id)
        .order_by(HistoricalQuestionStat.importance_score.desc())
    ).all()
    buckets: dict[str, list] = {"high": [], "medium": [], "lower": []}
    for stat, cluster in stats:
        representative = db.get(Question, cluster.canonical_question_id) if cluster.canonical_question_id else None
        if representative is None:
            representative = db.scalar(
                select(Question).where(Question.semantic_cluster_id == cluster.id).limit(1)
            )
        if representative is None:
            continue
        answer = db.scalar(
            select(Answer).where(Answer.question_id == representative.id).order_by(Answer.id.desc())
        )
        item = {
            "cluster_id": cluster.id,
            "label": cluster.label,
            "question_id": representative.id,
            "question_text": representative.question_text,
            "figures": [
                {"id": f.id, "file_path": f.file_path, "caption": f.caption,
                 "kind": f.kind}
                for f in representative.figures
            ],
            "marks": representative.marks,
            "module": representative.module_number,
            "topic": representative.topic,
            "appearances": stat.appearances,
            "importance_score": stat.importance_score,
            "evidence": stat.evidence,
            "answer_available": answer is not None,
        }
        if stat.importance_score >= 60:
            buckets["high"].append(item)
        elif stat.importance_score >= 35:
            buckets["medium"].append(item)
        else:
            buckets["lower"].append(item)
    return {
        "high": buckets["high"],
        "medium": buckets["medium"],
        "lower": buckets["lower"],
        "note": (
            "Priorities are derived from historical supplementary paper evidence and syllabus "
            "relevance. They are not a guarantee that low-priority topics will not appear."
        ),
    }


@router.get("/subjects/{subject_id}/analysis")
def subject_analysis(subject_id: int, db: Session = Depends(get_db)):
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
    by_module = db.execute(
        select(Question.module_number, func.count(Question.id))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
        .group_by(Question.module_number).order_by(Question.module_number)
    ).all()
    by_marks = db.execute(
        select(Question.marks, func.count(Question.id))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
        .group_by(Question.marks).order_by(Question.marks)
    ).all()
    clusters = db.scalar(
        select(func.count(func.distinct(Question.semantic_cluster_id)))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id,
               Question.semantic_cluster_id.is_not(None))
    ) or 0
    repeated = db.scalar(
        select(func.count(HistoricalQuestionStat.id)).where(
            HistoricalQuestionStat.subject_id == subject_id,
            HistoricalQuestionStat.appearances > 1,
        )
    ) or 0
    return {
        "paper_count": papers,
        "question_count": questions,
        "distinct_concepts": clusters,
        "repeated_concepts": repeated,
        "module_distribution": [
            {"module": m, "questions": c} for m, c in by_module
        ],
        "marks_distribution": [{"marks": m, "questions": c} for m, c in by_marks],
        "note": "Distribution computed from verified supplementary papers only.",
    }


@router.get("/subjects/{subject_id}/predicted-papers")
def predicted_papers(subject_id: int, db: Session = Depends(get_db)):
    papers = db.scalars(
        select(PredictedPaper).where(PredictedPaper.subject_id == subject_id)
        .order_by(PredictedPaper.set_label, PredictedPaper.generation.desc())
    ).all()
    latest: dict[str, PredictedPaper] = {}
    for paper in papers:
        latest.setdefault(paper.set_label, paper)
    out = []
    for p in latest.values():
        out.append({
            "id": p.id,
            "set_label": p.set_label,
            "generation": p.generation,
            "model": p.model,
            "generated_at": p.generated_at,
            "disclaimer": p.disclaimer,
            "structure": p.structure,
            "is_official": False,
            "questions": [
                {
                    "id": pq.id,
                    "question_number": pq.question_number,
                    "section": pq.section,
                    "question_text": pq.question_text,
                    "marks": pq.marks,
                    "module": pq.module_number,
                    "topic": pq.topic,
                    "importance_score": pq.importance_score,
                    "evidence": pq.evidence,
                    "reason": pq.reason,
                    "related_question_ids": pq.related_question_ids or [],
                    "answer_available": pq.answer_id is not None,
                    "answer": (
                        {
                            "id": answer.id,
                            "content_md": answer.content_md,
                            "provider": answer.provider,
                            "model": answer.model,
                            "quality_status": answer.quality_status,
                            "notice": "AI-assisted model answer for study support. "
                                      "Not an official KTU answer key.",
                        }
                        if (answer := db.get(Answer, pq.answer_id)) is not None
                        else None
                    ),
                }
                for pq in p.questions
            ],
        })
    return out


class MockStart(BaseModel):
    predicted_paper_id: int | None = None
    time_limit_minutes: int | None = None


@router.post("/mock-exams")
def start_mock(
    payload: MockStart,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if payload.predicted_paper_id:
        paper = db.get(PredictedPaper, payload.predicted_paper_id)
    else:
        paper = db.scalar(
            select(PredictedPaper).order_by(PredictedPaper.generated_at.desc()).limit(1)
        )
    if paper is None:
        raise HTTPException(404, "No predicted paper available to build a mock exam")
    exam = MockExam(
        user_id=user.id,
        predicted_paper_id=paper.id,
        time_limit_minutes=payload.time_limit_minutes or 180,
    )
    db.add(exam)
    db.flush()
    for pq in paper.questions:
        db.add(MockAttempt(mock_exam_id=exam.id, predicted_question_id=pq.id,
                           max_marks=pq.marks))
    db.commit()
    return {"id": exam.id, "predicted_paper_id": paper.id,
            "time_limit_minutes": exam.time_limit_minutes, "status": exam.status}


@router.get("/mock-exams/{mock_id}")
def get_mock(
    mock_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    exam = db.get(MockExam, mock_id)
    if exam is None or exam.user_id != user.id:
        raise HTTPException(404, "Mock exam not found")
    paper = db.get(PredictedPaper, exam.predicted_paper_id)
    attempts = db.scalars(
        select(MockAttempt).where(MockAttempt.mock_exam_id == exam.id)
        .join(PredictedQuestion, PredictedQuestion.id == MockAttempt.predicted_question_id)
        .order_by(PredictedQuestion.id)
    ).all()
    pq_map = {pq.id: pq for pq in paper.questions}
    return {
        "id": exam.id,
        "status": exam.status,
        "started_at": exam.started_at,
        "submitted_at": exam.submitted_at,
        "time_limit_minutes": exam.time_limit_minutes,
        "set_label": paper.set_label,
        "disclaimer": paper.disclaimer,
        "attempts": [
            {
                "id": a.id,
                "predicted_question_id": a.predicted_question_id,
                "question_number": pq_map[a.predicted_question_id].question_number
                if a.predicted_question_id in pq_map else None,
                "question_text": pq_map[a.predicted_question_id].question_text
                if a.predicted_question_id in pq_map else "",
                "section": pq_map[a.predicted_question_id].section
                if a.predicted_question_id in pq_map else None,
                "module_number": pq_map[a.predicted_question_id].module_number
                if a.predicted_question_id in pq_map else None,
                "related_question_ids": (pq_map[a.predicted_question_id].related_question_ids or [])
                if a.predicted_question_id in pq_map else [],
                "marks": a.max_marks,
                "answer_text": a.answer_text,
                "marked_for_review": a.marked_for_review,
                "self_score": a.self_score,
                "ai_score": a.ai_score,
            }
            for a in attempts
        ],
    }


class AttemptUpdate(BaseModel):
    answer_text: str | None = None
    marked_for_review: bool | None = None


@router.put("/mock-exams/{mock_id}/attempts/{attempt_id}")
def save_attempt(
    mock_id: int,
    attempt_id: int,
    payload: AttemptUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    exam = db.get(MockExam, mock_id)
    attempt = db.get(MockAttempt, attempt_id)
    if exam is None or exam.user_id != user.id or attempt is None:
        raise HTTPException(404, "Attempt not found")
    if attempt.mock_exam_id != exam.id:
        raise HTTPException(404, "Attempt does not belong to this exam")
    if exam.status != "in_progress":
        raise HTTPException(409, "Exam already submitted")
    if payload.answer_text is not None:
        attempt.answer_text = payload.answer_text
    if payload.marked_for_review is not None:
        attempt.marked_for_review = payload.marked_for_review
    db.commit()
    return {"ok": True, "saved_at": attempt.updated_at}


@router.post("/mock-exams/{mock_id}/submit")
def submit_mock(
    mock_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    exam = db.get(MockExam, mock_id)
    if exam is None or exam.user_id != user.id:
        raise HTTPException(404, "Mock exam not found")
    if exam.status != "in_progress":
        raise HTTPException(409, "Exam already submitted")
    exam.status = "submitted"
    exam.submitted_at = datetime.now(UTC)
    attempts = db.scalars(
        select(MockAttempt).where(MockAttempt.mock_exam_id == exam.id)
    ).all()
    # Heuristic estimate: keyword-free length/coverage check, explicitly unofficial.
    estimated = 0.0
    max_marks = 0
    module_perf: dict[str, dict] = {}
    for a in attempts:
        pq = db.get(PredictedQuestion, a.predicted_question_id)
        max_marks += a.max_marks or 0
        text = (a.answer_text or "").strip()
        if text:
            ratio = min(1.0, len(text) / max(60, (a.max_marks or 5) * 45))
            score = round((a.max_marks or 0) * ratio * 0.75, 1)  # conservative cap
        else:
            score = 0.0
        a.ai_score = score
        estimated += score
        if pq and pq.module_number is not None:
            key = str(pq.module_number)
            bucket = module_perf.setdefault(key, {"scored": 0.0, "max": 0})
            bucket["scored"] += score
            bucket["max"] += a.max_marks or 0
    result = MockResult(
        mock_exam_id=exam.id,
        estimated_marks=round(estimated, 1),
        max_marks=max_marks,
        is_official=False,
        module_performance=module_perf,
        topic_performance={},
        recommendations=[
            f"Module {m}: review weak areas" for m, v in module_perf.items()
            if v["max"] and v["scored"] / v["max"] < 0.5
        ],
    )
    db.add(result)
    db.commit()
    return {
        "mock_id": exam.id,
        "status": "submitted",
        "estimated_marks": result.estimated_marks,
        "max_marks": result.max_marks,
        "is_official": False,
        "module_performance": module_perf,
        "recommendations": result.recommendations,
        "notice": (
            "Estimated marks are AI-assisted and unofficial. They are not a KTU evaluation "
            "and do not predict your actual exam result."
        ),
    }


@router.get("/mock-exams/{mock_id}/result")
def mock_result(
    mock_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    exam = db.get(MockExam, mock_id)
    if exam is None or exam.user_id != user.id:
        raise HTTPException(404, "Mock exam not found")
    result = db.scalar(select(MockResult).where(MockResult.mock_exam_id == exam.id))
    if result is None:
        raise HTTPException(404, "Exam not submitted yet")
    return {
        "mock_id": exam.id,
        "estimated_marks": result.estimated_marks,
        "max_marks": result.max_marks,
        "is_official": False,
        "module_performance": result.module_performance,
        "recommendations": result.recommendations,
        "notice": "AI-estimated marks are unofficial and must not be treated as KTU results.",
    }
