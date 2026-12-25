#!/usr/bin/env python3
"""Reversible split of four collapsed rows (QA fix batch 166).

- 26514 / answer 25728 (RAT205 paper 1632 p2): row numbered 14 merges printed
  15 a), 15 b), 16 a), 16 b).
- 26530 / answer 6836 (CE207 paper 1633 p2): row numbered 26 merges printed
  4 a) tail, 4 b), 5 a), 5 b), 6 a).
- 26531 / answer 6837 (CE207 paper 1633 p2): row numbered 26 b merges printed
  6 b), 7 a), 7 b), 7 c), 8 a), 8 b), 8 c), 9 a), 9 b), 9 c).
- 26544 / answer 24960 (RAT201 paper 1634 p2): row numbered 13 merges printed
  Q13 a), 13 b), 14 a), 14 b).

Each combined answer is split at its section headings and the combined original
is preserved as answer_versions v1. New rows keep the printed numbers and marks.

Backup JSON is written next to this script before any SQL is applied.
Rollback: restore the four original question rows and answers from the backup
JSON, delete the created question rows (their answers cascade), and delete the
answer_versions rows.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch166-splits.json"

SPECS = [
    {
        "qid": 26514, "ans": 25728,
        "keep": {"text": "Implement the conversion of SR Flipflop to JK Flip flop.",
                 "num": "15", "sub": "a", "marks": 7},
        "parts": [
            {"marker": "## 2. Master–slave JK flip-flop", "num": "15", "sub": "b", "marks": 7,
             "text": "Explain the operation of a master slave JK flip flop."},
            {"marker": "## 3. Parallel-in serial-out (PISO) shift register", "num": "16", "sub": "a", "marks": 7,
             "text": "Explain the operation of parallel in serial out shift register."},
            {"marker": "## 4. Mod-5 asynchronous counter using JK flip-flops", "num": "16", "sub": "b", "marks": 7,
             "text": "Design a mod 5 asynchronous counter using JK flip flop. Show the timing diagram."},
        ],
    },
    {
        "qid": 26530, "ans": 6836, "strip_preamble": True,
        "keep": {"text": "Compute the area by 1) Simpsons rule 2) Trapezoidal rule.",
                 "num": "4", "sub": "a", "marks": 8},
        "parts": [
            {"marker": "## (b) Horizontal Angle Measurement with a Theodolite", "num": "4", "sub": "b", "marks": 7,
             "text": "Explain the procedure of horizontal angle measurement using theodolite."},
            {"marker": "## (c) Strength of Figure and Reduction to Centre", "num": "5", "sub": "a", "marks": 6,
             "text": "Explain the terms: Strength of Figure and Reduction to centre"},
            {"marker": "## (d) Minimum Height of Signal at B", "num": "5", "sub": "b", "marks": 9,
             "text": "Two triangulation stations A and B are 60 Kms apart and have elevations 240 m and 280 m respectively. Find the minimum height of signal required at B so that the line of sight may not pass near the ground than 2 m. The intervening ground may be assumed to have a uniform elevation of 200 m."},
            {"marker": "## (e) Significance of Satellite Stations", "num": "6", "sub": "a", "marks": 5,
             "text": "Explain the significance of Satellite Stations"},
        ],
    },
    {
        "qid": 26531, "ans": 6837, "strip_preamble": True,
        "keep": {"text": "Explain the construction methods of Mass diagram with its uses.",
                 "num": "6", "sub": "b", "marks": 10},
        "parts": [
            {"marker": "## Modulation Methods and Significance", "num": "7", "sub": "a", "marks": 5,
             "text": "Explain the methods of modulation with its significance?"},
            {"marker": "## Most Probable Values of A and B", "num": "7", "sub": "b", "marks": 7,
             "text": "Find the most probable values of the angles A and B from the following observations at station O A = 9°50' 36.6\" weight 2 B = 54° 38' 48.4\" weight 3 A + B = 105° 28' 28.5\" weight 4"},
            {"marker": "## EDM Instruments", "num": "7", "sub": "c", "marks": 8,
             "text": "Explain the different types of EDM instruments?"},
            {"markers": ["## Most Probable Value", "## Principles of Least Squares"], "num": "8", "sub": "a", "marks": 5,
             "text": "What is meant by most probable value? Explain the principles of least squares?"},
            {"marker": "## Most Probable Value of Indirectly Observed Quantities", "num": "8", "sub": "b", "marks": 5,
             "text": "How to determine the most probable value for indirectly observed quantities?"},
            {"marker": "## Laws of Weights", "num": "8", "sub": "c", "marks": 10,
             "text": "Explain the laws of weights with examples"},
            {"marker": "## Total Station - Advantages and Applications", "num": "9", "sub": "a", "marks": 5,
             "text": "What are the advantages and applications of Total station?"},
            {"marker": "## Properties of Electromagnetic Waves", "num": "9", "sub": "b", "marks": 5,
             "text": "Describe the properties of electromagnetic waves"},
            {"marker": "## Definitions", "num": "9", "sub": "c", "marks": 10,
             "text": "Define the terms: a) Zenith b) Visible Horizon c) Vertical circle d) Celestial Sphere e) Hour Angle"},
        ],
    },
    {
        "qid": 26544, "ans": 24960,
        "keep": {"text": "Briefly describe the various stages involved in the surface preparation of the specimen for microstructure evaluation.",
                 "num": "13", "sub": "a", "marks": 7},
        "parts": [
            {"marker": "## First question, part (b): Diffusion mechanisms and Fick's second law",
             "num": "13", "sub": "b", "marks": 7,
             "text": "Explain diffusion mechanisms. Describe Fick's second law of diffusion."},
            {"marker": "## Second question, part (a): Crystalline defects – line and surface defects",
             "num": "14", "sub": "a", "marks": 8,
             "text": "What are crystalline defects? Explain Line and Surface defects with neat drawings. Also, give few examples."},
            {"marker": "## Second question, part (b): Grain boundary and its influence on strength",
             "num": "14", "sub": "b", "marks": 6,
             "text": "Describe a grain boundary. How does high and low angle grain boundaries influence the strength of a material?"},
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


def line_offset(text, marker):
    """Offset of the line that exactly equals marker (ignoring trailing blanks)."""
    pos = 0
    for line in text.splitlines(keepends=True):
        if line.strip() == marker:
            return pos
        pos += len(line)
    raise SystemExit(f"marker line not found: {marker!r}")


backup = {"batch": 166, "date": "2026-12-23", "splits": []}
sql_parts = ["BEGIN;"]
for spec in SPECS:
    rows = fetch(spec["qid"])
    if len(rows) != 1 or rows[0]["answer_id"] != spec["ans"]:
        raise SystemExit(f"unexpected rows for {spec['qid']}: {rows}")
    r = rows[0]
    ans = r["content_md"] or ""
    if psql(f"SELECT count(*) FROM answer_versions WHERE answer_id = {spec['ans']};").strip() != "0":
        raise SystemExit(f"answer {spec['ans']} already has versions")

    offsets = []
    for sp in spec["parts"]:
        markers = sp.get("markers") or [sp["marker"]]
        offs = [line_offset(ans, m) for m in markers]
        offsets.append(min(offs))
    if offsets != sorted(offsets) or len(set(offsets)) != len(offsets) or offsets[0] == 0:
        raise SystemExit(f"bad marker offsets for {spec['qid']}: {offsets}")

    keep_start = 0
    if spec.get("strip_preamble"):
        first_nl = ans.find("\n\n")
        if first_nl < 0 or first_nl > offsets[0]:
            raise SystemExit(f"no preamble found for {spec['qid']}")
        keep_start = first_nl + 2
    keep_part = ans[keep_start:offsets[0]].rstrip()

    parts = []
    for n, sp in enumerate(spec["parts"]):
        end = offsets[n + 1] if n + 1 < len(spec["parts"]) else len(ans)
        parts.append(ans[offsets[n]:end].strip() + "\n")

    backup["splits"].append({"question": r, "keep": spec["keep"], "keep_part": keep_part,
                             "parts": [{"meta": {k: v for k, v in p.items() if k != "markers"},
                                        "content": c} for p, c in zip(spec["parts"], parts)]})

    sql_parts.append(f"-- {spec['qid']}")
    sql_parts.append(
        f"UPDATE questions SET question_text = {q(spec['keep']['text'])},"
        f" marks = {spec['keep']['marks']}, question_number = {q(spec['keep']['num'])},"
        f" subquestion = {q(spec['keep']['sub'])},"
        f" question_hash = {q(question_hash(spec['keep']['text']))} WHERE id = {spec['qid']};")
    sql_parts.append(
        "INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)"
        f" SELECT {spec['ans']}, 1, content_md,"
        f" 'combined merged answer preserved before split of question {spec['qid']}', now()"
        f" FROM answers WHERE id = {spec['ans']};")
    sql_parts.append(f"UPDATE answers SET content_md = {q(keep_part)} WHERE id = {spec['ans']};")
    for sp, part in zip(spec["parts"], parts):
        sql_parts.append(
            "WITH ins AS ("
            "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
            " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
            " verification_status, question_hash, semantic_cluster_id, created_at)"
            f" SELECT paper_id, section, {q(sp['num'])}, {q(sp['sub'])}, NULL,"
            f" {q(sp['text'])}, {sp['marks']}, module_number, topic, question_type, has_figure,"
            f" source_page, verification_status, {q(question_hash(sp['text']))},"
            f" semantic_cluster_id, now() FROM questions WHERE id = {spec['qid']} RETURNING id)"
            " INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
            " quality_status, review_status, generated_at)"
            f" SELECT id, {q(part)}, {q(r['provider'])}, {q(r['model'] or '')},"
            f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
            f" {q(r['review_status'])}, now() FROM ins;")
sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))
open("/tmp/qa-fix-batch166-splits.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print(sql[:2500])
else:
    psql(sql, tuples_only=False)
    print("OK: batch 166 splits applied")
