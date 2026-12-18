"""Register the official 2019 CSE curriculum (S1-S8) in the database.

Source: KTU 2019 B.Tech CSE curriculum, mirrored at
https://www.thejusengg.com/ckfinder/userfiles/files/KTU%20Curriculam%202019.pdf

Only adds missing subjects and curriculum mappings; existing verified rows keep their
syllabus data and are never overwritten.
"""

import re
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Branch,
    CurriculumMapping,
    Scheme,
    SchemeBranch,
    Semester,
    Subject,
)
from ingestion.full_curriculum_parser import parse_curriculum  # noqa: E402

PDF = PROJECT_ROOT / "data" / "syllabi" / "2019" / "ktu-2019-btech-curriculum-all-branches.pdf"
SOURCE_URL = "https://www.thejusengg.com/ckfinder/userfiles/files/KTU%20Curriculam%202019.pdf"


def clean_name(name: str) -> str:
    name = re.sub(r"\s+\d\s*-\s*\d\s*-\s*\d.*$", "", name)      # cut at L-T-P
    name = re.sub(r"\s+\d+\s+--.*$", "", name)                   # cut at hours/credits
    name = re.sub(r"\b[A-Z]{2,3}\s?\d{3}\b.*$", "", name)        # cut at next code
    name = re.sub(r"\b((?:[A-Z]\s)+[A-Z])\b",
                  lambda m: m.group(1).replace(" ", ""), name)   # join spaced letters
    name = re.sub(r"^(?:\s*i+\s+)+", "", name)                   # elective markers
    name = re.sub(r"\s+", " ", name).strip(" -")
    return name.title() if name.isupper() else name


def main() -> None:
    courses = parse_curriculum(PDF)
    stats = {"courses": len(courses), "new_subjects": 0, "new_mappings": 0,
             "skipped_short_name": 0}
    with SessionLocal() as db:
        scheme = db.scalar(select(Scheme).where(Scheme.code == "2019"))
        branch = db.scalar(select(Branch).where(Branch.code == "cse"))
        if scheme is None or branch is None:
            raise SystemExit("seed schemes/branches first")
        if db.scalar(select(SchemeBranch).where(
                SchemeBranch.scheme_id == scheme.id, SchemeBranch.branch_id == branch.id)) is None:
            db.add(SchemeBranch(scheme_id=scheme.id, branch_id=branch.id))
        semesters = {s.number: s for s in db.scalars(select(Semester))}
        for course in courses:
            name = clean_name(course.name)
            if len(name) < 3:
                stats["skipped_short_name"] += 1
                continue
            subject = db.scalar(select(Subject).where(
                Subject.scheme_id == scheme.id, Subject.code == course.code))
            if subject is None:
                subject = Subject(
                    scheme_id=scheme.id, code=course.code, name=name,
                    credits=course.credits,
                    subject_type="lab" if course.is_lab else "theory",
                )
                db.add(subject)
                db.flush()
                stats["new_subjects"] += 1
            elif subject.credits is None and course.credits is not None:
                subject.credits = course.credits
            mapping = db.scalar(select(CurriculumMapping).where(
                CurriculumMapping.subject_id == subject.id,
                CurriculumMapping.branch_id == branch.id,
                CurriculumMapping.semester_id == semesters[course.semester].id))
            if mapping is None:
                db.add(CurriculumMapping(
                    subject_id=subject.id, branch_id=branch.id,
                    semester_id=semesters[course.semester].id))
                stats["new_mappings"] += 1
        db.commit()
    print(stats)


if __name__ == "__main__":
    main()
