#!/usr/bin/env python3
"""Reversible repair of a split-across-rows CET464 question (QA fix batch 164).

Paper 1631 CET464 page 2: stored row 26493 (numbered 13 b) merges printed
13 b) "Explain the effects of indoor air pollutants" (8 m) with printed Q14
"Compare the sources and effects of Carbon monoxide and particulate matter in
the ambient air" (14 m). The tail of Q14 ("ambient air") is stored as the
unreadable fragment 26494. The combined answer 12863 has one section per
question ("## Effects of indoor air pollutants" and "## Comparison of carbon
monoxide and particulate matter"), so it is split at the second heading.

26493 keeps 13 b) with marks 8; 26494 becomes printed Q14 with marks 14 and
receives the second answer section. The combined original answer is preserved
as answer_versions v1 of answer 12863, and ContentReviewJob 2528 (opened for
the unreadable 11-char fragment) is resolved with a note.

Backup: documentation/agents/qa-fix-backups/2026-12-23-batch164-cet464-split.json
Rollback: restore both question rows and answer 12863 from the backup JSON,
delete the new answer of 26494, delete answer_versions row, and reopen job 2528.
"""
import json
import subprocess
import sys

PROJECT = "/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep"
sys.path.insert(0, PROJECT)

from ingestion.paper_loader import question_hash  # noqa: E402

CONT = "ktu-supplyprep-db-1"
BACKUP_JSON = f"{PROJECT}/documentation/agents/qa-fix-backups/2026-12-23-batch164-cet464-split.json"

QKEEP = 26493
QTAIL = 26494
ANS = 12863
JOB = 2528
MARKER = "## Comparison of carbon monoxide and particulate matter"
Q1_TEXT = "Explain the effects of indoor air pollutants"
Q2_TEXT = ("Compare the sources and effects of Carbon monoxide and particulate matter "
           "in the ambient air")
M1 = 8
M2 = 14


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


def fetch_questions():
    sql = (
        "SELECT json_agg(row_to_json(t)) FROM ("
        "SELECT q.id, q.paper_id, q.section, q.question_number, q.subquestion, q.choice_group,"
        " q.question_text, q.marks, q.module_number, q.topic, q.question_type, q.has_figure,"
        " q.source_page, q.verification_status, q.review_flags, q.question_hash,"
        " q.semantic_cluster_id, q.created_at,"
        " a.id AS answer_id, a.content_md, a.provider, a.model, a.prompt_version,"
        " a.quality_status, a.review_status, a.references, a.generation_ms, a.generated_at"
        " FROM questions q LEFT JOIN answers a ON a.question_id = q.id"
        f" WHERE q.id IN ({QKEEP},{QTAIL}) ORDER BY q.id, a.id) t;"
    )
    return json.loads(psql(sql).strip())


rows = fetch_questions()
keep = [r for r in rows if r["id"] == QKEEP]
tail = [r for r in rows if r["id"] == QTAIL]
if len(keep) != 1 or not keep[0]["answer_id"] or keep[0]["answer_id"] != ANS:
    raise SystemExit(f"unexpected keep row: {keep}")
if len(tail) != 1 or tail[0]["answer_id"] is not None:
    raise SystemExit(f"unexpected tail row: {tail}")
k = keep[0]
t = tail[0]
ans = k["content_md"] or ""
idx = ans.find(MARKER)
if idx <= 0:
    raise SystemExit("answer marker not found")
if "Compare the sources and effects" not in k["question_text"]:
    raise SystemExit("row 26493 does not contain the Q14 lead-in")
if t["question_text"].strip() != "ambient air":
    raise SystemExit(f"unexpected tail text: {t['question_text']!r}")
existing_versions = psql(f"SELECT count(*) FROM answer_versions WHERE answer_id = {ANS};").strip()
if existing_versions != "0":
    raise SystemExit(f"answer {ANS} already has versions: {existing_versions}")
job = psql(f"SELECT status FROM content_review_jobs WHERE id = {JOB};").strip()
if job != "open":
    raise SystemExit(f"job {JOB} is {job}, expected open")

part1 = ans[:idx].rstrip()
part2 = "# Comparison of carbon monoxide and particulate matter" + ans[idx + len(MARKER):]
part2 = part2.rstrip() + "\n"

backup = {
    "batch": 164,
    "date": "2026-12-23",
    "split": {
        "keep_question": k, "tail_question": t,
        "answer_part1": part1, "answer_part2": part2,
        "new_keep_text": Q1_TEXT, "new_tail_text": Q2_TEXT,
        "keep_marks": M1, "tail_marks": M2, "job": JOB,
    },
}
open(BACKUP_JSON, "w").write(json.dumps(backup, indent=1, default=str))

sql = f"""
BEGIN;
-- 26493 keeps printed 13 b); 26494 becomes printed Q14
UPDATE questions SET question_text = {q(Q1_TEXT)}, marks = {M1}, question_hash = {q(question_hash(Q1_TEXT))}
  WHERE id = {QKEEP};
UPDATE questions SET question_text = {q(Q2_TEXT)}, marks = {M2}, question_hash = {q(question_hash(Q2_TEXT))}
  WHERE id = {QTAIL};
INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at)
SELECT {ANS}, 1, content_md,
  'combined 13 b)+Q14 answer preserved before split of questions {QKEEP}/{QTAIL}', now()
FROM answers WHERE id = {ANS};
UPDATE answers SET content_md = {q(part1)} WHERE id = {ANS};
INSERT INTO answers (question_id, content_md, provider, model, prompt_version,
  quality_status, review_status, generated_at)
VALUES ({QTAIL}, {q(part2)}, {q(k['provider'])}, {q(k['model'] or '')}, {q(k['prompt_version'] or 'authored-v1')},
  {q(k['quality_status'])}, {q(k['review_status'])}, now());
UPDATE content_review_jobs SET status = 'resolved', resolved_at = now(),
  resolution_note = 'Row repaired in QA fix batch 164: Q14 text reassembled from 26493 and the combined answer split; 26494 is now a readable answered question.'
  WHERE id = {JOB} AND status = 'open';
COMMIT;
"""
open("/tmp/qa-fix-batch164-cet464-split.sql", "w").write(sql)
psql(sql, tuples_only=False)
print("OK: split done")
