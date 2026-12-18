"""Discovery adapter for the PrepKTU public question-paper archive.

The archive groups papers by scheme / branch / semester and lists regular and
supplementary papers separately. We only follow publicly accessible links.
"""

import re
from dataclasses import dataclass, field
from urllib.parse import unquote

import httpx
from bs4 import BeautifulSoup

from ingestion.config import USER_AGENT

PDF_URL = re.compile(r"files\.prepktu\.in[^\"']+?\.pdf")
MONTHS = {
    "january": "January", "february": "February", "march": "March",
    "april": "April", "may": "May", "june": "June", "july": "July",
    "august": "August", "september": "September", "october": "October",
    "november": "November", "december": "December",
}


@dataclass
class PaperLink:
    url: str
    filename: str
    exam_type: str  # Regular | Supplementary
    exam_month: str | None
    exam_year: int | None


@dataclass
class SubjectPage:
    subject_code: str
    subject_name: str | None
    page_url: str
    papers: list[PaperLink] = field(default_factory=list)


def _parse_filename(url: str) -> tuple[str | None, int | None]:
    name = unquote(url.rsplit("/", 1)[-1])
    m = re.match(r"(\d{4})-([a-z]+)-", name)
    if not m:
        return None, None
    return MONTHS.get(m.group(2)), int(m.group(1))


def discover_subject_page(url: str, client: httpx.Client | None = None) -> SubjectPage:
    own = client is None
    client = client or httpx.Client(follow_redirects=True, timeout=45,
                                   headers={"User-Agent": USER_AGENT})
    try:
        response = client.get(url)
        response.raise_for_status()
        html = response.text
    finally:
        if own:
            client.close()

    soup = BeautifulSoup(html, "lxml")
    title = soup.title.get_text(strip=True) if soup.title else ""
    code_match = re.search(r"\b([A-Z]{3}\s?\d{3})\b", title)
    code = code_match.group(1).replace(" ", "") if code_match else "UNKNOWN"
    name_match = re.search(r"\|[^|]*?([A-Za-z][A-Za-z &.,\-]+)\s*$", title)
    name = name_match.group(1).strip() if name_match else None

    # Split the page text at the Regular / Supplementary headings so each PDF
    # link is labelled with the section it appears under.
    text = str(soup)
    first_regular = text.find("Regular")
    first_supp = text.find("Supplementary")
    marks = sorted((p, label) for p, label in
                   ((first_regular, "Regular"), (first_supp, "Supplementary")) if p >= 0)

    def label_at(position: int) -> str:
        current = "Unknown"
        for pos, label in marks:
            if pos <= position:
                current = label
        return current

    seen = set()
    papers: list[PaperLink] = []
    for m in PDF_URL.finditer(html):
        url_pdf = "https://" + unquote(m.group())
        if url_pdf in seen:
            continue
        seen.add(url_pdf)
        month, year = _parse_filename(url_pdf)
        papers.append(PaperLink(
            url=url_pdf,
            filename=unquote(url_pdf.rsplit("/", 1)[-1]),
            exam_type=label_at(m.start()),
            exam_month=month,
            exam_year=year,
        ))
    return SubjectPage(subject_code=code, subject_name=name, page_url=url, papers=papers)


if __name__ == "__main__":
    import sys

    page = discover_subject_page(sys.argv[1])
    print(page.subject_code, page.subject_name)
    for p in page.papers:
        print(f"  {p.exam_type:14} {p.exam_month} {p.exam_year}  {p.url}")
