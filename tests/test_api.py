"""API integration tests against the isolated test database."""

from app.models import Answer, Bookmark, Question, UserQuestionProgress


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["database"] is True


def test_catalog_requires_scheme(client, seed):
    assert client.get("/api/catalog/branches").status_code == 422
    response = client.get(f"/api/catalog/branches?scheme_id={seed['scheme'].id}")
    assert response.status_code == 200
    assert response.json()[0]["code"] == "cse"


def test_subjects_by_scheme_branch_semester(client, seed):
    response = client.get(
        f"/api/catalog/subjects?scheme_id={seed['scheme'].id}"
        f"&branch_id={seed['branch'].id}&semester=5"
    )
    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["code"] == "CST303"
    assert body[0]["syllabus_available"] is True


def test_unauthenticated_progress_is_rejected(client, seed, db_session):
    question = db_session.query(Question).first()
    response = client.put(f"/api/questions/{question.id}/progress", json={"status": "completed"})
    assert response.status_code == 401


def test_progress_persists(user_cookie, seed, db_session):
    question = db_session.query(Question).first()
    response = user_cookie.put(f"/api/questions/{question.id}/progress",
                               json={"status": "completed"})
    assert response.status_code == 200
    row = db_session.query(UserQuestionProgress).filter_by(question_id=question.id).one()
    assert row.status == "completed"
    # update
    user_cookie.put(f"/api/questions/{question.id}/progress", json={"status": "needs_revision"})
    db_session.expire_all()
    assert db_session.query(UserQuestionProgress).filter_by(question_id=question.id).one().status == "needs_revision"


def test_invalid_progress_status(user_cookie, seed, db_session):
    question = db_session.query(Question).first()
    response = user_cookie.put(f"/api/questions/{question.id}/progress",
                               json={"status": "mastered"})
    assert response.status_code == 422


def test_bookmark_toggle(user_cookie, seed, db_session):
    question = db_session.query(Question).first()
    assert user_cookie.put(f"/api/questions/{question.id}/bookmark").status_code == 200
    assert db_session.query(Bookmark).count() == 1
    assert user_cookie.delete(f"/api/questions/{question.id}/bookmark").status_code == 200
    db_session.expire_all()
    assert db_session.query(Bookmark).count() == 0


def test_question_filtering_and_search(user_cookie, seed):
    sid = seed["subject"].id
    page = user_cookie.get(f"/api/subjects/{sid}/questions?search=CSMA").json()
    assert page["total"] == 2
    module_page = user_cookie.get(f"/api/subjects/{sid}/questions?module=1").json()
    assert module_page["total"] == 2
    marks_page = user_cookie.get(f"/api/subjects/{sid}/questions?marks=3").json()
    assert marks_page["total"] == 2


def test_answer_expansion(client, seed, db_session):
    question = db_session.query(Question).first()
    missing = client.get(f"/api/questions/{question.id}/answer")
    assert missing.status_code == 404
    db_session.add(Answer(question_id=question.id, content_md="# Answer\n\nA protocol is...",
                          provider="test", quality_status="ai_generated"))
    db_session.commit()
    response = client.get(f"/api/questions/{question.id}/answer")
    assert response.status_code == 200
    assert response.json()["is_official"] is False


def test_admin_endpoints_require_admin(user_cookie, seed):
    assert user_cookie.get("/api/admin/stats").status_code == 403
    assert user_cookie.get("/api/admin/coverage").status_code == 403


def test_admin_can_read_stats(admin_cookie, seed):
    response = admin_cookie.get("/api/admin/stats")
    assert response.status_code == 200
    assert response.json()["questions"] == 6


def test_runtime_config_has_no_ai_provider():
    """Answers are pre-generated; the running app must not carry AI provider settings."""
    from app.config import Settings

    fields = set(Settings.model_fields)
    assert not {f for f in fields if f.startswith("ai_") or f == "ai_provider"}


def test_answer_retrieval_needs_no_ai_service(client, seed, db_session):
    """Stored answers are served from the database alone (no AI endpoint configured)."""
    question = db_session.query(Question).first()
    db_session.add(Answer(question_id=question.id, content_md="# Stored answer\n\nFrom DB only.",
                          provider="opencode", quality_status="ai_generated"))
    db_session.commit()
    response = client.get(f"/api/questions/{question.id}/answer")
    assert response.status_code == 200
    assert "From DB only" in response.json()["content_md"]


def test_onboarding_saves_profile(user_cookie, seed):
    response = user_cookie.put(
        f"/api/me/onboarding?scheme_id={seed['scheme'].id}&branch_id={seed['branch'].id}&semester=5"
    )
    assert response.status_code == 200
    me = user_cookie.get("/api/auth/me").json()
    assert me["onboarding_completed"] is True


def test_dashboard_progress_math(user_cookie, seed, db_session):
    user_cookie.put(
        f"/api/me/onboarding?scheme_id={seed['scheme'].id}&branch_id={seed['branch'].id}&semester=5"
    )
    user_cookie.put("/api/me/subjects", json={"subject_ids": [seed["subject"].id]})
    questions = db_session.query(Question).all()
    for q in questions[:3]:
        user_cookie.put(f"/api/questions/{q.id}/progress", json={"status": "completed"})
    dashboard = user_cookie.get("/api/me/dashboard").json()
    assert dashboard["overall"]["total_unique"] == 6
    assert dashboard["overall"]["completed_unique"] == 3
    assert dashboard["overall"]["percentage"] == 50.0


def test_dashboard_handles_empty_dataset(user_cookie, seed):
    user_cookie.put(
        f"/api/me/onboarding?scheme_id={seed['scheme'].id}&branch_id={seed['branch'].id}&semester=5"
    )
    dashboard = user_cookie.get("/api/me/dashboard").json()
    assert dashboard["overall"]["percentage"] == 0.0
    assert dashboard["overall"]["total_unique"] == 0


def test_prediction_and_mock_flow(admin_cookie, user_cookie, seed, db_session):
    from ingestion.analysis import analyze_all
    from ingestion.prediction import generate_all

    analyze_all(db_session)
    generate_all(db_session)
    predicted = user_cookie.get(f"/api/subjects/{seed['subject'].id}/predicted-papers").json()
    assert predicted
    assert predicted[0]["is_official"] is False
    assert "not official KTU question papers" in predicted[0]["disclaimer"]

    created = user_cookie.post("/api/mock-exams",
                               json={"predicted_paper_id": predicted[0]["id"]})
    assert created.status_code == 200, created.text
    mock_id = created.json()["id"]
    detail = user_cookie.get(f"/api/mock-exams/{mock_id}").json()
    attempt = detail["attempts"][0]
    save = user_cookie.put(
        f"/api/mock-exams/{mock_id}/attempts/{attempt['id']}",
        json={"answer_text": "A reasonably long practice answer " * 10, "marked_for_review": True},
    )
    assert save.status_code == 200
    submitted = user_cookie.post(f"/api/mock-exams/{mock_id}/submit")
    assert submitted.status_code == 200
    assert submitted.json()["is_official"] is False
