#!/usr/bin/env python3
"""Reversible split of one collapsed row (QA fix batch 177).

- MET201 paper 1651 p3: row 26890 (answer 23434, stored number 19) merges
  printed 19 b) (hollow cast iron column, 6 marks) and printed 20 (bolt under
  tension + shear). Keep 19 b) in 26890; create row 20 and move the bolt
  answer section to it.

The combined answer is split at its "## Part (b)" heading; the combined
original is preserved as answer_versions v1 on answer 23434. Printed 19 b)
carries 6 marks; Q20's marks are not printed on the page, so they stay NULL.
The moved bolt answer is rewritten for the printed shear load of 18 kN (the
stored row text had lost the value and the old answer assumed 10 kN).

Backup JSON is written next to this script before any SQL is applied.
Rollback: restore the original question row and answer from the backup JSON,
delete the created question row (its answer and figures cascade), delete the
answer_versions row.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch177-split-26890.json"

SPEC = {
    "qid": 26890, "ans": 23434,
    "keep": {
        "num": "19", "sub": "b", "marks": 6,
        "text": "A hollow cylindrical cast iron column is 4m long with both ends fixed. Determine the maximum diameter of the column if it must carry a safe load of 250 kN with a factor of safety of 5. Take the internal diameter as 0.8 times the external diameter. Take \u03c3c = 550 N/mm\u00b2 and \u03b1 = 1/1600 in Rankine's formula.",
        "marker": "## Part (a)",
    },
    "new": [
        {"num": "20", "sub": "", "marks": None,
         "text": "A bolt is designed to take up direct tensile load of 25 kN and a shear load of 18 kN with a factor of safety of 3. The yield stress is 300 MPa. Calculate the size of the bolt using any three theories of failure. Assume Poisson' ratio as 0.3",
         "marker": "## Part (b)"},
    ],
}

NEW_ANSWER = """## Bolt under combined tension and shear (printed Q20)

**Given:** direct tensile load $P = 25$ kN, shear load $V = 18$ kN, FOS = 3,
$\\sigma_y = 300$ MPa, $\\nu = 0.3$.

Allowable stress $= 300/3 = 100\\ \\text{N/mm}^2$. With bolt area $A = \\pi d^2/4$:

$$\\sigma = \\frac{25{,}000}{A}, \\qquad \\tau = \\frac{18{,}000}{A}$$

**Principal stresses** (the bolt surface is in plane stress, so $\\sigma_3 = 0$):

$$R = \\sqrt{\\left(\\frac{\\sigma}{2}\\right)^2+\\tau^2} = \\frac{\\sqrt{12{,}500^2+18{,}000^2}}{A} = \\frac{21\\,914.6}{A}$$

$$\\sigma_1 = \\frac{\\sigma}{2}+R = \\frac{34\\,414.6}{A}, \\qquad \\sigma_2 = \\frac{\\sigma}{2}-R = -\\frac{9\\,414.6}{A}$$

**1. Rankine (maximum principal stress theory):** $\\sigma_1 = \\sigma_y/3$
$\\Rightarrow \\dfrac{34\\,414.6}{A} \\le 100 \\Rightarrow A \\ge 344.1\\ \\text{mm}^2 \\Rightarrow d \\ge 20.9\\ \\text{mm}$.

**2. Guest (maximum shear stress theory):** $\\dfrac{\\sigma_1-\\sigma_3}{2} = R \\le \\dfrac{300}{2(3)} = 50$
$\\Rightarrow A \\ge 438.3\\ \\text{mm}^2 \\Rightarrow d \\ge 23.6\\ \\text{mm}$.

**3. Saint-Venant (maximum principal strain theory):** $\\sigma_1-\\nu(\\sigma_2+\\sigma_3) \\le 100$
$\\Rightarrow \\dfrac{34\\,414.6+0.3(9\\,414.6)}{A} = \\dfrac{37\\,239}{A} \\le 100 \\Rightarrow A \\ge 372.4\\ \\text{mm}^2 \\Rightarrow d \\ge 21.8\\ \\text{mm}$.

