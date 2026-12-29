"""Phase 2.1 + 2.4: answer verification checks, reversible migration, report categories."""

from __future__ import annotations

import importlib
import os
import uuid

import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

from app.config import get_settings
from app.models import AdminAuditLog, Answer, ErrorReport, Question
from app.services.answer_verification import (
    AUTOMATIC_STATUSES,
    DISCLAIMER,
    VERIFICATION_STATUSES,
    evaluate_answer,
)

MIGRATION = importlib.import_module("database.migrations.0002_answer_verification_status")

GOOD_ANSWER = (
    "TCP uses congestion control to avoid overwhelming the network. "
    "The sender maintains a congestion window and adjusts it using slow start, "
    "congestion avoidance, fast retransmit and fast recovery. "
    "When three duplicate acknowledgements arrive, TCP retransmits the lost "
    "segment immediately and halves the congestion window. "
    "During slow start the window grows exponentially until it reaches the slow "
    "start threshold, after which it grows linearly to probe available bandwidth. "
    "This keeps throughput high while preventing congestion collapse."
)
QUESTION = "Explain TCP congestion control and the sliding window mechanism."


# ---------------------------------------------------------------------------
# Pure structural checks
# ---------------------------------------------------------------------------

def _check(result: dict, name: str) -> dict:
    return next(c for c in result["checks"] if c["name"] == name)


def test_evaluate_answer_clean_answer_is_auto_checked_only():
    result = evaluate_answer(QUESTION, GOOD_ANSWER, marks=10)
    assert result["status"] == "auto_checked"
    assert result["status"] in VERIFICATION_STATUSES
    assert result["status"] != "human_verified"
    assert result["human_verified"] is False
    assert result["automatic_only"] is True
    assert result["disclaimer"] == DISCLAIMER
    assert all(c["result"] == "pass" for c in result["checks"])
    assert "technical correctness" in DISCLAIMER.lower()


@pytest.mark.parametrize("placeholder", [
    "", "   \n\t ", "N/A", "TBD", "TODO", "placeholder", "Coming soon",
    "Answer not generated", "no answer",
])
def test_evaluate_answer_detects_empty_or_placeholder(placeholder):
    result = evaluate_answer(QUESTION, placeholder, marks=7)
    assert result["status"] == "needs_review"
    assert _check(result, "non_empty")["result"] == "fail"
    assert result["human_verified"] is False
    assert result["status"] != "human_verified"
    assert result["reasons"]


def test_evaluate_answer_detects_too_short_for_marks():
    short = "TCP uses a window."
    result = evaluate_answer(QUESTION, short, marks=10)
    assert result["status"] == "needs_review"
    assert _check(result, "length_for_marks")["result"] == "fail"
    assert "10 marks" in _check(result, "length_for_marks")["detail"]

    borderline = " ".join(["TCP"] * 40)
    warn_result = evaluate_answer(QUESTION, borderline, marks=10)
    assert _check(warn_result, "length_for_marks")["result"] == "warn"
    assert warn_result["status"] == "needs_review"


@pytest.mark.parametrize("bad_answer", [
    GOOD_ANSWER + "\n```python\nprint('unclosed')",
    GOOD_ANSWER + " $$E = mc^2",
    GOOD_ANSWER + r" \(x + y",
    GOOD_ANSWER + r" \[x + y",
])
def test_evaluate_answer_detects_unbalanced_delimiters(bad_answer):
    result = evaluate_answer(QUESTION, bad_answer, marks=10)
    assert result["status"] == "needs_review"
    assert _check(result, "delimiters_balanced")["result"] == "fail"


def test_evaluate_answer_accepts_balanced_delimiters():
    balanced = GOOD_ANSWER + (
        "\n```python\nwindow = 1024\n```\n$$cwnd \\leftarrow cwnd / 2$$ "
        + r"and \(ssthresh\) with \[a\] pair."
    )
    result = evaluate_answer(QUESTION, balanced, marks=10)
    assert _check(result, "delimiters_balanced")["result"] == "pass"
    assert result["status"] == "auto_checked"


def test_evaluate_answer_detects_obvious_topic_mismatch():
    unrelated = (
        "Photosynthesis converts sunlight into chemical energy inside chloroplasts. "
        "Chlorophyll absorbs light and the Calvin cycle fixes carbon dioxide into "
        "glucose using ATP and NADPH produced by the light dependent reactions."
    )
    result = evaluate_answer(QUESTION, unrelated, marks=10)
    assert result["status"] == "needs_review"
    assert _check(result, "topic_overlap")["result"] == "fail"
    assert _check(result, "topic_overlap")["overlap"] < 0.1


