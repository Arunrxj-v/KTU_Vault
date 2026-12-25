"""Rollback for batch 157: restores question_text/question_hash from the backup JSON."""
import json
from pathlib import Path

import psycopg

DB = "postgresql://supplyprep:supplyprep@localhost:5433/supplyprep"
BACKUP = Path(__file__).with_name("2026-12-22-batch157-cet301.json")

data = json.loads(BACKUP.read_text())
with psycopg.connect(DB) as conn:
    with conn.cursor() as cur:
        for rid, row in data["rows"].items():
            cur.execute(
                "update questions set question_text=%s, question_hash=%s where id=%s",
                (row["old_text"], row["old_hash"], int(rid)),
            )
    conn.commit()
print("rolled back", len(data["rows"]), "rows from", BACKUP)
