#!/usr/bin/env python3
"""Reversible split of three collapsed EET203 rows (QA fix batch 181).

Paper 1655 (EET203, December 2025):
- 26963 merges printed Q3 3m and Q4 3m (answer has two `##` sections).
- 26970 merges printed 11(a) 9m, 11(b) 5m, 12(a) 10m, 12(b) 4m (four sections).
- 26971 merges printed 13 14m, 14(a) 6m, 14(b) 8m; its second answer section
  covers 14(a) construction and 14(b) phasor proof + lag adjustment, split at
  the "Phasor proof" marker.

The original answer is preserved verbatim as answer_versions v1. The original
question keeps the first printed subquestion and one new row is created for
every remaining printed subquestion. Snippets are copied to each new row.
Printed numbers and marks replace the stored (shifted) ones.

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
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch181-splits-26963-26970-26971.json"

SPECS = [
    {
        "qid": 26963,
        "parts": [
            {"num": "3", "sub": "", "marks": 3,
             "text": "How overcompensation for friction affect Energymeter. Is it possible to overcome this issue?"},
            {"num": "4", "sub": "", "marks": 3,
             "text": "\"Never open the secondary winding circuit of a current transformer while its primary is energized\" Justify"},
        ],
    },
    {
        "qid": 26970,
        "parts": [
            {"num": "11", "sub": "a", "marks": 9,
             "text": "With neat figures explain the construction and working of repulsion type moving iron instrument. Explain how the voltage range of moving iron instruments can be extended."},
            {"num": "11", "sub": "b", "marks": 5,
             "text": "Derive the torque equation and show that the scale of a moving iron instrument is non-uniform."},
            {"num": "12", "sub": "a", "marks": 10,
             "text": "Compare gravity control and spring control with neat figure. Explain the effect of these controls on shape of the scale."},
            {"num": "12", "sub": "b", "marks": 4,
             "text": "A gravity controlled ammeter shows a deflection of 90\u00b0 corresponding to current of 5A. Plot the shape of scale of the ammeter whose deflecting torque varies as the square of the current passing through it."},
        ],
    },
    {
        "qid": 26971,
        "parts": [
            {"num": "13", "sub": "", "marks": 14,
             "text": "Derive the expression for transformation ratio and phase angle error of a current transformer using its equivalent circuit and phasor diagram"},
            {"num": "14", "sub": "a", "marks": 6,
             "text": "With neat figure explain the construction of single phase Energymeter."},
            {"num": "14", "sub": "b", "marks": 8,
             "text": "With neat phasor diagram show that the number of revolutions made by an energymeter is proportional to the energy consumed. Explain any one lag adjustment device used in energymeter with neat figure."},
        ],
        "split_marker": "**Phasor proof that revolutions \u221d energy**",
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
    sections = split_headings(content_md)
    if spec["qid"] == 26971:
        if len(sections) != 2:
            raise SystemExit(f"expected 2 sections, got {len(sections)}")
        marker = spec["split_marker"]
        idx = sections[1].find(marker)
        if idx < 0:
            raise SystemExit("split marker not found in second section")
        return [sections[0], sections[1][:idx].strip(), sections[1][idx:].strip()]
    if len(sections) != len(spec["parts"]):
        raise SystemExit(f"{spec['qid']}: {len(sections)} sections for {len(spec['parts'])} parts")
    return sections


backup = {"batch": 181, "date": "2026-12-23", "rows": []}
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
Path("/tmp/qa-fix-batch181-splits.sql").write_text(sql)

print("DRY RUN: backup and SQL written, nothing applied")
for row in backup["rows"]:
    print(row["question"]["id"], [(p["num"] + p["sub"], p["marks"], len(p["answer_md"])) for p in row["parts"]])
if "--apply" in sys.argv:
    psql(sql, tuples_only=False)
    print("OK: batch 181 splits applied")
