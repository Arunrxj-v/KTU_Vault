#!/usr/bin/env python3
"""Reversible split of three collapsed KTU question rows (QA fix batch 155).

25712 (paper 1596 HUT310): printed Q19 a)+b) and Q20 a)+b) -> keep Q19, new Q20.
25726 (paper 1597 MET416): printed Q15 a) and Q16 a) (OR) -> keep Q15, new Q16.
25745 (paper 1598 ECT322): printed Q15 a)+b) and Q16 a)+b) (OR) -> keep Q15, new Q16.

Each combined answer has one section per printed question, so the answer is
split at that section heading. The combined original is preserved as
answer_versions v1 of the existing answer. The snippet file is copied to the
new question's id and registered with a fresh version suffix.
Backup: documentation/agents/qa-fix-backups/2026-12-22-batch155-splits.json
"""
import hashlib
import json
import re
import subprocess
import time

CONT = "ktu-supplyprep-db-1"
PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-22-batch155-splits.json"


def norm(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def qhash(text: str) -> str:
    return hashlib.sha256(norm(text).encode()).hexdigest()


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


def fetch(ids):
    sql = (
        "SELECT json_agg(row_to_json(t)) FROM ("
        "SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion,"
        " q.question_text, q.marks, q.module_number, q.topic, q.question_type, q.has_figure,"
        " q.source_page, q.verification_status, q.review_flags, q.semantic_cluster_id,"
        " a.id AS answer_id, a.content_md, a.provider, a.model, a.prompt_version,"
        " a.quality_status, a.review_status"
        " FROM questions q LEFT JOIN answers a ON a.question_id = q.id"
        f" WHERE q.id IN ({','.join(map(str, ids))}) ORDER BY q.id) t;"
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


SPLITS = [
    {
        "qid": 25712, "paper": "1596 HUT310",
        "q1_text": "Explain the essential components and significance of a business plan in entrepreneurship. Discuss the different types of selection tests.",
        "m1": 14,
        "q2_text": "Explain the scope of financial management. Explain the concept of the marketing mix (4Ps).",
        "q2_num": "20", "q2_sub": None, "m2": 14,
        "section": "Part B", "source_page": 3,
        "ans_marker": "## (c) Scope of Financial Management",
    },
    {
        "qid": 25726, "paper": "1597 MET416",
        "q1_text": "Explain with neat sketch Pressure bag moulding and Vacuum bag moulding processes used in the fabrication of polymer matrix composites.",
        "m1": 14,
        "q2_text": "Design a process flow for the filament winding method used in the fabrication of polymer matrix composites.",
        "q2_num": "16", "q2_sub": None, "m2": 14,
        "section": "Part B", "source_page": 2,
        "ans_marker": "## 3. Filament winding",
    },
    {
        "qid": 25745, "paper": "1598 ECT322",
        "q1_text": "Describe a DC-DC buck converter circuit obtain the governing equations of output voltage for a given DC input. Explain Continuous and Discontinuous Conduction Modes in buck converters and compare its performance.",
        "m1": 14,
        "q2_text": "Draw and explain a forward converter circuit with demagnetizing winding with significance in winding polarities. Draw the primary side waveforms of the above converter showing the effect of demagnetization.",
        "q2_num": "16", "q2_sub": None, "m2": 14,
        "section": "Part B", "source_page": 2,
        "ans_marker": "## (c) Forward converter",
    },
]

rows = {r["id"]: r for r in fetch([s["qid"] for s in SPLITS])}
backup = {"batch": 155, "date": "2026-12-22", "splits": []}
sql_parts = []
for s in SPLITS:
    r = rows[s["qid"]]
    ans = r["content_md"] or ""
    idx = ans.find(s["ans_marker"])
    if idx <= 0:
        raise SystemExit(f"answer marker not found for {s['qid']}")
    a1 = ans[:idx].rstrip() + "\n"
    a2 = ans[idx:].rstrip() + "\n"
    if not r["question_text"].startswith(s["q1_text"][:40]):
        raise SystemExit(f"row {s['qid']} does not start with expected text")
    vs = versions(r["answer_id"])
    if vs:
        raise SystemExit(f"row {s['qid']} already has answer versions: {vs}")
    backup["splits"].append({"question": r, "figures": figures(s["qid"]),
                             "answer_part1": a1, "answer_part2": a2})
    sql_parts.append(f"""
BEGIN;
-- split {s['qid']} ({s['paper']})
UPDATE questions SET question_text = {q(s['q1_text'])}, marks = {s['m1']} WHERE id = {s['qid']};
INSERT INTO questions (paper_id, section, question_number, subquestion, choice_group,
  question_text, marks, module_number, topic, question_type, has_figure, source_page,
  verification_status, question_hash, semantic_cluster_id, created_at)
SELECT paper_id, {q(s['section'])}, {q(s['q2_num'])}, {('NULL' if s['q2_sub'] is None else q(s['q2_sub']))}, NULL,
  {q(s['q2_text'])}, {s['m2']}, module_number, topic, question_type, has_figure, {s['source_page']},
  verification_status, {q(qhash(s['q2_text']))}, semantic_cluster_id, now()
FROM questions WHERE id = {s['qid']};
""")
    vmax = max([v["version"] for v in vs], default=0)
    sql_parts.append(f"""
INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)
SELECT {r['answer_id']}, {vmax + 1}, content_md,
  'combined merged answer preserved before split of question {s['qid']}', now()
FROM answers WHERE id = {r['answer_id']};
UPDATE answers SET content_md = {q(a1)} WHERE id = {r['answer_id']};
INSERT INTO answers (question_id, content_md, provider, model, prompt_version,
  quality_status, review_status, generated_at)
SELECT id, {q(a2)}, {q(r['provider'])}, {q(r['model'] or '')}, {q(r['prompt_version'] or 'authored-v1')},
  {q(r['quality_status'])}, {q(r['review_status'])}, now()
FROM questions WHERE question_hash = {q(qhash(s['q2_text']))};
""")
    sql_parts.append("COMMIT;\n")

open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1))
full = "".join(sql_parts)
open("/tmp/qa-fix-batch155-split.sql", "w").write(full)
psql(full, tuples_only=False)

# copy snippets to the new question ids and register the figures
stamp = int(time.time())
copied = []
for s in SPLITS:
    new_id = psql(
        f"SELECT id FROM questions WHERE question_hash = {q(qhash(s['q2_text']))};"
    ).strip()
    fig = backup["splits"][[x["question"]["id"] for x in backup["splits"]].index(s["qid"])]["figures"]
    for f in fig:
        old_rel = f["file_path"].split("?")[0]  # /figures/snippets/paper-N/qXXXX.png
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
print(f"OK: 3 splits applied; snippets copied: {copied}")