(For reference, von Mises: $\\sqrt{\\sigma^2+3\\tau^2} = \\dfrac{39\\,963}{A} \\le 100 \\Rightarrow d \\ge 22.6\\ \\text{mm}$.)

**Conclusion:** the three theories give 20.9, 23.6 and 21.8 mm; Guest's theory is
the most conservative, so $d \\approx 23.6$ mm and a standard M24 bolt is adopted.
The differences arise because each theory weights the tensile and shear parts
differently; for ductile bolt steel the shear-based (Guest/von Mises)
predictions are the most realistic."""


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


def figures(qid):
    return json.loads(psql(
        "SELECT json_agg(row_to_json(t)) FROM (SELECT file_path, caption, kind,"
        " source_page, verification_status FROM question_figures"
        f" WHERE question_id = {qid}) t;"
    ).strip() or "[]")


def line_offset(text, marker):
    pos = 0
    for line in text.splitlines(keepends=True):
        if line.strip().startswith(marker):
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

offsets = [line_offset(ans, SPEC["keep"]["marker"]), line_offset(ans, SPEC["new"][0]["marker"])]
if offsets != sorted(offsets) or len(set(offsets)) != len(offsets):
    raise SystemExit(f"bad marker offsets: {offsets}")

part_a = ans[offsets[0]:offsets[1]].strip()
if len(part_a) < 100:
    raise SystemExit("part (a) segment too small")

figs = figures(SPEC["qid"])
backup = {"batch": 177, "date": "2026-12-23", "question": r, "figures": figs,
          "keep": {"text": SPEC["keep"]["text"], "marks": SPEC["keep"]["marks"],
                   "num": SPEC["keep"]["num"], "part": part_a},
          "new": {"num": "20", "marks": None, "text": SPEC["new"][0]["text"],
                  "part": NEW_ANSWER}}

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
sql_parts.append(f"UPDATE answers SET content_md = {q(part_a)} WHERE id = {SPEC['ans']};")
new = SPEC["new"][0]
sql_parts.append(
    "WITH ins AS ("
    "INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,"
    " question_text, marks, module_number, topic, question_type, has_figure, source_page,"
    " verification_status, question_hash, semantic_cluster_id, created_at)"
    f" SELECT paper_id, section, {q(new['num'])}, {q(new['sub'])}, NULL,"
    f" {q(new['text'])}, NULL, module_number, topic, question_type, has_figure,"
    f" source_page, verification_status, {q(question_hash(new['text']))},"
    f" semantic_cluster_id, now() FROM questions WHERE id = {SPEC['qid']} RETURNING id)"
    " INSERT INTO answers (question_id, content_md, provider, model, prompt_version,"
    " quality_status, review_status, generated_at)"
    f" SELECT id, {q(NEW_ANSWER)}, {q(r['provider'])}, {q(r['model'] or '')},"
    f" {q(r['prompt_version'] or 'authored-v1')}, {q(r['quality_status'])},"
    f" {q(r['review_status'])}, now() FROM ins RETURNING question_id;")
for f in figs:
    sql_parts.append(
        "INSERT INTO question_figures (question_id, file_path, caption, kind, source_page, verification_status)"
        f" SELECT id, {q(f['file_path'])}, {q(f['caption'] or '')}, {q(f['kind'])},"
        f" {'NULL' if f['source_page'] is None else f['source_page']}, {q(f['verification_status'])}"
        f" FROM questions WHERE paper_id = {r['paper_id']} AND question_number = '20'"
        f" AND id <> {SPEC['qid']};")
sql_parts.append("COMMIT;")
sql = "\n".join(sql_parts)

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))
open("/tmp/qa-fix-batch177-split-26890.sql", "w").write(sql)
if "--apply" not in sys.argv:
    print("DRY RUN: backup + SQL written, nothing applied")
    print("part_a:", len(part_a), "new_answer:", len(NEW_ANSWER), "figures:", len(figs))
else:
    psql(sql, tuples_only=False)
    print("OK: batch 177 split applied")
