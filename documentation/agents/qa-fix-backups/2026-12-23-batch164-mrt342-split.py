#!/usr/bin/env python3
"""Reversible split of two collapsed MRT342 rows (QA fix batch 164).

Paper 1630 MRT342 page 2:
- 26474 (numbered 15 a, 14 m) merges printed Q15 a) "Discuss the working and
  advantages of ABS... types of ABS." (14 m) with printed 16 a) "Explain about
  pneumatic operated disc brakes." (7 m) and 16 b) "Explain about regenerative
  braking system." (7 m). Answer 24821 has one section per item.
- 26475 (numbered 18) merges printed 17 a) "What is CRDI? ... advantages."
  (10 m), 17 b) "What is caster, camber, toe in and toe out ?" (4 m), 18 a)
  "With the help of neat diagram explain worm and roller type steering gear
  box." (8 m) and 18 b) "Explain the Ackermann steering principle" (6 m).
  Answer 24822 has one section per item.

Each combined answer is split at its section headings and the combined
original is preserved as answer_versions v1. New rows keep the printed numbers
and marks.

Backup: documentation/agents/qa-fix-backups/2026-12-23-batch164-mrt342-split.json
Rollback: restore rows 26474/26475 and answers 24821/24822 from the backup JSON,
delete the created question rows (cascades their answers), and delete the
answer_versions rows.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch164-mrt342-split.json"

SPECS = [
    {
        "qid": 26474, "ans": 24821,
        "keep_text": "Discuss the working and advantages of ABS over conventional systems. Also explain the types of ABS.",
        "keep_num": "15", "keep_sub": "a", "keep_marks": 14,
        "splits": [
            {"marker": "## 2. Pneumatic disc brakes", "num": "16", "sub": "a", "marks": 7,
             "text": "Explain about pneumatic operated disc brakes.",
             "heading": "# Pneumatic disc brakes"},
            {"marker": "## 3. Regenerative braking", "num": "16", "sub": "b", "marks": 7,
             "text": "Explain about regenerative braking system.",
             "heading": "# Regenerative braking"},
        ],
    },
    {
        "qid": 26475, "ans": 24822,
        "keep_text": "What is CRDI? Also explain the working of CRDI with suitable diagram. Note down its advantages.",
        "keep_num": "17", "keep_sub": "a", "keep_marks": 10,
        "splits": [
            {"marker": "## Wheel alignment terms", "num": "17", "sub": "b", "marks": 4,
             "text": "What is caster, camber, toe in and toe out ?",
             "heading": "## Wheel alignment terms"},
            {"marker": "## Worm and roller steering gear box", "num": "18", "sub": "a", "marks": 8,
             "text": "With the help of neat diagram explain worm and roller type steering gear box.",
             "heading": "# Worm and roller steering gear box"},
            {"marker": "## Ackermann steering principle", "num": "18", "sub": "b", "marks": 6,
             "text": "Explain the Ackermann steering principle",
             "heading": "# Ackermann steering principle"},
        ],
    },
]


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


backup = {"batch": 164, "date": "2026-12-23", "splits": []}
sql_parts = ["BEGIN;"]
for spec in SPECS:
    rows = fetch(spec["qid"])
    if len(rows) != 1 or rows[0]["answer_id"] != spec["ans"]:
        raise SystemExit(f"unexpected rows for {spec['qid']}: {rows}")
    r = rows[0]
    ans = r["content_md"] or ""
    idx = ans.find(spec["splits"][0]["marker"])
    if idx <= 0:
        raise SystemExit(f"marker not found in answer {spec['ans']}")
    if psql(f"SELECT count(*) FROM answer_versions WHERE answer_id = {spec['ans']};").strip() != "0":
        raise SystemExit(f"answer {spec['ans']} already has versions")
    parts = []
    prev = 0
    for sp in spec["splits"]:
        i = ans.find(sp["marker"])
        if i < 0:
            raise SystemExit(f"marker {sp['marker']!r} missing")
        parts.append((i, sp))
    # keep = before first split marker; each split gets marker..next marker
    keep_part = ans[:parts[0][0]].rstrip()
    for n, (i, sp) in enumerate(parts):
        end = parts[n + 1][0] if n + 1 < len(parts) else len(ans)
        body = ans[i + len(sp["marker"]):end].strip()
        sp["part"] = sp["heading"] + "\n\n" + body + "\n"
    backup["splits"].append({"question": r, "keep_part": keep_part,
                             "split_parts": [sp["part"] for sp in spec["splits"]]})

    sql_parts.append(f"-- {spec['qid']}")
    sql_parts.append(
        f"UPDATE questions SET question_text = {q(spec['keep_text'])}, marks = {spec['keep_marks']},"
        f" question_number = {q(spec['keep_num'])}, subquestion = {q(spec['keep_sub'])},"
        f" question_hash = {q(question_hash(spec['keep_text']))} WHERE id = {spec['qid']};")
    sql_parts.append(
        "INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)"
        f" SELECT {spec['ans']}, 1, content_md,"
        f" 'combined merged answer preserved before split of question {spec['qid']}', now()"
        f" FROM answers WHERE id = {spec['ans']};")
    sql_parts.append(f"UPDATE answers SET content_md = {q(keep_part)} WHERE id = {spec['ans']};")
    for sp in spec["splits"]:
        sql_parts.append(
            "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
            " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
            " verification_status, question_hash, semantic_cluster_id, created_at)"
            f" SELECT paper_id, section, {q(sp['num'])}, {q(sp['sub'])}, NULL,"
            f" {q(sp['text'])}, {sp['marks']}, module_number, topic, question_type, has_figure,"
            f" source_page, verification_status, {q(question_hash(sp['text']))},"
            f" semantic_cluster_id, now() FROM questions WHERE id = {spec['qid']};")
        sql_parts.append(
            "INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
            " quality_status, review_status, generated_at)"
            f" SELECT id, {q(sp['part'])}, {q(r['provider'])}, {q(r['model'] or '')},"
            f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
            f" {q(r['review_status'])}, now() FROM questions"
            f" WHERE question_hash = {q(question_hash(sp['text']))};")
sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))
open("/tmp/qa-fix-batch164-mrt342-split.sql", "w").write(sql)
psql(sql, tuples_only=False)
print("OK: MRT342 splits done")
