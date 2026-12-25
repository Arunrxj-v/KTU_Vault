"""Centralized academic metrics for a subject.

All counts use one consistent definition so dashboard, subject workspace and
progress endpoints agree.  Cluster-based "unique concepts" never mix clustered
and unclustered question ids into a single count.
"""

from __future__ import annotations

from typing import Any

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import (
    Bookmark,
    ExaminationPaper,
    HistoricalQuestionStat,
    Question,
    RevisionSchedule,
    UserQuestionProgress,
)


def subject_metrics(db: Session, subject_id: int, user_id: int | None = None) -> dict[str, Any]:
    """Return explicit, consistent metrics for ``subject_id``.

    ``user_id`` is optional; when supplied the user-specific counts
    (``unanswered_questions``, ``bookmarked_questions``, ``revision_queue_count``,
    ``completed_unique``) are scoped to that user.
    """

    # Raw questions across all papers of the subject.
    raw_questions = db.scalar(
        select(func.count(Question.id))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
    ) or 0

    # Questions whose verification status is trusted.
    validated_questions = db.scalar(
        select(func.count(Question.id))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(
            ExaminationPaper.subject_id == subject_id,
            Question.verification_status.in_(("verified", "auto_extracted")),
        )
    ) or 0

    # Distinct non-null semantic cluster ids only.  Unclustered questions are
    # deliberately NOT folded in via coalesce(..., -id).
    semantic_clusters = db.scalar(
        select(func.count(func.distinct(Question.semantic_cluster_id)))
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(
            ExaminationPaper.subject_id == subject_id,
            Question.semantic_cluster_id.is_not(None),
        )
    ) or 0
    unique_concepts = semantic_clusters

    # Historical stats that represent a concept seen in more than one paper.
    repeated_concepts = db.scalar(
        select(func.count(HistoricalQuestionStat.id)).where(
            HistoricalQuestionStat.subject_id == subject_id,
            HistoricalQuestionStat.appearances > 1,
        )
    ) or 0

    total_unique = unique_concepts

    # User-specific values.
    completed_unique = 0
    unanswered_questions = 0
    bookmarked_questions = 0
    revision_queue_count = 0

    if user_id is not None:
        completed_unique = db.scalar(
            select(func.count(func.distinct(Question.semantic_cluster_id)))
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .join(UserQuestionProgress, UserQuestionProgress.question_id == Question.id)
            .where(
                ExaminationPaper.subject_id == subject_id,
                UserQuestionProgress.user_id == user_id,
                UserQuestionProgress.status.in_(("completed", "confident")),
                Question.semantic_cluster_id.is_not(None),
            )
        ) or 0

        # Questions in the subject the user has not yet completed/confident.
        completed_question_ids = set(
            db.scalars(
                select(Question.id)
                .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
                .join(UserQuestionProgress, UserQuestionProgress.question_id == Question.id)
                .where(
                    ExaminationPaper.subject_id == subject_id,
                    UserQuestionProgress.user_id == user_id,
                    UserQuestionProgress.status.in_(("completed", "confident")),
                )
            ).all()
        )
        subject_question_ids = set(
            db.scalars(
                select(Question.id)
                .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
                .where(ExaminationPaper.subject_id == subject_id)
            ).all()
        )
        unanswered_questions = len(subject_question_ids - completed_question_ids)

        bookmarked_questions = db.scalar(
            select(func.count(Bookmark.id))
            .join(Question, Bookmark.question_id == Question.id)
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .where(
                Bookmark.user_id == user_id,
                ExaminationPaper.subject_id == subject_id,
            )
        ) or 0

        revision_queue_count = db.scalar(
            select(func.count(RevisionSchedule.id))
            .join(Question, RevisionSchedule.question_id == Question.id)
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .where(
                RevisionSchedule.user_id == user_id,
                ExaminationPaper.subject_id == subject_id,
                RevisionSchedule.status == "active",
            )
        ) or 0

    percentage = (
        min(100.0, round(completed_unique / total_unique * 100, 1))
        if total_unique
        else 0.0
    )

    return {
        "raw_questions": raw_questions,
        "validated_questions": validated_questions,
        "semantic_clusters": semantic_clusters,
        "unique_concepts": unique_concepts,
        "repeated_concepts": repeated_concepts,
        "unanswered_questions": unanswered_questions,
        "bookmarked_questions": bookmarked_questions,
        "revision_queue_count": revision_queue_count,
        "completed_unique": completed_unique,
        "total_unique": total_unique,
        "percentage": percentage,
    }
