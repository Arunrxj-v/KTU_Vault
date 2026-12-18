"""Map the OpenClaw archive into the registry and audit coverage.

Walks data/raw/archive/<branch>/s<semester>/<subject_code>/*.pdf and ensures each
subject has a curriculum mapping to that branch + semester. Idempotent.

Usage: python scripts/map_archive.py [--apply]
"""

import re
import sys
from collections import defaultdict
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
    ExaminationPaper,
    Semester,
    SourceDocument,
    Subject,
)

ARCHIVE = PROJECT_ROOT / "data" / "raw" / "archive"
BRANCH_ALIASES = {
    "cse": ["cse"],
    "cse-cyber-security": ["cse-cyber-security", "csec", "cse", "cy"],
    "ece": ["ece"],
    "ce": ["ce", "cve"],
    "ai-ds": ["ai-ds", "aid", "ai"],
    "me": ["me", "mec"],
}


def main() -> None:
    apply = "--apply" in sys.argv
    with SessionLocal() as db:
        branches = {b.code.lower(): b for b in db.scalars(select(Branch))}
        semesters = {s.number: s for s in db.scalars(select(Semester))}
        subjects = {s.code: s for s in db.scalars(select(Subject))}
        print("branches in registry:", sorted(branches))

        archive_subjects: dict[tuple[str, int], set[str]] = defaultdict(set)
        pdf_count = 0
        for pdf in ARCHIVE.rglob("*.pdf"):
            parts = pdf.relative_to(ARCHIVE).parts
            if len(parts) < 4:
                continue
            branch_key, sem_key, subject_key = parts[0], parts[1], parts[2]
            m = re.match(r"s(\d)", sem_key, re.I)
            if not m:
                continue
            archive_subjects[(branch_key, int(m.group(1)))].add(subject_key.upper())
            pdf_count += 1
        print("archive pdfs:", pdf_count,
              "| branch-semester groups:", len(archive_subjects))

        added = skipped_branch = skipped_subject = 0
        for (branch_key, semester_number), codes in sorted(archive_subjects.items()):
            branch = None
            for alias in BRANCH_ALIASES.get(branch_key, [branch_key]):
                if alias in branches:
                    branch = branches[alias]
                    break
            if branch is None:
                skipped_branch += 1
                continue
            semester = semesters.get(semester_number)
            if semester is None:
                continue
            for code in codes:
                subject = subjects.get(code)
                if subject is None:
                    skipped_subject += 1
                    continue
                exists = db.scalar(select(CurriculumMapping).where(
                    CurriculumMapping.subject_id == subject.id,
                    CurriculumMapping.branch_id == branch.id,
                    CurriculumMapping.semester_id == semester.id))
                if exists is None:
                    added += 1
                    if apply:
                        db.add(CurriculumMapping(
                            subject_id=subject.id, branch_id=branch.id,
                            semester_id=semester.id))
        if apply:
            db.commit()
        print(f"{'added' if apply else 'would add'} mappings: {added} "
              f"| unknown branch groups: {skipped_branch} "
              f"| archive subjects not registered: {skipped_subject}")

        if apply:
            docs = db.scalar(select(SourceDocument).where(
                SourceDocument.file_path.like("%raw/archive/%")))
            print("archive documents recorded:", docs)


if __name__ == "__main__":
    main()
