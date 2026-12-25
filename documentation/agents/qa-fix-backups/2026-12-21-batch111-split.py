#!/usr/bin/env python3
"""Reversible split of three collapsed KTU question rows (batch 111).

22560: printed Q1 (3 m) + Q2 (3 m) -> keep Q1 in 22560, new Q2.
22565: printed Q6 (3 m) + Q7 (3 m) -> keep Q6 in 22565, new Q7.
22567: printed Q8 (3 m) + Q9 (3 m) -> keep Q8 in 22567, new Q9.

Each combined answer already contains one section per question, so the answer
is split at that section. The combined original is preserved as answer_versions
v1. Backup: /tmp/qa-fix-batch111/split-backup.json plus this script.
"""
import hashlib
import json
import re
import subprocess

CONT = "ktu-supplyprep-db-1"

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
        " q.source_page, q.verification_status, q.semantic_cluster_id,"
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
        "qid": 22560,
        "q1_text": "Differentiate between renewable and non- renewable energy resources.",
        "m1": 3,
        "q2_text": "What are concentrating collectors? List the various types.",
        "q2_num": "2", "q2_sub": None, "m2": 3,
        "section": "Part A", "source_page": 1,
        "ans_marker": "**Concentrating collectors**",
        "q2_heading": "## Concentrating collectors",
    },
    {
        "qid": 22565,
        "q1_text": "Differentiate between horizontal and vertical axis wind machines.",
        "m1": 3,
        "q2_text": "What is anaerobic digestion? Explain briefly.",
        "q2_num": "7", "q2_sub": None, "m2": 3,
        "section": "Part A", "source_page": 1,
        "ans_marker": "**Anaerobic digestion**",
        "q2_heading": "## Anaerobic digestion",
    },
    {
        "qid": 22567,
        "q1_text": "Draw the schematic of a KVIC type of bio gas plant.",
        "m1": 3,
        "q2_text": "What is meant by small hydro project? Give its classifications.",
        "q2_num": "9", "q2_sub": None, "m2": 3,
        "section": "Part A", "source_page": 1,
        "ans_marker": "**Small hydro project:**",
        "q2_heading": "## Small hydro project",
    },
]

rows = {r["id"]: r for r in fetch([s["qid"] for s in SPLITS])}
backup = {"batch": 111, "date": "2026-12-21", "splits": []}
sql_parts = []
for s in SPLITS:
    r = rows[s["qid"]]
    ans = r["content_md"] or ""
    idx = ans.find(s["ans_marker"])
    if idx <= 0:
        raise SystemExit(f"answer marker not found for {s['qid']}")
    a1 = ans[:idx].rstrip() + "\n"
    a2 = s["q2_heading"] + " " + ans[idx + len(s["ans_marker"]):].lstrip().rstrip() + "\n"
    if not r["question_text"].startswith(s["q1_text"][:40]):
        raise SystemExit(f"row {s['qid']} does not start with expected text")
    vs = versions(r["answer_id"])
    backup["splits"].append({"question": r, "figures": figures(s["qid"]),
                             "answer_versions": vs, "answer_part1": a1, "answer_part2": a2})
    sql_parts.append(f"""
BEGIN;
-- split {s['qid']}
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
    for f in backup["splits"][-1]["figures"]:
        sql_parts.append(f"""
INSERT INTO question_figures (question_id, file_path, caption, kind, source_page, verification_status)
SELECT id, {q(f['file_path'])}, {('NULL' if f['caption'] is None else q(f['caption']))}, {q(f['kind'])}, {('NULL' if f['source_page'] is None else f['source_page'])}, {q(f['verification_status'])}
FROM questions WHERE question_hash = {q(qhash(s['q2_text']))};
""")
    sql_parts.append("COMMIT;\n")

open("/tmp/qa-fix-batch111/split-backup.json", "w").write(json.dumps(backup, indent=1))
full = "".join(sql_parts)
open("/tmp/qa-fix-batch111/split.sql", "w").write(full)
psql(full, tuples_only=False)
print("OK: split applied")
