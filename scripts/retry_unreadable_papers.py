"""Retry the unreadable archive papers with the improved mirrored-text detection.

Only papers listed in archive_clean_unreadable.tsv are retried - recovered papers
are never re-OCR'd. Recovered payloads replace the previous empty payload for the
same checksum and carry a version note. The TSV is rewritten with the remaining
unreadable entries.

Usage: python scripts/retry_unreadable_papers.py [--limit N] [--dry-run]
"""

import argparse
import json
import sys
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
AUDIT = Path("/home/arun/.local/share/ktu-supplyprep/audit")
if str(AUDIT) not in sys.path:
    sys.path.insert(0, str(AUDIT))
if str(PROJECT) not in sys.path:
    sys.path.insert(0, str(PROJECT))

from clean_question_parser import parse_clean_paper  # noqa: E402

TSV = AUDIT / "archive_clean_unreadable.tsv"
OUT_DIR = PROJECT / "data" / "processed" / "archive-clean"
RETRY_LOG = AUDIT / "archive_clean_parsed.retry.jsonl"
COLUMNS = ["sha16", "branch", "semester", "subject", "exam_year", "exam_month",
           "quality", "flags", "file"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    lines = TSV.read_text().splitlines()
    header, rows = lines[0], [l.split("\t") for l in lines[1:] if l.strip()]
    print(f"unreadable entries: {len(rows)} (header: {header})")
    still_unreadable = []
    recovered = 0
    recovered_questions = 0
    for i, row in enumerate(rows):
        if args.limit and i >= args.limit:
            still_unreadable.extend(rows[i:])
            break
        record = dict(zip(COLUMNS, row))
        path = Path(record["file"])
        if not path.exists():
            record["flags"] += "|source_missing"
            still_unreadable.append(row)
            continue
        payload_path = OUT_DIR / f"{record['sha16']}.json"
        old_payload = json.loads(payload_path.read_text()) if payload_path.exists() else {}
        try:
            parsed = parse_clean_paper(path)
        except Exception as exc:  # noqa: BLE001
            record["flags"] += f"|retry_failed:{type(exc).__name__}"
            still_unreadable.append([record[c] for c in COLUMNS])
            print(f"FAIL {record['sha16']} {exc}")
            continue
        if not parsed.questions:
            record["flags"] = "|".join(dict.fromkeys(
                (record["flags"] + "|" + "|".join(parsed.review_flags)).split("|")
            ))
            still_unreadable.append([record[c] for c in COLUMNS])
            print(f"0q  {record['sha16']} {Path(record['file']).name}")
            continue
        payload = asdict(parsed)
        for key in ("source_url", "source_organization", "source_checksum",
                    "source_file_path", "metadata_exam_year", "metadata_exam_month",
                    "metadata_exam_type", "subject_code_expected", "subject_name_expected",
                    "scheme", "branch_applicability", "archive_branch", "archive_semester",
                    "archive_subject_slug", "clean_rebuild"):
            if key in old_payload:
                payload[key] = old_payload[key]
        payload["replaces_empty_extraction"] = True
        payload["extraction_note"] = (
            "Re-parsed after mirrored-text detection; the previous extraction "
            f"produced 0 questions on {datetime.now(UTC).date().isoformat()}."
        )
        if not args.dry_run:
            payload_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
            with RETRY_LOG.open("a") as fh:
                fh.write(json.dumps({
                    "sha256": payload["source_checksum"],
                    "sha16": record["sha16"],
                    "file": record["file"],
                    "questions": len(parsed.questions),
                    "flags": parsed.review_flags,
                    "parsed_at": datetime.now(UTC).isoformat(),
                }) + "\n")
        recovered += 1
        recovered_questions += len(parsed.questions)
        print(f"OK  {record['sha16']} {Path(record['file']).name}: "
              f"{len(parsed.questions)} questions")

    if not args.dry_run:
        TSV.write_text("\n".join([header] + ["\t".join(r) for r in still_unreadable]) + "\n")
    print(f"\nrecovered={recovered} questions={recovered_questions} "
          f"still_unreadable={len(still_unreadable)}")


if __name__ == "__main__":
    main()
