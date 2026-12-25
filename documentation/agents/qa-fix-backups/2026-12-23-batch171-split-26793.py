#!/usr/bin/env python3
"""Reversible split of one collapsed row (QA fix batch 171).

- ECT302 paper 1646 p2: row 26793 (answer 15617, stored number 14) merges
  printed Q14 a/b (Maxwell equations, boundary conditions), Q15 a/b (skin
  depth, oblique incidence) and Q16 a/b (Brewster angle, normal incidence).
  Keep Q14 in 26793; create rows for printed Q15 and Q16 and move each answer
  section to them.

The combined answer is split at its "## (c) ..." and "## (e) ..." section
headings; the combined original is preserved as answer_versions v1. New rows
keep the printed numbers and 14 marks each (6+8, 6+8, 7+7).

Backup JSON is written next to this script before any SQL is applied.
Rollback: restore the original question row and answer from the backup JSON,
delete the created question rows (answers cascade), delete answer_versions rows.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch171-split-26793.json"

SPEC = {
    "qid": 26793, "ans": 15617,
    "keep": {
        "num": "14", "sub": "", "marks": 14,
        "text": "a) Derive Maxwell's first and second equations from fundamental laws. b) Derive the boundary conditions for electric field components that are tangential and normal at the interface between two dissimilar dielectric materials.",
        "marker": "## (a) Maxwell's equations from the fundamental laws",
    },
    "new": [
        {"num": "15", "sub": "", "marks": 14,
         "text": "a) Find the skin depth δ at a frequency of 1.6 MHz in aluminium, where σ = 38.2 MS/m and μr = 1. Also find the propagation constant γ and the wave velocity v. b) Derive the expression for refraction and reflection coefficient of plane electromagnetic waves undergoing oblique incidence with vertical polarization (considering boundary separation).",
         "marker": "## (c) Skin depth in aluminium at 1.6 MHz"},
        {"num": "16", "sub": "", "marks": 14,
         "text": "a) Derive Brewster angle. A parallel-polarized plane wave is incident from air onto a dielectric medium with εr=9 at the Brewster angle. What is the refraction angle? b) Derive the expression for refraction and reflection coefficient of an electromagnetic wave incident normally on the boundary between two different regions.",
         "marker": "## (e) Brewster angle"},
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

backup = {"batch": 171, "date": "2026-12-23", "question": r,
          "keep": {"text": SPEC["keep"]["text"], "marks": SPEC["keep"]["marks"],
                   "num": SPEC["keep"]["num"], "part": segments[0]},
          "new": [{"num": p["num"], "marks": p["marks"], "text": p["text"],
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
open("/tmp/qa-fix-batch171-split-26793.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print("segments:", [len(s) for s in segments])
else:
    psql(sql, tuples_only=False)
    print("OK: batch 171 split applied")
