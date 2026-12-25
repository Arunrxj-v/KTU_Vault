"""Tests for the centralized subject metrics service."""

import sys
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from app.config import get_settings  # noqa: E402
from app.db import Base  # noqa: E402
from app.models import (  # noqa: E402
    Bookmark,
    Branch,
    CurriculumMapping,
    ExaminationPaper,
    HistoricalQuestionStat,
    Question,
    RevisionSchedule,
    Scheme,
    SchemeBranch,
    Semester,
    SemanticCluster,
    SourceDocument,
    Subject,
    User,
    UserQuestionProgress,
)
from app.services.metrics import subject_metrics  # noqa: E402


def _make_subject(db_session):
    scheme = Scheme(code="2019", name="KTU 2019 Scheme", description="test")
    db_session.add(scheme)
    db_session.flush()
    branch = Branch(code="cse", name="Computer Science", verification_status="verified")
    db_session.add(branch)
    db_session.flush()
    db_session.add(SchemeBranch(scheme_id=scheme.id, branch_id=branch.id))
    sem = Semester(number=5)
    db_session.add(sem)
    db_session.flush()
    subject = Subject(scheme_id=scheme.id, code="TST100", name="Test Subject", credits=3)
    db_session.add(subject)
    db_session.flush()
    db_session.add(CurriculumMapping(subject_id=subject.id, branch_id=branch.id, semester_id=sem.id))
    db_session.commit()
    return subject


def test_zero_over_zero(db_session):
    subject = _make_subject(db_session)
    m = subject_metrics(db_session, subject.id)
    assert m["raw_questions"] == 0
    assert m["validated_questions"] == 0
    assert m["semantic_clusters"] == 0
    assert m["unique_concepts"] == 0
    assert m["repeated_concepts"] == 0
    assert m["total_unique"] == 0
    assert m["completed_unique"] == 0
    assert m["percentage"] == 0.0
    assert m["unanswered_questions"] == 0
    assert m["bookmarked_questions"] == 0
    assert m["revision_queue_count"] == 0


def test_repeated_questions_do_not_inflate_unique_concepts(db_session, seed):
    subject = seed["subject"]
    # Create two clusters for the subject.
    c1 = SemanticCluster(subject_id=subject.id, label="cluster-a")
    c2 = SemanticCluster(subject_id=subject.id, label="cluster-b")
    db_session.add_all([c1, c2])
    db_session.flush()

    questions = db_session.query(Question).order_by(Question.id).all()
    # Four questions collapse into cluster 1, one into cluster 2, rest unclustered.
    for q in questions[:4]:
        q.semantic_cluster_id = c1.id
    questions[4].semantic_cluster_id = c2.id
    db_session.commit()

    # Historical stats: one repeated, one single.
    db_session.add(HistoricalQuestionStat(subject_id=subject.id, semantic_cluster_id=c1.id, appearances=2))
    db_session.add(HistoricalQuestionStat(subject_id=subject.id, semantic_cluster_id=c2.id, appearances=1))
    db_session.commit()

    m = subject_metrics(db_session, subject.id)
    assert m["raw_questions"] == 6
    assert m["semantic_clusters"] == 2
    assert m["unique_concepts"] == 2
    assert m["repeated_concepts"] == 1
    # Unclustered question does not add to unique concepts.
    assert m["unique_concepts"] == m["semantic_clusters"]


def test_user_progress_and_user_specific_counts(db_session, seed):
    subject = seed["subject"]
    user = User(email="u@example.com", name="User")
    db_session.add(user)
    db_session.flush()

    c1 = SemanticCluster(subject_id=subject.id, label="cluster-a")
    db_session.add(c1)
    db_session.flush()
    questions = db_session.query(Question).order_by(Question.id).all()
    for q in questions[:2]:
        q.semantic_cluster_id = c1.id
    db_session.commit()

    # Complete two questions in the same cluster -> one unique concept.
    for q in questions[:2]:
        db_session.add(UserQuestionProgress(user_id=user.id, question_id=q.id, status="completed"))
    db_session.commit()

    # Bookmark and revision entries.
    db_session.add(Bookmark(user_id=user.id, question_id=questions[0].id))
    db_session.add(RevisionSchedule(user_id=user.id, question_id=questions[1].id, status="active"))
    db_session.commit()

    m = subject_metrics(db_session, subject.id, user_id=user.id)
    assert m["total_unique"] == 1
    assert m["completed_unique"] == 1
    assert m["percentage"] == 100.0
    assert m["unanswered_questions"] == 4  # 6 raw - 2 completed
    assert m["bookmarked_questions"] == 1
    assert m["revision_queue_count"] == 1

    # Completion of duplicate cluster members does not inflate.
    assert m["completed_unique"] <= m["total_unique"]


def test_cst402_consistency_if_available():
    settings = get_settings()
    try:
        engine = create_engine(settings.database_url)
        with engine.connect() as conn:
            sid = conn.execute(text("SELECT id FROM subjects WHERE code='CST402'")).scalar()
    except Exception:
        pytest.skip("database unavailable")
    if sid is None:
        pytest.skip("CST402 not present")
    Session = sessionmaker(bind=engine)
    db = Session()
    try:
        m = subject_metrics(db, sid)
    finally:
        db.close()
    assert m["unique_concepts"] == 42
    assert m["semantic_clusters"] == 42
    assert m["unique_concepts"] == m["semantic_clusters"]
