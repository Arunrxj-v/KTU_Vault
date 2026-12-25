#!/usr/bin/env python3
"""Reversible split of MRT304 row 22667 (batch 100).

Paper 1455 p2 holds printed Q17 a) "Discuss in detail about thresholding" and
Q18 a) "Explain in detail any two boundary representation schemes and
illustrate with examples." (each 14 marks, OR alternatives) in one stored row.
Keep Q17 a) in 22667, create Q18 a) as a new row. The combined answer has one
section per question, so split it at "## Two Boundary Representation Schemes";
the combined original is preserved as answer_versions v1 and in the backup JSON.
"""
import hashlib
import json
import re
import shutil
import subprocess
from datetime import datetime, timezone

CONT = "ktu-supplyprep-db-1"
BACKUP = "documentation/agents/qa-fix-backups/2026-12-21-batch100-q22667.json"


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


def qhash(text):
    norm = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    norm = re.sub(r"\s+", " ", norm).strip()
    return hashlib.sha256(norm.encode()).hexdigest()


rows = json.loads(psql(
    "SELECT json_agg(row_to_json(t)) FROM ("
    "SELECT q.*, a.id AS answer_id, a.content_md, a.provider, a.model, a.prompt_version,"
    " a.quality_status, a.review_status, a.generated_at"
    " FROM questions q LEFT JOIN answers a ON a.question_id = q.id"
    " WHERE q.id = 22667) t;"))
row = rows[0]
figures = json.loads(psql(
    "SELECT json_agg(row_to_json(t)) FROM (SELECT * FROM question_figures WHERE question_id=22667) t;"))
_v = psql(
    "SELECT json_agg(row_to_json(t)) FROM (SELECT * FROM answer_versions WHERE answer_id=25644) t;").strip()
versions = json.loads(_v) if _v else []
backup = {"batch": 100, "date": "2026-12-21", "question": row, "figures": figures,
          "answer_versions": versions}
with open(BACKUP, "w") as f:
    json.dump(backup, f, indent=1, default=str)

full_text = row["question_text"]
part1_text = "Discuss in detail about thresholding"
part2_text = "Explain in detail any two boundary representation schemes and illustrate with examples."
assert full_text.startswith(part1_text) and part2_text in full_text, full_text

content = row["content_md"]
marker = "## Two Boundary Representation Schemes"
assert marker in content, "answer section marker missing"
part1_ans, part2_ans = content.split(marker, 1)
part1_ans = part1_ans.rstrip() + "\n"
part2_ans = marker + part2_ans

now = datetime.now(timezone.utc)
v = 1797663165

sql = []
# preserve the combined answer as version 1
sql.append(
    "INSERT INTO answer_versions (answer_id, version, content_md, change_note, created_at) "
    f"VALUES (25644, 1, {q(content)}, 'pre-split combined answer (Q17 a + Q18 a)', now());")
# trim 22667 to Q17 a)
sql.append(
    "UPDATE questions SET question_text = " + q(part1_text) +
    ", marks = 14, question_hash = '" + qhash(part1_text) + "' WHERE id = 22667;")
sql.append("UPDATE answers SET content_md = " + q(part1_ans) + " WHERE id = 25644;")
# new Q18 a)
sql.append(
    "INSERT INTO questions (paper_id, section, question_number, subquestion, question_text, marks,"
    " module_number, question_type, has_figure, source_page, verification_status, question_hash, created_at)"
    f" VALUES (1455, 'Part B', '18', 'a', {q(part2_text)}, 14, 4, 'theory', false, 2, 'auto_extracted',"
    f" '{qhash(part2_text)}', now()) RETURNING id;")
new_id = psql("\n".join(sql)).strip().splitlines()[-1]
new_id = int(new_id)
# new answer
sql2 = [
    "INSERT INTO answers (question_id, content_md, provider, model, prompt_version, quality_status,"
    " review_status, generated_at)"
    f" VALUES ({new_id}, {q(part2_ans)}, 'opencode', 'SubQ Savant 1.4', 'authored-v1', 'ai_generated',"
    " 'not_reviewed', now()) RETURNING id;",
]
new_answer_id = int(psql("\n".join(sql2)).strip())
# figure copy + row
src = "data/extracted-figures/snippets/paper-1455/q22667.png"
dst = f"data/extracted-figures/snippets/paper-1455/q{new_id}.png"
shutil.copy2(src, dst)
psql(
    "INSERT INTO question_figures (question_id, file_path, caption, kind, source_page, verification_status)"
    f" VALUES ({new_id}, '/figures/snippets/paper-1455/q{new_id}.png?v={v}',"
    " 'Original question paper snippet (page 2)', 'snippet', 2, 'auto_cropped');")
print(json.dumps({"new_question_id": new_id, "new_answer_id": new_answer_id,
                  "part1_chars": len(part1_ans), "part2_chars": len(part2_ans)}, indent=1))
