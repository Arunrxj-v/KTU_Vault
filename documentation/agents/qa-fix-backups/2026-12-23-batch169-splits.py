#!/usr/bin/env python3
"""Reversible split of three collapsed rows (QA fix batch 169).

- 26670 / answer 21747 (ECT402 paper 1641 p1): row merges printed Q12 (12 a/b)
  with printed Q13 (13 a/b). Keep Q12; new row is Q13.
- 26700 / answer 25580 (MRT206 paper 1642 p2): row merges printed Q11 (11 a/b)
  with printed 12 a). Keep Q11; new row is 12 a).
- 26746 / answer 13001 (CET305 paper 1644 p2): row merges printed 12 a) with
  printed 11 b) (stored number 10 is wrong). Keep 11 b); new row is 12 a).

Each combined answer is split at its section headings and the combined original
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
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch169-splits.json"

SPECS = [
    {
        "qid": 26670, "ans": 21747,
        "keep": {"text": "Describe the features of the WiMAX system architecture with the help of a neat block diagram. Explain with necessary equations the relation between co-channel signal-to-interference ratio, cluster size and system in a cellular system.",
                 "num": "12", "sub": "", "marks": 14},
        "parts": [
            {"role": "keep", "marker": None},
            {"role": "new", "marker": "## 3. Impulse-response model of a multipath channel",
             "meta": {"num": "13", "sub": "", "marks": 14,
                      "text": "Derive the expression for the impulse response model of a multipath channel. Describe the concept of ergodic capacity in flat fading channels. Give the expression for capacity of flat fading AWGN channel with CSIR."}},
        ],
    },
    {
        "qid": 26700, "ans": 25580,
        "keep": {"text": "Define the flag register of 8085 and explain the working of each pin. Draw the block diagram of 8085 architecture.",
                 "num": "11", "sub": "", "marks": 14},
        "parts": [
            {"role": "keep", "marker": None},
            {"role": "new", "marker": "## (c) Errors in the given instructions",
             "meta": {"num": "12", "sub": "a", "marks": 14,
                      "text": "Explain the cause of the errors in the following instructions: MOV R0, R4; CPL P1; PUSH A; MOV @R2, #4; MOV 2,3; MOVC @A+DPTR, A"}},
        ],
    },
    {
        "qid": 26746, "ans": 13001,
        "keep": {"text": "Determine the Rankine's passive force per unit length of the wall retaining 2 layers of soil, each of 2m height. The top layer of soil has a unit weight of 16 kN/m3, angle of internal friction of 30\u00b0 and cohesion of 0 kN/m2. The bottom layer has a saturated unit weight of 19 kN/m3, angle of internal friction of 24\u00b0 and cohesion of 10 kN/m2. Assume the water table at a depth of 2 m below the ground surface. Take unit weight of water as 10 kN/m3. Also find the point of application of the calculated lateral thrust.",
                 "num": "11", "sub": "b", "marks": 10},
        "parts": [
            {"role": "new", "marker": "## Part 1 - Lateral earth pressure and its types",
             "meta": {"num": "12", "sub": "a", "marks": 7,
                      "text": "What is lateral earth pressure? Explain the different types of lateral earth pressure with practical examples."}},
            {"role": "keep", "marker": "## Part 2 - Layered backfill"},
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


backup = {"batch": 169, "date": "2026-12-23", "splits": []}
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
        offsets.append(0 if sp["marker"] is None else line_offset(ans, sp["marker"]))
    if offsets != sorted(offsets) or len(set(offsets)) != len(offsets):
        raise SystemExit(f"bad marker offsets for {spec['qid']}: {offsets}")

    segments = []
    for n, sp in enumerate(spec["parts"]):
        end = offsets[n + 1] if n + 1 < len(spec["parts"]) else len(ans)
        content = ans[offsets[n]:end].strip()
        if not content:
            raise SystemExit(f"empty segment for {spec['qid']} part {n}")
        segments.append({"role": sp["role"], "meta": sp.get("meta"), "content": content})
    kept = [s for s in segments if s["role"] == "keep"]
    if len(kept) != 1:
        raise SystemExit(f"need exactly one keep segment for {spec['qid']}")
    keep_part = kept[0]["content"]
    new_parts = [s for s in segments if s["role"] == "new"]

    backup["splits"].append({"question": r, "keep": spec["keep"], "keep_part": keep_part,
                             "parts": [{"meta": p["meta"], "content": p["content"]} for p in new_parts]})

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
    for sp in new_parts:
        m = sp["meta"]
        sql_parts.append(
            "WITH ins AS ("
            "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
            " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
            " verification_status, question_hash, semantic_cluster_id, created_at)"
            f" SELECT paper_id, section, {q(m['num'])}, {q(m['sub'])}, NULL,"
            f" {q(m['text'])}, {m['marks']}, module_number, topic, question_type, has_figure,"
            f" source_page, verification_status, {q(question_hash(m['text']))},"
            f" semantic_cluster_id, now() FROM questions WHERE id = {spec['qid']} RETURNING id)"
            " INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
            " quality_status, review_status, generated_at)"
            f" SELECT id, {q(sp['content'])}, {q(r['provider'])}, {q(r['model'] or '')},"
            f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
            f" {q(r['review_status'])}, now() FROM ins;")
sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))
open("/tmp/qa-fix-batch169-splits.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print(sql[:2500])
else:
    psql(sql, tuples_only=False)
    print("OK: batch 169 splits applied")
