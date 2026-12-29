"""Publish selected dry-run recommendations after explicit approval."""
import argparse
from datetime import UTC, datetime
import hashlib
import json
import os
from pathlib import Path
import tempfile

from recommendation_engine import canonical_video_id
from audit_video_recommendations import ROOT


def replace_file(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temp = Path(handle.name)
        try:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
            temp.chmod(0o644)
            temp.replace(path)
        finally:
            temp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--approved-sha256", required=True)
    parser.add_argument("--question-id", type=int, action="append", required=True)
    args = parser.parse_args()
    raw = args.report.read_bytes()
    if hashlib.sha256(raw).hexdigest() != args.approved_sha256:
        parser.error("Report does not match the approved SHA-256 digest.")
    ids = set(args.question_id)
    selected = {row["question_id"]: row for row in map(json.loads, raw.splitlines())
                if row["question_id"] in ids}
    legacy = json.loads((ROOT / "data/question-topic-videos.json").read_text())["videos"]
    target = ROOT / "data/verified-question-videos.json"
    previous = target.read_bytes() if target.exists() else None
    store = json.loads(previous) if previous else {"videos": {}}
    for question_id in ids:
        row = selected.get(question_id, {})
        video = row.get("recommendation") or {}
        if (row.get("status") not in {"KEEP", "REPLACE", "ADD"} or
                video.get("evidence") not in {"CONTENT_VERIFIED", "TRANSCRIPT_VERIFIED"} or
                video.get("confidence") != "reviewed" or video.get("score", 0) < 75 or
                not canonical_video_id(video.get("url"))):
            parser.error(f"Question {question_id} lacks an eligible reviewed recommendation.")
        if row.get("old_url") != legacy.get(str(question_id), {}).get("url"):
            parser.error(f"Question {question_id} changed after the dry run.")
        store["videos"][str(question_id)] = {"status": "verified", "video": video}
    backup = args.report.parent / f"verified-before-{datetime.now(UTC):%Y%m%dT%H%M%S%fZ}.json"
    with backup.open("xb") as handle:
        handle.write(previous or b'{"videos":{}}\n')
        handle.flush()
        os.fsync(handle.fileno())
    replace_file(target, json.dumps(store, ensure_ascii=False, indent=2).encode() + b"\n")
    print(f"Published {len(ids)} approved entries. Rollback backup: {backup}")


if __name__ == "__main__":
    main()
