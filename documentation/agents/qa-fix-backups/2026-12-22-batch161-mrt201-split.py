#!/usr/bin/env python3
"""Reversible split of one collapsed KTU question row (QA fix batch 161).

26136 (paper 1616 MRT201, printed page 1): stored row merges printed Q11
("Describe dc shunt generator ... characteristics dc shunt generator.", 14 m)
and printed Q12 ("Explain working of three point starter with help of neat
diagram.", 14 m). Paper 1616 has 19 rows for 20 printed questions - Q12 has no
row of its own. The combined answer has one section per printed question
("## Three-point starter"), so it is split there; the combined original is
preserved as answer_versions v1 of answer 23967. The snippet is copied to the
new question id.

Backup: documentation/agents/qa-fix-backups/2026-12-22-batch161-mrt201-split.json
Rollback: restore the question row and answer from the backup JSON, delete the
new question row (cascades its answer and figure), then remove the copied PNG.
"""
import json
import subprocess
import sys
import time

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-22-batch161-mrt201-split.json"

QID = 26136
Q1_TEXT = ("Describe dc shunt generator with neat circuit diagram and necessary equations. "
           "Also explain internal and external characteristics dc shunt generator.")
Q2_TEXT = "Explain working of three point starter with help of neat diagram."
Q2_NUM = "12"
M1 = M2 = 14
MARKER = "## Three-point starter"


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


def fetch():
    sql = (
        "SELECT json_agg(row_to_json(t)) FROM ("
        "SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion, q.choice_group,"
        " q.question_text, q.marks, q.module_number, q.topic, q.question_type, q.has_figure,"
        " q.source_page, q.verification_status, q.review_flags, q.question_hash,"
        " q.semantic_cluster_id, q.created_at,"
        " a.id AS answer_id, a.content_md, a.provider, a.model, a.prompt_version,"
        " a.quality_status, a.review_status, a.references, a.generation_ms, a.generated_at"
        " FROM questions q LEFT JOIN answers a ON a.question_id = q.id"
        f" WHERE q.id = {QID} ORDER BY a.id) t;"
    )
    out = psql(sql).strip()
    return json.loads(out) if out else []


def figures(qid):
    out = psql(
        "SELECT json_agg(row_to_json(t)) FROM (SELECT id, question_id, file_path, caption, kind,"
        " source_page, verification_status FROM question_figures"
        f" WHERE question_id = {qid}) t;"
    ).strip()
    return json.loads(out) if out else []


def versions(answer_id):
    out = psql(
        "SELECT json_agg(row_to_json(t)) FROM (SELECT id, version FROM answer_versions"
        f" WHERE answer_id = {answer_id}) t;"
    ).strip()
    return json.loads(out) if out else []


rows = fetch()
if len(rows) != 1 or not rows[0]["answer_id"]:
    raise SystemExit(f"expected exactly one answered row for {QID}: {rows}")
r = rows[0]
ans = r["content_md"] or ""
idx = ans.find(MARKER)
if idx <= 0:
    raise SystemExit(f"answer marker not found for {QID}")
if not r["question_text"].startswith(Q1_TEXT[:50]):
    raise SystemExit(f"row {QID} does not start with expected Q11 text")
if Q2_TEXT[:40] not in r["question_text"]:
    raise SystemExit(f"row {QID} does not contain Q12 text")
vs = versions(r["answer_id"])
if vs:
    raise SystemExit(f"row {QID} already has answer versions: {vs}")

part1 = ans[:idx].rstrip()
title = "# DC Shunt Generator and Three-Point Starter"
if part1.startswith(title):
    part1 = "# DC Shunt Generator" + part1[len(title):]
part2 = "# Three-Point Starter\n\n" + ans[idx + len(MARKER):].lstrip("\n").rstrip() + "\n"

fig = figures(QID)
backup = {"batch": 161, "date": "2026-12-22", "split": {
    "question": r, "figures": fig, "answer_part1": part1, "answer_part2": part2,
    "new_question_text": Q2_TEXT, "new_question_number": Q2_NUM}}
open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))

sql = f"""
BEGIN;
-- split {QID} (paper 1616 MRT201): printed Q11 + printed Q12
UPDATE questions SET question_text = {q(Q1_TEXT)}, marks = {M1}, question_hash = {q(question_hash(Q1_TEXT))}
  WHERE id = {QID};
INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,
  question_text, marks, module_number, topic, question_type, has_figure, source_page,
  verification_status, question_hash, semantic_cluster_id, created_at)
SELECT paper_id, section, {q(Q2_NUM)}, NULL, NULL,
  {q(Q2_TEXT)}, {M2}, module_number, topic, question_type, has_figure, source_page,
  verification_status, {q(question_hash(Q2_TEXT))}, semantic_cluster_id, now()
FROM questions WHERE id = {QID};
INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)
SELECT {r['answer_id']}, 1, content_md,
  'combined merged answer preserved before split of question {QID}', now()
FROM answers WHERE id = {r['answer_id']};
UPDATE answers SET content_md = {q(part1)} WHERE id = {r['answer_id']};
INSERT INTO answers (question_id, content_md, provider, model, prompt_version,
  quality_status, review_status, generated_at)
SELECT id, {q(part2)}, {q(r['provider'])}, {q(r['model'] or '')}, {q(r['prompt_version'] or 'authored-v1')},
  {q(r['quality_status'])}, {q(r['review_status'])}, now()
FROM questions WHERE question_hash = {q(question_hash(Q2_TEXT))};
COMMIT;
"""
open("/tmp/qa-fix-batch161-mrt201-split.sql", "w").write(sql)
psql(sql, tuples_only=False)

new_id = psql(f"SELECT id FROM questions WHERE question_hash = {q(question_hash(Q2_TEXT))};").strip()
stamp = int(time.time())
copied = []
for f in fig:
    old_rel = f["file_path"].split("?")[0]
    old_path = f"{PROJECT}/data/extracted-figures/{old_rel.split('/figures/')[1]}"
    new_rel = old_rel.rsplit("/", 1)[0] + f"/q{new_id}.png"
    new_path = f"{PROJECT}/data/extracted-figures/{new_rel.split('/figures/')[1]}"
    subprocess.run(["cp", "-p", old_path, new_path], check=True)
    psql(
        "INSERT INTO question_figures (question_id, file_path, caption, kind, source_page, verification_status) "
        f"VALUES ({new_id}, {q(new_rel + '?v=' + str(stamp))}, {q(f['caption'])}, {q(f['kind'])}, "
        f"{'NULL' if f['source_page'] is None else f['source_page']}, {q(f['verification_status'])});",
        tuples_only=False,
    )
    copied.append((new_id, new_rel))
print(f"OK: split {QID} -> new question {new_id}; snippets copied: {copied}")
