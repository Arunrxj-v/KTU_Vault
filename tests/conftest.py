"""Test fixtures: an isolated PostgreSQL test database plus a minimal KTU dataset."""

import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine, text  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402

from app.config import get_settings  # noqa: E402
from app.db import Base, get_db  # noqa: E402
import app.models  # noqa: E402,F401
from app.main import app as fastapi_app  # noqa: E402
from app.models import (  # noqa: E402
    Branch, CurriculumMapping, ExaminationPaper, Question, Scheme, SchemeBranch,
    Semester, SourceDocument, Subject, Syllabus, Module,
)

TEST_DB = "supplyprep_test"


@pytest.fixture(scope="session")
def engine():
    settings = get_settings()
    admin_url = settings.database_url.rsplit("/", 1)[0] + "/postgres"
    admin_engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")
    with admin_engine.connect() as conn:
        exists = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = :name"), {"name": TEST_DB}
        ).scalar()
        if not exists:
            conn.execute(text(f'CREATE DATABASE "{TEST_DB}"'))
    admin_engine.dispose()
    test_url = settings.database_url.rsplit("/", 1)[0] + "/" + TEST_DB
    eng = create_engine(test_url)
    Base.metadata.drop_all(eng)
    Base.metadata.create_all(eng)
    yield eng
    Base.metadata.drop_all(eng)
    eng.dispose()


@pytest.fixture()
def db_session(engine):
    Session = sessionmaker(bind=engine, expire_on_commit=False)
    session = Session()
    yield session
    session.rollback()
    # clean all tables between tests
    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(text(f'TRUNCATE TABLE "{table.name}" RESTART IDENTITY CASCADE'))
    session.close()


@pytest.fixture()
def client(db_session):
    settings = get_settings()
    previous_dev_auth = settings.dev_auth_enabled
    settings.dev_auth_enabled = True

    def override():
        yield db_session

    fastapi_app.dependency_overrides[get_db] = override
    try:
        with TestClient(fastapi_app) as c:
            yield c
    finally:
        settings.dev_auth_enabled = previous_dev_auth
        fastapi_app.dependency_overrides.clear()


@pytest.fixture()
def seed(db_session):
    scheme = Scheme(code="2019", name="KTU 2019 Scheme", description="test")
    db_session.add(scheme)
    db_session.flush()
    branch = Branch(code="cse", name="Computer Science and Engineering",
                    verification_status="verified")
    db_session.add(branch)
    db_session.flush()
    db_session.add(SchemeBranch(scheme_id=scheme.id, branch_id=branch.id))
    sem5 = Semester(number=5)
    db_session.add(sem5)
    db_session.flush()
    subject = Subject(scheme_id=scheme.id, code="CST303", name="Computer Networks", credits=4)
    db_session.add(subject)
    db_session.flush()
    db_session.add(CurriculumMapping(subject_id=subject.id, branch_id=branch.id,
                                     semester_id=sem5.id))
    syllabus = Syllabus(subject_id=subject.id, verification_status="verified_mirror")
    db_session.add(syllabus)
    db_session.flush()
    db_session.add(Module(syllabus_id=syllabus.id, number=1, title="Physical Layer",
                          content="Transmission media, line coding, multiplexing."))
    doc = SourceDocument(url="https://example.org/paper.pdf", source_organization="Test",
                         file_path="data/raw/test.pdf", checksum_sha256="a" * 64,
                         document_type="question_paper", scheme_id=scheme.id,
                         subject_id=subject.id, exam_year=2025, exam_month="May",
                         exam_type="Supplementary", verification_status="parsed")
    db_session.add(doc)
    db_session.flush()
    paper = ExaminationPaper(subject_id=subject.id, source_document_id=doc.id,
                             exam_year=2025, exam_month="May", exam_type="Supplementary",
                             duration_minutes=180, max_marks=100, verification_status="parsed")
    db_session.add(paper)
    db_session.flush()
    texts = [
        ("Part A", "1", None, "Define a protocol.", 3, None),
        ("Part A", "2", None, "Explain the OSI reference model layers.", 3, None),
        ("Part B", "11", "a", "Explain CSMA/CD with a diagram.", 7, 1),
        ("Part B", "11", "b", "Compare IPv4 and IPv6 headers.", 7, 1),
        ("Part B", "12", "a", "Explain CSMA/CD with a diagram.", 7, 2),
        ("Part B", "12", "b", "Describe sliding window protocol.", 7, 2),
    ]
    for section, number, subq, text, marks, module in texts:
        db_session.add(Question(
            paper_id=paper.id, section=section, question_number=number, subquestion=subq,
            question_text=text, marks=marks, module_number=module,
            question_type="theory", question_hash=f"{number}{subq or ''}" * 8,
            verification_status="auto_extracted",
        ))
    db_session.commit()
    return {"scheme": scheme, "branch": branch, "subject": subject, "paper": paper,
            "semester": sem5}


@pytest.fixture()
def user_cookie(client):
    response = client.post("/api/auth/dev-login",
                           json={"email": "student@example.com", "name": "Student"})
    assert response.status_code == 200, response.text
    return client


@pytest.fixture()
def admin_cookie(client, db_session):
    response = client.post("/api/auth/dev-login",
                           json={"email": "admin@example.com", "name": "Admin"})
    assert response.status_code == 200, response.text
    from app.models import User

    user = db_session.query(User).filter_by(email="admin@example.com").one()
    user.role = "admin"
    db_session.commit()
    return client
