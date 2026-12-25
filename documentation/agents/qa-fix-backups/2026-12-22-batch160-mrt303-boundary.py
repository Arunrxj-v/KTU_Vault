"""Batch 160: repair the Q13/Q14 text boundary between rows 26051 and 26052 (MRT303, paper 1611).

Printed 13 a)+b) ends with "...state of plane stress"; the lead-in of printed Q14
("A steel rod of 20 mm diameter passes centrally through a copper tube of") was
stored at the end of row 26051, while the rest of Q14 is row 26052. Row 26051's
answer covers only Q13; row 26052 has its own Q14 answer. Move the fragment,
recompute both question hashes. Reversible from the JSON backup written alongside.
"""

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from app.db import SessionLocal
from app.models import Question
from ingestion.paper_loader import question_hash

BACKUP = Path(__file__).with_suffix(".json")
FRAGMENT = "A steel rod of 20 mm diameter passes centrally through a copper tube of"

with SessionLocal() as db:
    qa = db.get(Question, 26051)
    qb = db.get(Question, 26052)
    backup = {
        "26051": {"question_text": qa.question_text, "question_hash": qa.question_hash},
        "26052": {"question_text": qb.question_text, "question_hash": qb.question_hash},
    }
    if not qa.question_text.rstrip().endswith(FRAGMENT):
        raise SystemExit("row 26051 does not end with the expected Q14 lead-in; aborting")
    if BACKUP.exists():
        raise SystemExit(f"backup {BACKUP} already exists; aborting")
    BACKUP.write_text(json.dumps(backup, indent=2, ensure_ascii=False))

    qa.question_text = qa.question_text.rstrip()[: -len(FRAGMENT)].rstrip()
    qb.question_text = FRAGMENT + " " + qb.question_text.lstrip()
    qa.question_hash = question_hash(qa.question_text)
    qb.question_hash = question_hash(qb.question_text)
    db.commit()
    print("26051:", repr(qa.question_text[-90:]))
    print("26052:", repr(qb.question_text[:120]))
    print("hashes:", qa.question_hash[:12], qb.question_hash[:12])
