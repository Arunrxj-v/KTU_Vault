"""Download the CSE S5 supplementary-paper slice from the PrepKTU archive.

Usage: python scripts/download_dataset.py [--scheme 2019] [--branch cse] [--semester 5]
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingestion.downloader import download, load_manifest, raw_destination  # noqa: E402
from ingestion.prepktu_source import discover_subject_page  # noqa: E402

SUBJECTS = {
    "cst301": "Formal Languages and Automata Theory",
    "cst303": "Computer Networks",
    "cst305": "System Software",
    "cst307": "Microprocessors and Microcontrollers",
    "cst309": "Management of Software Systems",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--scheme", default="2019")
    parser.add_argument("--branch", default="cse")
    parser.add_argument("--semester", type=int, default=5)
    parser.add_argument("--only-supplementary", action="store_true", default=True)
    parser.add_argument("--subjects", nargs="*", default=list(SUBJECTS))
    args = parser.parse_args()

    for subject_code in args.subjects:
        page_url = (
            f"https://prepktu.in/papers/{args.branch}/s{args.semester}/{subject_code}"
        )
        page = discover_subject_page(page_url)
        print(f"{page.subject_code}: {len(page.papers)} papers discovered")
        known_urls = {d["url"] for d in load_manifest()["documents"]}
        for paper in page.papers:
            if args.only_supplementary and paper.exam_type != "Supplementary":
                continue
            if paper.url in known_urls:
                print(f"  {paper.exam_month} {paper.exam_year} {paper.exam_type}: already collected")
                continue
            dest = raw_destination(
                args.scheme, args.branch, args.semester, subject_code, paper.filename
            )
            doc = download(
                paper.url,
                source_organization="PrepKTU (community archive)",
                destination=dest,
                scheme=args.scheme,
                subject_code=page.subject_code,
                subject_name=SUBJECTS.get(subject_code),
                exam_year=paper.exam_year,
                exam_month=paper.exam_month,
                exam_type=paper.exam_type,
                document_type="question_paper",
                branch_applicability=[args.branch],
                redistribution_status="unknown",
                notes=f"Discovered on {page_url}",
            )
            marker = "DUPLICATE of " + doc.duplicate_of if doc.duplicate_of else "saved"
            print(f"  {paper.exam_month} {paper.exam_year} {paper.exam_type}: {marker}")


if __name__ == "__main__":
    main()
