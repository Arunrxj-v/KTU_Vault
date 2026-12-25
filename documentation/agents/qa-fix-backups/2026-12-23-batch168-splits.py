#!/usr/bin/env python3
"""Reversible split of seven collapsed rows (QA fix batch 168).

- 26611 / answer 12361 (CET306 paper 1638 pp1-2): row merges printed Q5 and Q6.
- 26628 / answer 13340 (CST444 paper 1639 p1): row merges printed Q11 and Q12.
- 26632 / answer 13344 (CST444 paper 1639 p2): row merges printed Q15 a) with Q16 a)/b).
- 26651 / answer 25477 (RAT342 paper 1640 p1): row merges printed Q11 and Q12.
- 26653 / answer 25479 (RAT342 paper 1640 pp1-2): row merges printed 13 b) with Q14.
- 26654 / answer 25480 (RAT342 paper 1640 p2): row merges printed Q15 with 16 a).
- 26655 / answer 25481 (RAT342 paper 1640 p2): row merges printed Q17 and Q18.

Each combined answer is split at its section heading and the combined original
is preserved as answer_versions v1. New rows keep printed numbers and marks.

Backup JSON is written next to this script before any SQL is applied.
Rollback: restore original question rows and answers from the backup JSON,
delete the created question rows (answers cascade), delete answer_versions rows.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch168-splits.json"

SPECS = [
    {
        "qid": 26611, "ans": 12361,
        "keep": {"text": "Design a suitable cross drainage work, for the following data at the crossing of canal and drainage. Canal Full supply discharge = 40 cumecs Full supply level = 185.5m Canal bed level =184m Canal bed width = 20 m Trapezoidal canal section with 1.5H:1V slopes Canal water depth = 1.5 m Drainage High flood discharge = 400 cumecs High flood level =182m High flood depth = 2 m General ground level = 184.5 Prepare the following drawings (not to scale) i. Half sectional plan at top and foundation level. ii. Section along the center line of the canal.",
                 "num": "5", "sub": "", "marks": 50},
        "parts": [
            {"marker": "## Part C - Notch Fall Design", "num": "6", "sub": "", "marks": 50,
             "text": "Design a notch fall for the following data Bed level of the canal above the drop = 100 m Full supply discharge = 4 cumecs No of notches = 2 Full supply depth =1.2 m Half supply depth =0.9 m Bed width = 6.5 m At the proposed site a fall of 1.6m is available. A good foundation is available 1m below the natural surface level. The canal section and flow conditions are the same below the fall. Assume any other data if required. Prepare the following drawings (not to scale) i. Half sectional plan at top and foundation level. ii. Section along the center line of the channel."}],
    },
    {
        "qid": 26628, "ans": 13340,
        "keep": {"text": "Demonstrate AND Function Using M-P Neuron Model. Draw the architecture of the output network and threshold conditions. Explain about different types of learning with example.",
                 "num": "11", "sub": "", "marks": 14},
        "parts": [
            {"marker": "## 3. OR function with the Hebb rule (bipolar inputs/targets)", "num": "12", "sub": "", "marks": 14,
             "text": "Using the Hebb rule, implement the OR function using bipolar inputs and targets. Elaborate about different types of neural network connections with suitable diagrams."}],
    },
    {
        "qid": 26632, "ans": 13344,
        "keep": {"text": "Explain the concept of defuzzification and discuss the commonly used defuzzification methods.",
                 "num": "15", "sub": "a", "marks": 9},
        "parts": [
            {"marker": "## Part B: Composition operation in fuzzy relations", "num": "16", "sub": "", "marks": 14,
             "text": "Define composition operation in fuzzy relations. Two fuzzy relations R and S are given below. Obtain the composition T of these fuzzy relations using i) Max-min composition ii) Max-product composition. Consider the following two fuzzy sets T and R."}],
    },
    {
        "qid": 26651, "ans": 25477,
        "keep": {"text": "Describe the concept of hysteresis and drift in measuring instruments. Describe the working principle of a bevel protractor.",
                 "num": "11", "sub": "", "marks": 14},
        "parts": [
            {"marker": "## Slip gauges", "num": "12", "sub": "", "marks": 14,
             "text": "What are slip gauges? Explain the process of checking slip gauges for surface quality. Explain the working principle of a micrometer. Give any 2 applications."}],
    },
    {
        "qid": 26653, "ans": 25479,
        "keep": {"text": "Explain the working principle of load cells and discuss different types of load cells used for force measurement.",
                 "num": "13", "sub": "b", "marks": 7},
        "parts": [
            {"marker": "## Power measurement with a dynamometer", "num": "14", "sub": "", "marks": 14,
             "text": "Explain how power is measured using a dynamometer. Describe the construction and operation of a torsion bar dynamometer with a neat sketch."}],
    },
    {
        "qid": 26654, "ans": 25480,
        "keep": {"text": "Explain the construction and working principle of a resistive potentiometer. Compare mechanical tachometer with electrical and photoelectric tachometers in terms of accuracy and application.",
                 "num": "15", "sub": "", "marks": 14},
        "parts": [
            {"marker": "## LVDT", "num": "16", "sub": "a", "marks": 14,
             "text": "Describe the working principle and construction of a Linear Variable Differential Transformer (LVDT). How does it measure linear displacement, and what are its advantages?"}],
    },
    {
        "qid": 26655, "ans": 25481,
        "keep": {"text": "Describe the differences between accuracy and precision with suitable examples. Explain the working principle of a gear tooth vernier calliper. What are its applications.",
                 "num": "17", "sub": "", "marks": 14},
        "parts": [
            {"marker": "## Gear tooth terminology", "num": "18", "sub": "", "marks": 14,
             "text": "With a neat sketch explain gear tooth terminology. What are the main sources of errors in the manufacturing of gears, and how can they be minimized?"}],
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


backup = {"batch": 168, "date": "2026-12-23", "splits": []}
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
        offsets.append(line_offset(ans, sp["marker"]))
    if offsets != sorted(offsets) or len(set(offsets)) != len(offsets) or offsets[0] == 0:
        raise SystemExit(f"bad marker offsets for {spec['qid']}: {offsets}")

    keep_part = ans[:offsets[0]].rstrip()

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
open("/tmp/qa-fix-batch168-splits.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print(sql[:2500])
else:
    psql(sql, tuples_only=False)
    print("OK: batch 168 splits applied")
