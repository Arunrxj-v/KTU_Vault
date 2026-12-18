"""Load parsed academic data into PostgreSQL.

Idempotent: re-running updates existing rows instead of duplicating papers, subjects
or syllabus modules. Raw documents are never modified here.
"""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
BACKEND = PROJECT_ROOT / "backend"
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

from sqlalchemy import select  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Branch,
    CurriculumMapping,
    ExaminationPaper,
    Module,
    Scheme,
    SchemeBranch,
    Semester,
    SourceDocument,
    Subject,
    Syllabus,
)
from ingestion.downloader import load_manifest  # noqa: E402
from ingestion.syllabus_parser import parse_curriculum_pdf  # noqa: E402

PROCESSED = PROJECT_ROOT / "data" / "processed"
SYLLABUS_PDF = PROJECT_ROOT / "data" / "syllabi" / "2019" / "cse-s5-s6-syllabus.pdf"

SCHEME_SEEDS = [
    {
        "code": "2016",
        "name": "KTU 2016 Scheme",
        "official_name": "Pre-2019 KTU B.Tech regulations (2016 admission cohort)",
        "description": (
            "Older KTU B.Tech regulation set used by students admitted before the 2019 scheme. "
            "Curriculum documents are ingested only when a verified public source is available."
        ),
        "source_url": "https://ktu.edu.in/",
        "verification_status": "partially_verified",
    },
    {
        "code": "2019",
        "name": "KTU 2019 Scheme",
        "official_name": "KTU B.Tech Curriculum 2019",
        "description": "KTU B.Tech curriculum introduced in 2019.",
        "source_url": "https://ktu.edu.in/",
        "verification_status": "verified",
    },
    {
        "code": "2024",
        "name": "KTU 2024 Scheme",
        "official_name": "KTU B.Tech Curriculum 2024",
        "description": "KTU B.Tech curriculum introduced in 2024.",
        "source_url": "https://ktu.edu.in/",
        "verification_status": "partially_verified",
    },
]


def ensure_schemes(db: Session) -> dict[str, Scheme]:
    out = {}
    for seed in SCHEME_SEEDS:
        scheme = db.scalar(select(Scheme).where(Scheme.code == seed["code"]))
        if scheme is None:
            scheme = Scheme(**seed)
            db.add(scheme)
            db.flush()
        out[seed["code"]] = scheme
    db.commit()
    return out


def ensure_semesters(db: Session) -> dict[int, Semester]:
    out = {}
    for number in range(1, 9):
        sem = db.scalar(select(Semester).where(Semester.number == number))
        if sem is None:
            sem = Semester(number=number)
            db.add(sem)
            db.flush()
        out[number] = sem
    db.commit()
    return out


def ensure_branch(db: Session, code: str, name: str, *, source_url: str,
                  status: str = "verified") -> Branch:
    branch = db.scalar(select(Branch).where(Branch.code == code))
    if branch is None:
        branch = Branch(code=code, name=name, short_name=code.upper().replace("E", ""),
                        source_url=source_url, verification_status=status)
        db.add(branch)
        db.flush()
    return branch


def link_scheme_branch(db: Session, scheme: Scheme, branch: Branch) -> None:
    exists = db.scalar(
        select(SchemeBranch).where(
            SchemeBranch.scheme_id == scheme.id, SchemeBranch.branch_id == branch.id
        )
    )
    if exists is None:
        db.add(SchemeBranch(scheme_id=scheme.id, branch_id=branch.id))
        db.commit()


def ingest_syllabus(db: Session) -> dict:
    schemes = ensure_schemes(db)
    semesters = ensure_semesters(db)
    scheme = schemes["2019"]
    branch = ensure_branch(
        db, "cse", "Computer Science and Engineering",
        source_url="https://www.riet.net.in/2024/S5S6%20KTU%202019%20SCHEME.pdf",
    )
    link_scheme_branch(db, scheme, branch)

    manifest = load_manifest()
    syllabus_doc = next(
        (d for d in manifest["documents"]
         if d["document_type"] == "syllabus" and d["file_path"].endswith(".pdf")),
        None,
    )
    source_document_id = None
    if syllabus_doc:
        sd = db.scalar(
            select(SourceDocument).where(
                SourceDocument.checksum_sha256 == syllabus_doc["checksum_sha256"]
            )
        )
        if sd is None:
            sd = SourceDocument(
                url=syllabus_doc["url"],
                source_organization=syllabus_doc["source_organization"],
                downloaded_at=None,
                file_path=syllabus_doc["file_path"],
                mime_type=syllabus_doc["mime_type"],
                checksum_sha256=syllabus_doc["checksum_sha256"],
                size_bytes=syllabus_doc["size_bytes"],
                scheme_id=scheme.id,
                document_type="syllabus",
                verification_status="verified_mirror",
                usage_status="academic_reference",
                redistribution_status="unknown",
                notes="Official KTU 2019 CSE curriculum mirrored by an affiliated college.",
            )
            db.add(sd)
            db.flush()
        source_document_id = sd.id
    db.commit()

    parsed = parse_curriculum_pdf(SYLLABUS_PDF)

    stats = {"subjects": 0, "syllabi": 0, "modules": 0}
    for item in parsed:
        code = item.code.replace(" ", "")
        subject = db.scalar(
            select(Subject).where(Subject.scheme_id == scheme.id, Subject.code == code)
        )
        semester_number = 5 if item.page < 147 else 6
        if subject is None:
            subject = Subject(
                scheme_id=scheme.id,
                code=code,
                name=item.name.title() if item.name.isupper() else item.name,
                credits=item.credits,
                category=None,
                subject_type="lab" if "LAB" in item.name or "PROJECT" in item.name else "theory",
            )
            db.add(subject)
            db.flush()
            stats["subjects"] += 1
        mapping = db.scalar(
            select(CurriculumMapping).where(
                CurriculumMapping.subject_id == subject.id,
                CurriculumMapping.branch_id == branch.id,
                CurriculumMapping.semester_id == semesters[semester_number].id,
            )
        )
        if mapping is None:
            db.add(CurriculumMapping(
                subject_id=subject.id, branch_id=branch.id,
                semester_id=semesters[semester_number].id,
            ))
        syllabus = db.scalar(select(Syllabus).where(Syllabus.subject_id == subject.id))
        if syllabus is None:
            syllabus = Syllabus(subject_id=subject.id,
                                source_document_id=source_document_id,
                                official_url=(syllabus_doc or {}).get("url"),
                                verification_status="verified_mirror")
            db.add(syllabus)
            db.flush()
            stats["syllabi"] += 1
        syllabus.credits = item.credits
        syllabus.course_objectives = item.preamble or None
        syllabus.course_outcomes = item.course_outcomes or None
        syllabus.prerequisites = item.prerequisite or None
        syllabus.assessment_pattern = item.assessment_pattern or None
        syllabus.exam_pattern = item.exam_pattern or None
        syllabus.textbooks = item.textbooks or None
        syllabus.reference_books = item.reference_books or None
        existing_modules = {m.number for m in syllabus.modules}
        for mod in item.modules:
            if mod.number in existing_modules:
                continue
            db.add(Module(syllabus_id=syllabus.id, number=mod.number,
                          title=mod.title or None, content=mod.content))
            stats["modules"] += 1
        db.commit()
    return stats


if __name__ == "__main__":
    with SessionLocal() as session:
        print(json.dumps(ingest_syllabus(session), indent=2))
