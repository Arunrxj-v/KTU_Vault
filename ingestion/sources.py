"""Registry of approved, legally accessible academic sources.

Each source records what it provides, how it is accessed and its reliability tier.
Only publicly accessible content is listed. Nothing here bypasses access controls.
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Source:
    key: str
    name: str
    organization: str
    url: str
    provides: tuple[str, ...]
    access: str  # "public_html" | "public_pdf" | "manual"
    reliability: str  # "official" | "official_mirror" | "community"
    notes: str = ""
    robots_checked: bool = False
    license_note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


SOURCES: dict[str, Source] = {}


def register(source: Source) -> Source:
    SOURCES[source.key] = source
    return source


register(Source(
    key="ktu_official",
    name="APJ Abdul Kalam Technological University",
    organization="APJ Abdul Kalam Technological University",
    url="https://ktu.edu.in/",
    provides=("schemes", "regulations", "syllabi", "exam_calendars"),
    access="public_html",
    reliability="official",
    notes="Official university portal. Some document URLs are served through a JS app; "
          "only directly accessible public documents are ingested.",
    license_note="University documents are publicly accessible; copyright remains with KTU.",
    tags=("ktu",),
))

register(Source(
    key="prepktu",
    name="PrepKTU question paper archive",
    organization="PrepKTU (community archive)",
    url="https://prepktu.in/papers/cse/s5",
    provides=("question_papers",),
    access="public_pdf",
    reliability="community",
    notes="Publicly downloadable KTU question papers, grouped by scheme/branch/semester. "
          "Used as a discovery index; papers are preserved with source URLs.",
    license_note="Question papers are KTU examination documents redistributed publicly. "
                 "Redistribution status recorded per document as 'unknown' pending confirmation.",
    tags=("ktu", "question_papers"),
))

register(Source(
    key="ktu_affiliated_college",
    name="Rajiv Gandhi Institute of Technology (KTU-affiliated)",
    organization="Rajiv Gandhi Institute of Technology, Kottayam",
    url="https://www.riet.net.in/",
    provides=("syllabi",),
    access="public_pdf",
    reliability="official_mirror",
    notes="College site mirroring the official KTU 2019 CSE S5/S6 curriculum PDF.",
    license_note="Mirrors official KTU curriculum; copyright remains with KTU.",
    tags=("ktu", "syllabus"),
))


def get_source(key: str) -> Source:
    if key not in SOURCES:
        raise KeyError(f"Unknown source '{key}'. Known: {sorted(SOURCES)}")
    return SOURCES[key]
