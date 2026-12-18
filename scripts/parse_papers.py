"""Parse every downloaded question paper into structured JSON.

Writes per-paper JSON to data/processed/papers/ and a summary report.
Run: python scripts/parse_papers.py
"""

import json
import sys
from dataclasses import asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingestion.downloader import load_manifest  # noqa: E402
from ingestion.question_parser import parse_paper_pdf  # noqa: E402

OUT_DIR = Path(__file__).resolve().parents[1] / "data" / "processed" / "papers"


def main() -> None:
    manifest = load_manifest()
    docs = [d for d in manifest["documents"] if d["document_type"] == "question_paper"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    force = "--force" in sys.argv
    done = set()
    if not force:
        for f in OUT_DIR.glob("*.json"):
            try:
                done.add(json.loads(f.read_text()).get("source_checksum"))
            except Exception:
                continue
    summary = []
    for doc in docs:
        if doc["checksum_sha256"] in done:
            continue
        path = Path(doc["file_path"])
        if not path.exists():
            print(f"MISSING FILE {path}")
            continue
        try:
            parsed = parse_paper_pdf(path)
        except Exception as exc:
            print(f"FAILED {path.name}: {exc}")
            summary.append({"file": path.name, "error": str(exc)})
            continue
        payload = asdict(parsed)
        payload.update({
            "source_url": doc["url"],
            "source_organization": doc["source_organization"],
            "source_checksum": doc["checksum_sha256"],
            "metadata_exam_year": doc["exam_year"],
            "metadata_exam_month": doc["exam_month"],
            "metadata_exam_type": doc["exam_type"],
            "subject_code_expected": doc["subject_code"],
            "subject_name_expected": doc["subject_name"],
            "scheme": doc["scheme"],
            "branch_applicability": doc["branch_applicability"],
        })
        (OUT_DIR / f"{doc['checksum_sha256'][:16]}.json").write_text(
            json.dumps(payload, indent=2)
        )
        part_a = sum(1 for q in parsed.questions if q.section == "Part A")
        part_b = sum(1 for q in parsed.questions if q.section == "Part B")
        summary.append({
            "file": path.name,
            "subject_code": parsed.subject_code,
            "questions": len(parsed.questions),
            "part_a": part_a,
            "part_b": part_b,
            "quality": parsed.text_quality,
            "flags": parsed.review_flags,
            "missing_marks": sum(1 for q in parsed.questions if q.marks is None),
        })
        print(f"{path.name:36} q={len(parsed.questions):3d} A={part_a:2d} B={part_b:2d} "
              f"quality={parsed.text_quality:10} flags={parsed.review_flags}")
    report = Path(__file__).resolve().parents[1] / "data" / "processed" / "parse-report.json"
    report.write_text(json.dumps(summary, indent=2))
    print(f"\nParsed {len([s for s in summary if 'error' not in s])} papers -> {report}")


if __name__ == "__main__":
    main()
