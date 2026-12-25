#!/usr/bin/env python3
"""Reversible split of one collapsed row (QA fix batch 196).

- RAT302 paper 1667 p1-p2: row 27221 (answer 25194, stored number 11, no
  marks) merges printed 11 a) (impact-loaded rectangular bar, 4 marks) and
  11 b) (fatigue-loaded transmission shaft, 10 marks).
  Keep 11 a) in 27221; create a row for printed 11 b) and move its answer
  section there.

The combined answer is split at its "### (b) Shaft under fluctuating bending
and torsion" heading; the combined original is preserved as answer_versions
v1. The new row keeps the printed number 11 b) and 10 marks.

Backup JSON is written next to this script before any SQL is applied.
Rollback: restore the original question row and answer from the backup JSON,
delete the created question row (answers cascade), delete answer_versions rows.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch196-split-27221.json"

FULL_TEXT = ("A rectangular bar 200 mm long is subjected to an impact load of 2 KN that falls "
             "from a height of 20 mm. Determine the dimensions of the bar if the allowable "
             "stress is 125 MPa. Assume the thickness as twice the width. Take E = 200 GPa. "
             "A transmission shaft carries a pulley midway between two bearings. The bending "
             "moment at the pulley varies from 200 Nm to 600 Nm, as the torsional moment of "
             "the shaft varies from 70 N-m to 200 N-m. The frequencies of variation of bending "
             "and torsional moments are equal to the shaft speed. The shaft is made of steel Fe "
             "400 (ou = 540 MPa, oyt = 400 MPa). The corrected endurance strength of the shaft "
             "is 200 MPa. Determine the diameter of the shaft using a factor of safety of 2.")
SPLIT_AT = "A transmission shaft"
Q1_TEXT = FULL_TEXT.split(SPLIT_AT)[0].strip()
Q2_TEXT = SPLIT_AT + FULL_TEXT.split(SPLIT_AT, 1)[1]

SPEC = {
    "qid": 27221, "ans": 25194,
    "keep": {"num": "11", "sub": "a", "marks": 4, "text": Q1_TEXT,
             "marker": "## Impact-loaded Bar and Fatigue-loaded Shaft"},
    "new": [
        {"num": "11", "sub": "b", "marks": 10, "text": Q2_TEXT,
         "marker": "### (b) Shaft under fluctuating bending and torsion"},
    ],
}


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


def fetch(qid):
    sql = (
        "SELECT json_agg(row_to_json(t)) FROM ("
        "SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion, q.choice_group,"
        " q.question_text, q.marks, q.module_number, q.topic, q.question_type, q.has_figure,"
        " q.source_page, q.verification_status, q.review_flags, q.question_hash,"
        " q.semantic_cluster_id, q.created_at,"
        " a.id AS answer_id, a.content_md, a.provider, a.model, a.prompt_version,"
        " a.quality_status, a.review_status, a.references, a.generation_ms, a.generated_at"
        " FROM questions q LEFT JOIN answers a ON a.question_id = q.id"
        f" WHERE q.id = {qid} ORDER BY a.id) t;"
    )
    out = psql(sql).strip()
    return json.loads(out) if out else []


def line_offset(text, marker):
    pos = 0
    for line in text.splitlines(keepends=True):
        if line.strip() == marker:
            return pos
        pos += len(line)
    raise SystemExit(f"marker line not found: {marker!r}")


rows = fetch(SPEC["qid"])
if len(rows) != 1 or rows[0]["answer_id"] != SPEC["ans"]:
    raise SystemExit(f"unexpected rows for {SPEC['qid']}: {rows}")
r = rows[0]
if r["question_text"] != FULL_TEXT:
    raise SystemExit("question text no longer matches the expected full merged text")
ans = r["content_md"] or ""
if psql(f"SELECT count(*) FROM answer_versions WHERE answer_id = {SPEC['ans']};").strip() != "0":
    raise SystemExit(f"answer {SPEC['ans']} already has versions")

markers = [SPEC["keep"]["marker"]] + [p["marker"] for p in SPEC["new"]]
offsets = [line_offset(ans, m) for m in markers]
if offsets != sorted(offsets) or len(set(offsets)) != len(offsets):
    raise SystemExit(f"bad marker offsets: {offsets}")

segments = []
for n in range(len(markers)):
    end = offsets[n + 1] if n + 1 < len(markers) else len(ans)
    content = ans[offsets[n]:end].strip()
    if len(content) < 50:
        raise SystemExit(f"empty segment for part {n}: {content!r}")
    segments.append(content)

backup = {"batch": 196, "date": "2026-12-23", "question": r,
          "keep": {"text": SPEC["keep"]["text"], "marks": SPEC["keep"]["marks"],
                   "num": SPEC["keep"]["num"], "sub": SPEC["keep"]["sub"], "part": segments[0]},
          "new": [{"num": p["num"], "sub": p["sub"], "marks": p["marks"], "text": p["text"],
                   "part": seg} for p, seg in zip(SPEC["new"], segments[1:])]}

sql_parts = ["BEGIN;", f"-- {SPEC['qid']}"]
sql_parts.append(
    f"UPDATE questions SET question_text = {q(SPEC['keep']['text'])},"
    f" marks = {SPEC['keep']['marks']}, question_number = {q(SPEC['keep']['num'])},"
    f" subquestion = {q(SPEC['keep']['sub'])},"
    f" question_hash = {q(question_hash(SPEC['keep']['text']))} WHERE id = {SPEC['qid']};")
sql_parts.append(
    "INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)"
    f" SELECT {SPEC['ans']}, 1, content_md,"
    f" 'combined merged answer preserved before split of question {SPEC['qid']}', now()"
    f" FROM answers WHERE id = {SPEC['ans']};")
sql_parts.append(f"UPDATE answers SET content_md = {q(segments[0])} WHERE id = {SPEC['ans']};")
for p, seg in zip(SPEC["new"], segments[1:]):
    sql_parts.append(
        "WITH ins AS ("
        "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
        " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
        " verification_status, question_hash, semantic_cluster_id, created_at)"
        f" SELECT paper_id, section, {q(p['num'])}, {q(p['sub'])}, NULL,"
        f" {q(p['text'])}, {p['marks']}, module_number, topic, question_type, has_figure,"
        f" source_page, verification_status, {q(question_hash(p['text']))},"
        f" semantic_cluster_id, now() FROM questions WHERE id = {SPEC['qid']} RETURNING id)"
        " INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
        " quality_status, review_status, generated_at)"
        f" SELECT id, {q(seg)}, {q(r['provider'])}, {q(r['model'] or '')},"
        f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
        f" {q(r['review_status'])}, now() FROM ins;")
sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))
open("/tmp/qa-fix-196/split-27221.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print("segments:", [len(s) for s in segments])
else:
    psql(sql, tuples_only=False)
    print("OK: batch 196 split applied")
