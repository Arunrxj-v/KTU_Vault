from datetime import UTC, datetime

from sqlalchemy import select

from app.config import get_settings
from app.models import Answer, ExaminationPaper, Question, SourceDocument, Subject
from app.routers.auth import safe_return_path
from app.services.publication import subject_path


def approve_fixture(db):
    paper = db.scalar(select(ExaminationPaper))
    document = db.get(SourceDocument, paper.source_document_id)
    document.usage_status = "public_approved"
    document.verification_status = "verified"
    paper.verification_status = "verified"
    for question in paper.questions:
        question.verification_status = "verified"
        question.source_page = 1
        question.review_flags = []
    question = paper.questions[0]
    db.add(Answer(question_id=question.id, provider="fixture",
                  content_md="A protocol defines the rules for message exchange between peers.",
                  verification_status="human_verified", review_status="approved",
                  verified_at=datetime.now(UTC)))
    db.commit()
    return paper, question


def test_publication_rechecks_rights_and_segmentation(client, db_session, seed):
    assert client.get("/api/public/home").json()["papers"] == 0
    paper, question = approve_fixture(db_session)
    subject = db_session.get(Subject, paper.subject_id)
    path = subject_path(subject)
    data = client.get("/api/public/page", params={"path": path}).json()
    assert data["path"] == path and "1 verified answers" in data["facts"]
    assert client.get("/api/public/search", params={"q": "cse may 2025 s5"}).json()["total"] == 1

    paths = client.get("/api/public/sitemap", params={"subject_id": subject.id}).json()["paths"]
    paper_url = next(p for p in paths if "/papers/" in p)
    question_url = next(p for p in paths if "/questions/" in p)
    response = client.get("/api/public/page", params={"path": paper_url})
    assert response.status_code == 200
    assert len(response.json()["blocks"]) == 6
    assert response.json()["source_url"] is None
    assert "rules for message exchange" in client.get(
        "/api/public/page", params={"path": question_url}
    ).json()["blocks"][1]["markdown"]
    assert client.get("/api/public/page", params={"path": path.replace("computer-networks", "old-name")}).json()["path"] == path
    assert client.get("/api/public/page", params={"path": path.replace("/2019/", "/2024/")}).status_code == 404

    question.review_flags = ["continuation_fragment"]
    db_session.commit()
    assert client.get("/api/public/page", params={"path": paper_url}).status_code == 404
    assert client.get("/api/public/sitemap", params={"subject_id": subject.id}).status_code == 404


def test_public_legacy_boundary_and_admin(client, seed):
    settings = get_settings()
    previous = settings.restrict_legacy_content
    settings.restrict_legacy_content = True
    try:
        assert client.get("/api/public/home").status_code == 200
        for path in ("/api/subjects/1", "/api/questions/1", "/api/papers/1/pdf",
                     "/api/notes/1/file", "/figures/private.png", "/api/admin/seo", "/api/auth/me"):
            response = client.get(path)
            assert response.status_code == 401
            assert response.headers["Cache-Control"] == "private, no-store"
        assert client.post("/api/auth/dev-login", json={"email": "student@example.org"}).status_code == 200
        assert client.get("/api/subjects/1").status_code == 200
        assert client.get("/api/admin/seo").status_code == 403
    finally:
        settings.restrict_legacy_content = previous


def test_oauth_return_path_stays_local():
    assert safe_return_path("/ktu/2019?foo=bar") == "/ktu/2019?foo=bar"
    for value in ("//external.example", "/%2fexternal.example", "/%5cexternal.example",
                  "/%0aexternal", "https://external.example", "/api/admin/seo"):
        assert safe_return_path(value) == "/dashboard?login=1"


def test_cross_scheme_identity_and_duplicate_number_gate(client, db_session, seed):
    from app.models import Scheme

    first, _ = approve_fixture(db_session)
    original = db_session.get(Subject, first.subject_id)
    scheme = Scheme(code="2024", name="2024 Scheme")
    db_session.add(scheme)
    db_session.flush()
    other = Subject(scheme_id=scheme.id, code=original.code, name=original.name)
    db_session.add(other)
    db_session.flush()
    doc = SourceDocument(url="https://example.org/other.pdf", source_organization="Fixture office",
                         file_path="unused", checksum_sha256="b" * 64, document_type="question_paper",
                         subject_id=other.id, scheme_id=scheme.id, usage_status="public_approved",
                         verification_status="verified")
    db_session.add(doc)
    db_session.flush()
    paper = ExaminationPaper(subject_id=other.id, source_document_id=doc.id, exam_year=2025,
                             exam_month="May", exam_type="Regular", verification_status="verified")
    db_session.add(paper)
    db_session.flush()
    question = Question(paper_id=paper.id, question_number="1", question_text="Define a network protocol.",
                        marks=3, source_page=1, verification_status="verified", question_hash="1" * 64)
    db_session.add(question)
    db_session.commit()
    assert subject_path(original) != subject_path(other)
    assert client.get("/api/public/home").json()["subjects"] == 2
    db_session.add(Question(paper_id=paper.id, question_number="1", question_text="A duplicated number with separate text.",
                            marks=3, source_page=1, verification_status="verified", question_hash="2" * 64))
    db_session.commit()
    assert client.get("/api/public/home").json()["subjects"] == 1
    assert client.get("/api/public/page", params={"path": subject_path(other)}).status_code == 404


def test_rights_admin_is_idempotent_and_withdrawal_is_immediate(client, db_session, seed):
    settings = get_settings()
    previous = settings.admin_emails
    settings.admin_emails = "editor@example.org"
    try:
        paper, _ = approve_fixture(db_session)
        endpoint = f"/api/admin/seo/documents/{paper.source_document_id}/rights"
        decision = {"publish": False, "evidence": "Fixture licence withdrawn by owner"}
        assert client.put(endpoint, json=decision).status_code == 401
        assert client.post("/api/auth/dev-login", json={"email": "editor@example.org"}).status_code == 200
        assert client.put(endpoint, json=decision).status_code == 200
        assert client.put(endpoint, json=decision).status_code == 200
        assert client.get("/api/public/home").json()["papers"] == 0
        response = client.get("/api/admin/seo")
        assert response.status_code == 200
        assert len(response.json()["history"]) == 1
    finally:
        settings.admin_emails = previous
