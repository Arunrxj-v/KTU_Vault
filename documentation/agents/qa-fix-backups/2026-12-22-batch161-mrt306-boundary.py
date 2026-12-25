#!/usr/bin/env python3
"""Reversible question-text boundary repair (QA fix batch 161).

Paper 1615 MRT306, printed page 2: the lead-in of printed 18 a)
("Explain the use of truth tables and Karnaugh maps in designing control logic for")
was stored at the end of row 26120 (printed Q17 a)+b) instead of at the start of
row 26121 (printed Q18). Move the 76-char fragment back to 26121 and recompute
both question hashes. No answer is touched.

Backup: documentation/agents/qa-fix-backups/2026-12-22-batch161-mrt306-boundary.json
Rollback: restore both question_text/question_hash values from the backup JSON.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-22-batch161-mrt306-boundary.json"

Q_PREV = 26120
Q_NEXT = 26121
FRAGMENT = "Explain the use of truth tables and Karnaugh maps in designing control logic for"


def psql(sql: str, tuples_only=True) -> str:
    cmd = ["podman", "exec", "-i", CONT, "psql", "-U", "supplyprep", "-d", "supplyprep",
           "-v", "ON_ERROR_STOP=1", "-X", "-q"]
    if tuples_only:
        cmd += ["-t", "-A"]
    p = subprocess.run(cmd, input=sql, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"psql failed:\n{p.stderr}\nSQL:\n{sql[:3000]}")
    return p.stdout


def q(text):
    return "$q$" + text + "$q$"


out = psql(
    "SELECT json_agg(row_to_json(t)) FROM (SELECT id, question_text, question_hash,"
    f" marks, question_number FROM questions WHERE id IN ({Q_PREV},{Q_NEXT})) t;"
).strip()
rows = {r["id"]: r for r in json.loads(out)}
prev, nxt = rows[Q_PREV], rows[Q_NEXT]

prev_text = prev["question_text"].rstrip()
if not prev_text.endswith(FRAGMENT):
    raise SystemExit(f"row {Q_PREV} does not end with the expected fragment: ...{prev_text[-100:]!r}")
if not nxt["question_text"].startswith("fluid power systems."):
    raise SystemExit(f"row {Q_NEXT} does not start with 'fluid power systems.': {nxt['question_text'][:80]!r}")

new_prev = prev_text[: -len(FRAGMENT)].rstrip()
new_next = FRAGMENT + " " + nxt["question_text"].lstrip()

backup = {"batch": 161, "date": "2026-12-22", "boundary_repair": {
    "prev": prev, "next": nxt, "new_prev_text": new_prev, "new_next_text": new_next}}
open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1))

sql = f"""
BEGIN;
UPDATE questions SET question_text = {q(new_prev)}, question_hash = {q(question_hash(new_prev))} WHERE id = {Q_PREV};
UPDATE questions SET question_text = {q(new_next)}, question_hash = {q(question_hash(new_next))} WHERE id = {Q_NEXT};
COMMIT;
"""
open("/tmp/qa-fix-batch161-mrt306-boundary.sql", "w").write(sql)
psql(sql, tuples_only=False)

check = psql(
    "SELECT id, question_hash, question_text FROM questions"
    f" WHERE id IN ({Q_PREV},{Q_NEXT}) ORDER BY id;"
)
for line in check.splitlines():
    qid, stored, text = line.split("|", 2)
    print(qid, "hash_ok:", stored == question_hash(text), "len:", len(text), "start:", text[:60])
