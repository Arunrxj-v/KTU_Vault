#!/usr/bin/env python3
"""Reversible split of two collapsed CST302 rows (QA fix batch 186).

Paper 1658 (CST302, December 2025, source 2025-december-1417.pdf), verified
against the rendered pages:
- 27045 (stored 14) merges printed Q14 a) 5 m and Q14 b) 9 m.
  Its answer is split before "### Applying the methods to the given grammar"
  (the grammar is printed under 14 b), so the FIRST/FOLLOW method
  explanation stays with 14 a) and the worked sets + predictive table go
  to 14 b)).
- 27048 (stored 17) merges printed Q17 a) 7 m, Q17 b) 7 m and Q18 a) 5 m.
  Its answer has three `##` sections: translation scheme (17 a), type
  checking (17 b), syntax tree/3-address code (18 a). Only the first two
  are split out; the third section duplicates the existing answer of
  27049 (printed 18 a) and is preserved in the v1 version only.

The original answer is preserved verbatim as answer_versions v1. The original
question keeps the first printed subquestion and one new row is created for
every remaining printed subquestion. Snippets are copied to each new row.
Printed numbers and marks replace the stored ones.

Backup JSON is written before SQL. Rollback: restore the backup rows, delete
the created questions (answers/figures cascade), and delete the
answer_versions rows.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch186-splits-27045-27048.json"

SPECS = [
    {
        "qid": 27045,
        "parts": [
            {"num": "14", "sub": "a", "marks": 5,
             "text": "Write and explain methods for finding FIRST and FOLLOW."},
            {"num": "14", "sub": "b", "marks": 9,
             "text": "Construct predictive parsing table for given grammar. E -> E + T | E - T | T, T -> T * F | T / F | F, F -> ( E ) | id"},
        ],
        "split_marker": "### Applying the methods to the given grammar",
        "keep_sections": [0, 1],
    },
    {
        "qid": 27048,
        "parts": [
            {"num": "17", "sub": "a", "marks": 7,
             "text": "Write translation scheme for the evaluation of arithmetic expressions. Also perform evaluation of a valid expression."},
            {"num": "17", "sub": "b", "marks": 7,
             "text": "Explain type checking of arithmetic operations, array access and function call."},
        ],
        "keep_sections": [0, 1],
    },
]


def psql(sql: str, tuples_only=True) -> str:
    cmd = ["podman", "exec", "-i", CONT, "psql", "-U", "supplyprep", "-d", "supplyprep",
           "-v", "ON_ERROR_STOP=1", "-X", "-q"]
    if tuples_only:
        cmd += ["-t", "-A"]
    p = subprocess.run(cmd, input=sql, capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(f"psql failed:\n{p.stderr}\nSQL:\n{sql[:4000]}")
    return p.stdout


def q(text: str) -> str:
    return "$q$" + text + "$q$"


def qn(text):
    return "NULL" if not text else q(text)


def fetch(qid: int):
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


def figures(qid: int):
    return json.loads(psql(
        "SELECT json_agg(row_to_json(t)) FROM (SELECT file_path, caption, kind,"
        " source_page, verification_status FROM question_figures"
        f" WHERE question_id = {qid} ORDER BY id) t;"
    ).strip() or "[]")


def split_headings(text: str):
    matches = list(re.finditer(r"(?m)^##\s+", text))
    sections = []
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections.append(text[m.start():end].strip())
    return sections


def parts_for(spec, content_md):
    if "split_marker" in spec:
        idx = content_md.find(spec["split_marker"])
        if idx < 0:
            raise SystemExit(f"{spec['qid']}: marker not found")
        return [content_md[:idx].strip(), content_md[idx:].strip()]
    sections = split_headings(content_md)
    if len(sections) < len(spec["parts"]):
        raise SystemExit(f"{spec['qid']}: {len(sections)} sections for {len(spec['parts'])} parts")
    return [sections[i] for i in spec["keep_sections"]]


backup = {"batch": 186, "date": "2026-12-23", "rows": []}
sql_parts = ["BEGIN;"]

for spec in SPECS:
    qid = spec["qid"]
    rows = fetch(qid)
    if len(rows) != 1:
        raise SystemExit(f"unexpected rows for {qid}: {len(rows)}")
    r = rows[0]
    ans_id = r["answer_id"]
    if ans_id is None or not r["content_md"]:
        raise SystemExit(f"missing answer for {qid}")
    if psql(f"SELECT count(*) FROM answer_versions WHERE answer_id = {ans_id};").strip() != "0":
        raise SystemExit(f"answer {ans_id} already has versions")
    figs = figures(qid)
    parts = parts_for(spec, r["content_md"])
    if any(len(p) < 80 for p in parts):
        raise SystemExit(f"short answer section for {qid}: {[len(p) for p in parts]}")

    backup["rows"].append({"question": r, "figures": figs,
                           "parts": [{"num": p["num"], "sub": p["sub"],
                                      "marks": p["marks"], "text": p["text"],
                                      "answer_md": a}
                                     for p, a in zip(spec["parts"], parts)]})

    keep = spec["parts"][0]
    sql_parts.append(f"-- split {qid}")
    sql_parts.append(
        "UPDATE questions SET"
        f" question_number = {q(keep['num'])}, subquestion = {qn(keep['sub'])},"
        f" marks = {keep['marks']}, question_text = {q(keep['text'])},"
        f" question_hash = {q(question_hash(keep['text']))}"
        f" WHERE id = {qid};")
    sql_parts.append(
        "INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)"
        f" SELECT {ans_id}, 1, content_md,"
        f" 'combined merged answer preserved before split of question {qid}', now()"
        f" FROM answers WHERE id = {ans_id};")
    sql_parts.append(f"UPDATE answers SET content_md = {q(parts[0])} WHERE id = {ans_id};")

    for p, answer_md in zip(spec["parts"][1:], parts[1:]):
        sql_parts.append(
            "WITH ins AS ("
            "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
            " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
            " verification_status, question_hash, semantic_cluster_id, created_at)"
            f" SELECT paper_id, section, {q(p['num'])}, {qn(p['sub'])}, NULL,"
            f" {q(p['text'])}, {p['marks']}, module_number, topic, question_type, has_figure,"
            f" source_page, verification_status, {q(question_hash(p['text']))},"
            f" semantic_cluster_id, now() FROM questions WHERE id = {qid} RETURNING id),"
            " ans AS ("
            "INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
            " quality_status, review_status, generated_at)"
            f" SELECT id, {q(answer_md)}, {q(r['provider'])}, {q(r['model'] or '')},"
            f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
            f" {q(r['review_status'])}, now() FROM ins),"
            " figs AS ("
            "INSERT INTO question_figures (question_id, file_path, caption, kind, source_page, verification_status)"
            " SELECT ins.id, f.file_path, f.caption, f.kind, f.source_page, f.verification_status"
            f" FROM ins CROSS JOIN question_figures f WHERE f.question_id = {qid})"
            " SELECT id FROM ins;")

sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

Path(BACKUP_JSON).write_text(json.dumps(backup, indent=1, default=str))
Path("/tmp/qa-fix-batch186-splits.sql").write_text(sql)

print("DRY RUN: backup and SQL written, nothing applied")
for row in backup["rows"]:
    print(row["question"]["id"], [(p["num"] + p["sub"], p["marks"], len(p["answer_md"])) for p in row["parts"]])
if "--apply" in sys.argv:
    psql(sql, tuples_only=False)
    print("OK: batch 186 splits applied")
