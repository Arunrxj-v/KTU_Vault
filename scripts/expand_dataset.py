"""Expand the question-paper archive for every subject already in the registry.

For each registered subject code, finds its PrepKTU page across CSE semesters S1-S8
and downloads only supplementary papers that are not already in the manifest.
Regular papers are left alone; the platform is supplementary-exam focused.
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ingestion.config import USER_AGENT  # noqa: E402
from ingestion.downloader import download, load_manifest, raw_destination  # noqa: E402
from ingestion.prepktu_source import discover_subject_page  # noqa: E402
import httpx  # noqa: E402

BRANCH = "cse"
SCHEME = "2019"


def registered_subject_codes() -> dict[str, str]:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "backend"))
    from sqlalchemy import select

    from app.db import SessionLocal
    from app.models import Subject

    with SessionLocal() as db:
        return {s.code: s.name for s in db.scalars(select(Subject))}


def discover_subject_pages(codes: set[str]) -> dict[str, tuple[str, int]]:
    """Map subject code -> (page url, semester) by scanning semester index pages."""
    found: dict[str, tuple[str, int]] = {}
    with httpx.Client(follow_redirects=True, timeout=45,
                      headers={"User-Agent": USER_AGENT}) as client:
        for semester in range(1, 9):
            url = f"https://prepktu.in/papers/{BRANCH}/s{semester}"
            try:
                html = client.get(url).text
            except httpx.HTTPError:
                continue
            for match in re.finditer(rf"/papers/{BRANCH}/s{semester}/([a-z0-9]+)", html):
                slug = match.group(1)
                # subject pages are slugs like cst303; index also links branch pages
                if not re.fullmatch(r"[a-z]{2,4}\d{3}", slug):
                    continue
                code = slug.upper()
                if code in codes and code not in found:
                    found[code] = (f"https://prepktu.in/papers/{BRANCH}/s{semester}/{slug}",
                                   semester)
    return found


def main() -> None:
    subjects = registered_subject_codes()
    print(f"registered subjects: {len(subjects)}")
    pages = discover_subject_pages(set(subjects))
    print(f"found archive pages for {len(pages)} subjects")
    known_urls = {d["url"] for d in load_manifest()["documents"]}
    downloaded = skipped = 0
    for code, (url, semester) in sorted(pages.items()):
        try:
            page = discover_subject_page(url)
        except Exception as exc:  # noqa: BLE001
            print(f"  {code}: failed to read page ({exc})")
            continue
        supplementary = [p for p in page.papers if p.exam_type == "Supplementary"]
        if not supplementary:
            print(f"  {code}: no supplementary papers")
            continue
        for paper in supplementary:
            if paper.url in known_urls:
                skipped += 1
                continue
            dest = raw_destination(SCHEME, BRANCH, semester, code.lower(), paper.filename)
            doc = download(
                paper.url,
                source_organization="PrepKTU (community archive)",
                destination=dest,
                scheme=SCHEME,
                subject_code=code,
                subject_name=subjects.get(code),
                exam_year=paper.exam_year,
                exam_month=paper.exam_month,
                exam_type=paper.exam_type,
                document_type="question_paper",
                branch_applicability=[BRANCH],
                redistribution_status="unknown",
                notes=f"Discovered on {url}",
            )
            downloaded += 1
            print(f"  {code} S{semester} {paper.exam_month} {paper.exam_year}: saved")
    print(f"downloaded={downloaded} already-known={skipped}")


if __name__ == "__main__":
    main()
