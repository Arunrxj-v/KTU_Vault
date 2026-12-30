#!/usr/bin/env python3
"""Rebuild the corrupted EET301 December 2021 paper (paper 2622) from the original PDF."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

PROJECT = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep")
for path in (PROJECT, PROJECT / "backend"):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

from sqlalchemy import select  # noqa: E402
from app.db import SessionLocal  # noqa: E402
from app.models import Question  # noqa: E402

PAPER_ID = 2622

# (existing_id or None, question_number, subquestion, section, marks, module, page, text)
ROWS = [
    (44864, "1", None, "Part A", 3, None, 1,
     "What is load factor and what is its importance?"),
    (44865, "2", None, "Part A", 3, None, 1,
     "Explain the functions of the following: (i) Super heater (ii) Economiser (iii) air pre heater."),
    (None, "3", None, "Part A", 3, None, 1,
     "Explain the concept of self GMD and mutual GMD for overhead line."),
    (None, "4", None, "Part A", 3, None, 1,
     "The three conductors of a three phase line are arranged at the corners of a triangle of sides 2m, 2.5m, and 4.5m. Calculate the inductance per km of the line when the conductors are regularly transposed. The diameter of each conductor is 1.24 cm."),
    (44866, "5", None, "Part A", 3, None, 1,
     "What do you mean by Surge Impedance Loading?"),
    (44867, "6", None, "Part A", 3, None, 1,
     "Explain methods to reduce the corona in transmission lines."),
    (44868, "7", None, "Part A", 3, None, 1,
     "Define following terms: (i) Arc voltage (ii) Restriking voltage (iii) recovery voltage."),
    (44869, "8", None, "Part A", 3, None, 1,
     "Differentiate between switching and lightning surges."),
    (44870, "9", None, "Part A", 3, None, 1,
     "Write notes on different types of distribution systems."),
    (44871, "10", None, "Part A", 3, None, 1,
     "What is effect of power factor on the cost of generation?"),
    (None, "11", None, "Part B", 14, 1, 1,
     "a) With a neat schematic diagram explain the working of a nuclear power plant. b) A generating station has a connected load of 23MW and a maximum demand of 20MW, the unit generated being 61.5×10^6 per annum, calculate (a) demand factor (b) average demand (c) load factor."),
    (None, "12", None, "Part B", 14, 1, 1,
     "a) With the help of a block diagram, explain the working of wind energy conversion system. b) Explain the design steps of a ground mounted solar farm."),
    (None, "13", None, "Part B", 14, 2, 2,
     "Derive the expression for capacitance of a three phase transmission line with (i) Symmetrical spacing and (ii) Unsymmetrical spacing."),
    (None, "14", None, "Part B", 14, 2, 2,
     "a) What is meant by transposition of lines? What are its advantages? b) In a three phase transmission line with 132KV at the receiving end, the following are the transmission constants: A=D=0.98∠3°, B=110∠75° Ω, C=0.0005∠88° S. If the load at the receiving end is 50MVA at 0.8 lagging power factor, determine the voltage, current and power factor at the sending end. c) Derive the expression for inductance of a single phase overhead transmission line."),
    (None, "15", None, "Part B", 14, 3, 2,
     "a) What do you mean by sag? Derive the expression for sag when the supports are at same level. b) What are FACTS devices? How are they classified? Explain the working of any one FACTS device with the help of a diagram."),
    (None, "16", None, "Part B", 14, 3, 2,
     "a) A three phase transmission line is being supported by three disc insulators. The potential across top unit and middle unit are 8KV and 11KV respectively. Calculate (i) The ratio of capacitance between pin and earth to the self capacitance of each unit (ii) The line voltage (iii) String efficiency. b) With the help of diagrams, explain what do you mean by intersheath grading."),
    (None, "17", None, "Part B", 14, 4, 2,
     "a) What are the basic requirements of a protective relaying? b) Explain the construction and working of SF6 Circuit breaker."),
    (None, "18", None, "Part B", 14, 4, 2,
     "a) Explain the working of microprocessor based over current relay with the help of block diagram. b) Explain with the help of a diagram, the construction and working of any one type of surge diverter."),
    (44872, "19", "a", "Part B", 7, 5, 2,
     "Derive an expression for the most economical value of power factor which may be attained by a consumer."),
    (44873, "19", "b", "Part B", 7, 5, 2,
     "A single phase distributor 2 kilometres long supplies a load of 120 A at 0.8 p.f. lagging at its far end and a load of 80 A at 0.9 p.f. lagging at its mid-point. Both power factors are referred to the voltage at the far end. The resistance and reactance per km are 0.05 Ω and 0.1 Ω respectively. If the voltage at the far end is maintained at 230 V, calculate: (i) voltage at the sending end (ii) phase angle between voltages at the two ends."),
    (None, "20", "a", "Part B", 6, 5, 3,
     "Write short notes on the following: i. Two-part tariff ii. Three part tariff iii. Power factor tariff."),
    (44874, "20", "b", "Part B", 4, 5, 3,
     "Write short notes on distribution automation system."),
    (44875, "20", "c", "Part B", 4, 5, 3,
     "What do you mean by an aerial bunched cable? Compare its advantages and disadvantages."),
]


def main() -> None:
    backup = []
    now = dt.datetime.now(dt.timezone.utc)
    with SessionLocal() as db:
        existing = {q.id: q for q in db.scalars(select(Question).where(Question.paper_id == PAPER_ID))}
        backup = [
            {c.name: getattr(q, c.name) for c in q.__table__.columns if c.name not in ("created_at",)}
            for q in existing.values()
        ]
        for qid, qno, sub, section, marks, module, page, text in ROWS:
            if qid is not None:
                q = existing.get(qid)
                assert q is not None, qid
            else:
                q = Question(paper_id=PAPER_ID, has_figure=False, question_hash="")
                db.add(q)
            q.question_number = qno
            q.subquestion = sub
            q.section = section
            q.marks = marks
            q.module_number = module
            q.source_page = page
            q.question_text = text
            q.question_hash = hashlib.sha256(re.sub(r"\s+", " ", text).lower().strip().encode()).hexdigest()
            q.verification_status = "verified"
            q.review_flags = []
        db.commit()
    Path("/home/arun/projects/KTU_Supply_Assist/audit/paper-2622-repair-backup.json").write_text(
        json.dumps(backup, indent=2, ensure_ascii=False)
    )
    print(json.dumps({"paper_id": PAPER_ID, "rows": len(ROWS), "backup_questions": len(backup)}, indent=2))


if __name__ == "__main__":
    main()