def test_evaluate_answer_uses_syllabus_context_for_short_questions():
    context = {"module": "Transport Layer", "title": "TCP congestion control and flow control"}
    result = evaluate_answer(
        "Define TCP.",
        "TCP is a transport protocol providing reliable ordered delivery with congestion "
        "control, flow control and retransmission of lost segments.",
        marks=3,
        syllabus_context=context,
    )
    assert _check(result, "topic_overlap")["result"] == "pass"


def test_automatic_checks_never_label_human_verified():
    """Even a perfect structural pass must not claim human verification."""
    for context in (None, "human_verified official answer key", {"status": "human_verified"}):
        result = evaluate_answer(QUESTION, GOOD_ANSWER, marks=10, syllabus_context=context)
        assert result["status"] in AUTOMATIC_STATUSES
        assert result["status"] != "human_verified"
        assert result["human_verified"] is False
        assert result["automatic_only"] is True


# ---------------------------------------------------------------------------
# Schema declarations
# ---------------------------------------------------------------------------

def test_model_columns_declare_new_fields():
    from app.db import Base

    answers = Base.metadata.tables["answers"].c
    reports = Base.metadata.tables["error_reports"].c
    assert answers.verification_status.type.length == 32
    assert answers.verification_status.default.arg == "ai_generated_unverified"
    assert answers.verified_at.nullable is True
    assert reports.category.type.length == 48
    assert reports.category.nullable is True


# ---------------------------------------------------------------------------
# Reversible migration on a dedicated isolated test database
# ---------------------------------------------------------------------------

@pytest.fixture()
def migration_engine():
    """Create a throwaway PostgreSQL database so downgrade cannot affect other tests."""
    settings = get_settings()
    base_url = settings.database_url.rsplit("/", 1)[0]
    admin_engine = create_engine(base_url + "/postgres", isolation_level="AUTOCOMMIT")
    db_name = f"supplyprep_test_mig_{os.getpid()}_{uuid.uuid4().hex[:8]}"
    with admin_engine.connect() as conn:
        conn.execute(text(f'CREATE DATABASE "{db_name}"'))
    eng = create_engine(base_url + "/" + db_name)
    with eng.begin() as conn:
        conn.execute(text("CREATE TABLE answers (id SERIAL PRIMARY KEY, content_md TEXT NOT NULL)"))
        conn.execute(text("CREATE TABLE error_reports (id SERIAL PRIMARY KEY, description TEXT NOT NULL)"))
        conn.execute(text("INSERT INTO answers (content_md) VALUES ('legacy answer')"))
        conn.execute(text("INSERT INTO error_reports (description) VALUES ('legacy report')"))
    yield eng
    eng.dispose()
    with admin_engine.connect() as conn:
        conn.execute(
            text("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = :name"),
            {"name": db_name},
        )
        conn.execute(text(f'DROP DATABASE IF EXISTS "{db_name}"'))
    admin_engine.dispose()


def _columns(eng, table: str) -> set[str]:
    with eng.connect() as conn:
        return set(conn.execute(
            text("SELECT column_name FROM information_schema.columns "
                 "WHERE table_schema = 'public' AND table_name = :table"),
            {"table": table},
        ).scalars())


def test_migration_upgrade_and_downgrade_on_isolated_db(migration_engine):
    eng = migration_engine
    assert "verification_status" not in _columns(eng, "answers")
    assert "category" not in _columns(eng, "error_reports")

    MIGRATION.upgrade(eng)
    MIGRATION.upgrade(eng)  # idempotent
    assert {"verification_status", "verified_at"}.issubset(_columns(eng, "answers"))
    assert "category" in _columns(eng, "error_reports")
    with eng.connect() as conn:
        assert conn.execute(text("SELECT verification_status FROM answers")).scalar() == (
            "ai_generated_unverified"
        )
        assert conn.execute(text("SELECT verified_at FROM answers")).scalar() is None
        assert conn.execute(text("SELECT category FROM error_reports")).scalar() is None
        assert conn.execute(text("SELECT content_md FROM answers")).scalar() == "legacy answer"
        assert conn.execute(text("SELECT description FROM error_reports")).scalar() == "legacy report"

    MIGRATION.downgrade(eng)
    MIGRATION.downgrade(eng)  # idempotent
    assert "verification_status" not in _columns(eng, "answers")
    assert "verified_at" not in _columns(eng, "answers")
    assert "category" not in _columns(eng, "error_reports")
    with eng.connect() as conn:
        assert conn.execute(text("SELECT content_md FROM answers")).scalar() == "legacy answer"
        assert conn.execute(text("SELECT description FROM error_reports")).scalar() == "legacy report"


# ---------------------------------------------------------------------------
# API: answer verification status + admin human verification
# ---------------------------------------------------------------------------

