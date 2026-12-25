#!/usr/bin/env python3
"""Reversible split of one collapsed KTU question row (QA fix batch 162).

26182 (paper 1618 CET309, printed page 2): stored row merges printed Q17
("List out the 3 phases ... types of tenders and explain.", 7+7 m) and the
whole of printed Q18 a) ("What is a contract? Explain any 5 types.", 12 m).
Printed Q18 b) is row 26183 (mis-numbered 12). The combined answer 12103 has
one section per item ("### Contract and its types"), so it is split there;
the combined original is preserved as answer_versions v1 of answer 12103.
The snippet is copied to the new question id.

Backup: documentation/agents/qa-fix-backups/2026-12-22-batch162-cet309-split.json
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
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-22-batch162-cet309-split.json"

QID = 26182
MARK = "What is a contract?"
Q1_TEXT = ("List out the 3 phases included in the life cycle of a construction project. "
           "List out any activities to be completed in the 1st phase List out the types of tenders and explain")
Q2_TEXT = "What is a contract? Explain any 5 types."
Q2_NUM = "18"
Q2_SUB = "a"
M1 = 14
M2 = 12
MARKER = "### Contract and its types"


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
if MARK not in r["question_text"]:
    raise SystemExit(f"row {QID} does not contain the Q18 a) lead-in")
q1_text, q2_text = r["question_text"].split(MARK, 1)
q1_text = q1_text.strip()
q2_text = MARK + q2_text
if q1_text != Q1_TEXT:
    raise SystemExit(f"unexpected Q17 text: {q1_text!r}")
if q2_text.strip() != Q2_TEXT:
    raise SystemExit(f"unexpected Q18 a) text: {q2_text!r}")
vs = versions(r["answer_id"])
if vs:
    raise SystemExit(f"row {QID} already has answer versions: {vs}")

part1 = ans[:idx].rstrip()
title = "## Project Life Cycle, Tenders and Contracts"
if part1.startswith(title):
    part1 = "## Project Life Cycle and Tenders" + part1[len(title):]
part2 = "# Contract and Its Types\n\n" + ans[idx + len(MARKER):].lstrip("\n").rstrip() + "\n"

fig = figures(QID)
backup = {"batch": 162, "date": "2026-12-22", "split": {
    "question": r, "figures": fig, "answer_part1": part1, "answer_part2": part2,
    "new_question_text": Q2_TEXT, "new_question_number": Q2_NUM, "new_subquestion": Q2_SUB}}
open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))

sql = f"""
BEGIN;
-- split {QID} (paper 1618 CET309): printed Q17 + printed Q18 a)
UPDATE questions SET question_text = {q(Q1_TEXT)}, marks = {M1}, question_hash = {q(question_hash(Q1_TEXT))}
  WHERE id = {QID};
INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,
  question_text, marks, module_number, topic, question_type, has_figure, source_page,
  verification_status, question_hash, semantic_cluster_id, created_at)
SELECT paper_id, section, {q(Q2_NUM)}, {q(Q2_SUB)}, NULL,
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
open("/tmp/qa-fix-batch162-cet309-split.sql", "w").write(sql)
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
