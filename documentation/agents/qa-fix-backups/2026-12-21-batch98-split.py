#!/usr/bin/env python3
"""Reversible split of two collapsed KTU question rows (batch 98).

21375: printed Q16 b) (5 m) + Q17 a) (12 m) -> keep Q16 b) in 21375, new Q17 a).
21391: printed Q1 (5 m) + Q10 a) (10 m)      -> keep Q1 in 21391, new Q10 a).

The combined answer of each row already contains one section per question, so
the answer is split at the section heading; the combined original is preserved
as answer_versions v1. Backup: /tmp/qa-fix-batch98/split-backup.json plus a copy
in documentation/agents/qa-fix-backups/.
"""
import json
import re
import subprocess
import sys

CONT = "ktu-supplyprep-db-1"


def norm(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def qhash(text: str) -> str:
    import hashlib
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
        "SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion, q.choice_group,"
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


# ---- split definitions -------------------------------------------------------
SPLITS = [
    {
        "qid": 21375,
        "q1_text": "Write a short note on regenerative braking control of choppers.",
        "m1": 5,
        "q2_text": "Explain the working of 3-phase bridge inverter with R load and 1200 conductisn mode using circuit diagram and waveforms.",
        "q2_num": "17", "q2_sub": "a", "m2": 12,
        "section": "Part B", "source_page": 2, "module": 4,
        "ans_heading": "## (b) Three-phase bridge inverter",
        "q2_heading": "## Three-phase bridge inverter with R load in 120° conduction mode",
        "dup_figure": True,
    },
    {
        "qid": 21391,
        "q1_text": "Explain inverting and non-inverting amplifier in terms of gain, circuit waveform.",
        "m1": 5,
        "q2_text": "Design a Schmitt trigger of threshold voltage value * 3v.",
        "q2_num": "10", "q2_sub": "a", "m2": 10,
        "section": "Part B", "source_page": 1, "module": None,
        "ans_heading": "## Design of a Schmitt trigger",
        "q2_heading": "## Design of a Schmitt trigger with thresholds ±3 V",
        "dup_figure": True,
    },
]

rows = {r["id"]: r for r in fetch([s["qid"] for s in SPLITS])}
backup = {"batch": 98, "date": "2026-12-21", "splits": []}
sql_parts = []
for s in SPLITS:
    r = rows[s["qid"]]
    ans = r["content_md"] or ""
    idx = ans.find(s["ans_heading"])
    if idx <= 0:
        raise SystemExit(f"answer heading not found for {s['qid']}")
    a1 = ans[:idx].rstrip() + "\n"
    a2 = ans[idx:].rstrip() + "\n"
    # rename the second section heading so the new row does not say "(b)"
    first_nl = a2.find("\n")
    a2 = s["q2_heading"] + a2[first_nl:]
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
SELECT paper_id, {q(s['section'])}, {q(s['q2_num'])}, {q(s['q2_sub'])}, NULL,
  {q(s['q2_text'])}, {s['m2']}, {('NULL' if s['module'] is None else s['module'])}, topic, question_type, has_figure, {s['source_page']},
  'needs_review', {q(qhash(s['q2_text']))}, semantic_cluster_id, now()
FROM questions WHERE id = {s['qid']};
""")
    # answer handling: preserve combined as v1 if absent, split content, new answer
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
    if s["dup_figure"]:
        fig = backup["splits"][-1]["figures"]
        for f in fig:
            sql_parts.append(f"""
INSERT INTO question_figures (question_id, file_path, caption, kind, source_page, verification_status)
SELECT id, {q(f['file_path'])}, {('NULL' if f['caption'] is None else q(f['caption']))}, {q(f['kind'])}, {('NULL' if f['source_page'] is None else f['source_page'])}, {q(f['verification_status'])}
FROM questions WHERE question_hash = {q(qhash(s['q2_text']))};
""")
    sql_parts.append("COMMIT;\n")

open("/tmp/qa-fix-batch98/split-backup.json", "w").write(json.dumps(backup, indent=1))
full = "".join(sql_parts)
open("/tmp/qa-fix-batch98/split.sql", "w").write(full)
psql(full, tuples_only=False)
print("OK: split applied")