def test_answer_serialization_exposes_verification_status(client, seed, db_session):
    question = db_session.query(Question).first()
    answer = Answer(question_id=question.id, content_md=GOOD_ANSWER, provider="test")
    db_session.add(answer)
    db_session.commit()
    db_session.refresh(answer)
    assert answer.verification_status == "ai_generated_unverified"
    assert answer.verified_at is None

    detail = client.get(f"/api/questions/{question.id}").json()
    assert detail["answer"]["verification_status"] == "ai_generated_unverified"
    assert detail["answer"]["verified_at"] is None

    answer_payload = client.get(f"/api/questions/{question.id}/answer").json()
    assert answer_payload["verification_status"] == "ai_generated_unverified"
    assert answer_payload["verified_at"] is None

    listing = client.get(f"/api/subjects/{seed['subject'].id}/questions").json()
    assert listing["items"][0]["answer"]["verification_status"] == "ai_generated_unverified"


def test_admin_can_mark_human_verified_and_audit(admin_cookie, seed, db_session):
    question = db_session.query(Question).first()
    answer = Answer(question_id=question.id, content_md=GOOD_ANSWER, provider="test")
    db_session.add(answer)
    db_session.commit()
    answer_id = answer.id

    assert admin_cookie.patch(
        f"/api/admin/answers/{answer_id}", json={"verification_status": "bogus"}
    ).status_code == 422

    response = admin_cookie.patch(
        f"/api/admin/answers/{answer_id}",
        json={"verification_status": "human_verified", "change_note": "checked against key"},
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["verification_status"] == "human_verified"
    assert body["verified_at"] is not None
    db_session.expire_all()
    stored = db_session.get(Answer, answer_id)
    assert stored.verification_status == "human_verified"
    assert stored.verified_at is not None
    audit = db_session.query(AdminAuditLog).filter_by(action="answer.update").one()
    assert audit.details["previous_verification_status"] == "ai_generated_unverified"
    assert audit.details["verification_status"] == "human_verified"
    assert audit.details["content_changed"] is False

    # Editing the answer content invalidates the previous human verification.
    edited = admin_cookie.patch(
        f"/api/admin/answers/{answer_id}",
        json={"content_md": GOOD_ANSWER + " Revised sentence.", "change_note": "fix typo"},
    )
    assert edited.status_code == 200
    assert edited.json()["version"] == 1
    db_session.expire_all()
    stored = db_session.get(Answer, answer_id)
    assert stored.verification_status == "ai_generated_unverified"
    assert stored.verified_at is None


def test_answer_edit_requires_admin(user_cookie, seed, db_session):
    question = db_session.query(Question).first()
    answer = Answer(question_id=question.id, content_md=GOOD_ANSWER, provider="test")
    db_session.add(answer)
    db_session.commit()
    assert user_cookie.patch(
        f"/api/admin/answers/{answer.id}", json={"verification_status": "human_verified"}
    ).status_code == 403


# ---------------------------------------------------------------------------
# API: student error-report categories
# ---------------------------------------------------------------------------

CATEGORIES = (
    "incorrect_answer",
    "incorrect_question_number",
    "wrong_marks",
    "wrong_syllabus_module",
    "incomplete_answer",
    "incorrect_diagram",
    "other",
)


def test_error_report_categories_and_admin_filter(user_cookie, admin_cookie, seed, db_session):
    for category in CATEGORIES:
        response = user_cookie.post(
            "/api/error-reports",
            json={"category": category, "description": f"Issue: {category}"},
        )
        assert response.status_code == 200, response.text
        assert response.json()["category"] == category

    # Legacy / uncategorized report is still accepted.
    legacy = user_cookie.post("/api/error-reports", json={"description": "Uncategorised issue"})
    assert legacy.status_code == 200
    assert legacy.json()["category"] is None

    assert db_session.query(ErrorReport).count() == len(CATEGORIES) + 1

    all_reports = admin_cookie.get("/api/admin/error-reports").json()
    assert len(all_reports) == len(CATEGORIES) + 1
    assert {r["category"] for r in all_reports} == set(CATEGORIES) | {None}

    filtered = admin_cookie.get("/api/admin/error-reports?category=wrong_marks").json()
    assert len(filtered) == 1
    assert filtered[0]["category"] == "wrong_marks"
    assert filtered[0]["description"] == "Issue: wrong_marks"


def test_error_report_rejects_invalid_category_and_empty_description(user_cookie, admin_cookie):
    assert user_cookie.post(
        "/api/error-reports",
        json={"category": "not_an_allowed_category", "description": "Bad category"},
    ).status_code == 422
    assert user_cookie.post(
        "/api/error-reports", json={"category": "other", "description": "   "}
    ).status_code == 422
    assert user_cookie.post("/api/error-reports", json={"category": "other"}).status_code == 422
    assert admin_cookie.get("/api/admin/error-reports?category=invalid").status_code == 422
