#!/usr/bin/env python3
"""Reversible split of three collapsed CST203 rows (QA fix batch 179).

Paper 1653 (CST203, December 2025), page 2:
- 26932 merges printed 15(a) 7m, 15(b) 7m, 16(a) 9m, 16(b) 5m.
- 26933 merges printed 17(a) 7m, 17(b) 7m, 18(a) 9m, 18(b) 5m.
- 26934 merges printed 19(a) 8m, 19(b) 6m, 20(a) 7m, 20(b) 7m.

The existing answers are already divided into numbered `## n)` sections that
follow the printed subquestions (for 26934 the first two sections both belong
to 19(a)). Each original answer is preserved verbatim as answer_versions v1;
the original question keeps the first printed subquestion and one new row is
created for every remaining printed subquestion. Snippets are copied to each
new row. Printed numbers and marks replace the inferred sequential numbers.

Backup JSON is written before SQL. Rollback: restore the backup rows, delete
the created questions (answers/figures cascade), and delete the answer_versions
rows.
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
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch179-splits-26932-26934.json"

SPECS = [
    {
        "qid": 26932,
        "parts": [
            {"num": "15", "sub": "a", "marks": 7, "sections": [1],
             "text": "Design and implement a 2-bit magnitude comparator using 4 X 16 decoder."},
            {"num": "15", "sub": "b", "marks": 7, "sections": [2],
             "text": "With the help of a logic diagram explain 3-bit BCD to binary code converter."},
            {"num": "16", "sub": "a", "marks": 9, "sections": [3],
             "text": "How can the principle of look-ahead carry reduce the carry propagation time in a binary parallel adder? Derive the Boolean functions for the carry outputs at different stages of a look-ahead carry generator."},
            {"num": "16", "sub": "b", "marks": 5, "sections": [4],
             "text": "Design and implement full adder by using only NAND gates."},
        ],
    },
    {
        "qid": 26933,
        "parts": [
            {"num": "17", "sub": "a", "marks": 7, "sections": [1],
             "text": "Explain race around condition in JK flip-flop. Explain how a master slave flip flop avoids race around condition."},
            {"num": "17", "sub": "b", "marks": 7, "sections": [2],
             "text": "Design a counter that goes through states 0, 3, 5, 6, 0"},
            {"num": "18", "sub": "a", "marks": 9, "sections": [3],
             "text": "What is a BCD ripple counter? Explain its operation by means of logic and timing diagram."},
            {"num": "18", "sub": "b", "marks": 5, "sections": [4],
             "text": "How a D-flip flop can be converted to J-K flip-flop?"},
        ],
    },
    {
        "qid": 26934,
        "parts": [
            {"num": "19", "sub": "a", "marks": 8, "sections": [1, 2],
             "text": "Give the IEEE Single precision format for floating point number representation with explanation. Determine the floating-point binary number represented by the following single precision floating point representation. \u201c0100 0011 0101 0100 0000 0000 0000 0000\u201d"},
            {"num": "19", "sub": "b", "marks": 6, "sections": [3],
             "text": "Implement a 4- bit bidirectional shift register with parallel load."},
            {"num": "20", "sub": "a", "marks": 7, "sections": [4],
             "text": "Draw a flow chart and explain the addition/ subtraction of signed 2's complement representation."},
            {"num": "20", "sub": "b", "marks": 7, "sections": [5],
             "text": "Explain the working of 4-bit Johnson counter with a timing diagram."},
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
        raise SystemExit(f"psql failed:\n{p.stderr}\nSQL:\n{sql[:4000]}")
    return p.stdout


def q(text: str) -> str:
    return "$q$" + text + "$q$"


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


def split_answer(text: str, groups):
    matches = list(re.finditer(r"(?m)^##\s+(\d+)\)", text))
    if not matches:
        raise SystemExit("no numbered answer sections found")
    sections = {}
    for i, m in enumerate(matches):
        n = int(m.group(1))
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        sections[n] = text[m.start():end].strip()
    expected = sorted({n for g in groups for n in g})
    if sorted(sections) != expected:
        raise SystemExit(f"section mismatch: found {sorted(sections)}, expected {expected}")
    return ["\n\n".join(sections[n] for n in g).strip() for g in groups]


backup = {"batch": 179, "date": "2026-12-23", "rows": []}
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
    groups = [p["sections"] for p in spec["parts"]]
    parts = split_answer(r["content_md"], groups)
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
        f" question_number = {q(keep['num'])}, subquestion = {q(keep['sub'])},"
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
            f" SELECT paper_id, section, {q(p['num'])}, {q(p['sub'])}, NULL,"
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
Path("/tmp/qa-fix-batch179-splits.sql").write_text(sql)

print("DRY RUN: backup and SQL written, nothing applied")
for row in backup["rows"]:
    print(row["question"]["id"], [(p["num"] + p["sub"], p["marks"], len(p["answer_md"])) for p in row["parts"]])
if "--apply" in sys.argv:
    psql(sql, tuples_only=False)
    print("OK: batch 179 splits applied")
