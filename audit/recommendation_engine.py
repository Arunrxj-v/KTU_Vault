"""Conservative, evidence-aware YouTube recommendation ranking and audit helpers.

Metadata and title matches never qualify for publication. Transcript or chapter
content is required to clear the configurable publish threshold.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import UTC, datetime
from urllib.parse import parse_qs, urlparse

WEIGHTS = {"teaching": .30, "relevance": .25, "correctness": .20,
           "completeness": .15, "exam_usefulness": .10}
THRESHOLDS = {"EXCELLENT": 90, "GOOD": 75, "ACCEPTABLE": 60,
              "POOR": 40, "REJECTED": 0}
PUBLISH_MINIMUM = 75


def canonical_video_id(url: str | None) -> str | None:
    if not url:
        return None
    try:
        parsed = urlparse(url)
    except ValueError:
        return None
    host = (parsed.hostname or "").lower()
    value = parse_qs(parsed.query).get("v", [None])[0] if host in {"youtube.com", "www.youtube.com", "m.youtube.com"} else None
    if host in {"youtu.be", "www.youtu.be"}:
        value = parsed.path.strip("/").split("/")[0]
    elif host in {"youtube.com", "www.youtube.com", "m.youtube.com"} and not value:
        parts = parsed.path.strip("/").split("/")
        if len(parts) == 2 and parts[0] in {"embed", "shorts", "live"}:
            value = parts[1]
    return value if value and re.fullmatch(r"[A-Za-z0-9_-]{11}", value) else None


def timestamp_url(video_id: str, seconds: int | None) -> str:
    base = f"https://www.youtube.com/watch?v={video_id}"
    return base + (f"&t={max(0, int(seconds))}s" if seconds is not None else "")


def classify_question(question: dict) -> str:
    text = (question.get("question_text") or "").lower()
    kind = (question.get("question_type") or "").lower()
    if question.get("has_figure") or any(x in text for x in ("draw", "diagram", "illustrate", "architecture")):
        return "diagram"
    if any(x in text for x in ("compare", "differentiate", "distinguish")):
        return "comparison"
    if any(x in text for x in ("algorithm", "procedure", "steps")) or "algorithm" in kind:
        return "algorithm"
    if any(x in text for x in ("calculate", "solve", "find the", "compute", "numerical")) or "numer" in kind:
        return "numerical"
    if any(x in text for x in ("write a program", "implement", "code", "programming")) or "program" in kind:
        return "programming"
    if any(x in text for x in ("define", "what is")) and (question.get("marks") or 0) <= 3:
        return "definition"
    if (question.get("marks") or 0) >= 7 or any(x in text for x in ("explain", "discuss", "describe")):
        return "long_answer"
    return "theory"


def search_queries(question: dict, subject_code: str = "", module_title: str = "") -> list[str]:
    topic = (question.get("topic") or "").strip()
    prompt = re.sub(r"^\s*(?:marks\b\s*[:.-]?\s*)+", "", question.get("question_text") or "", flags=re.I)
    # Strip table-header/marks-column leaks and leading numeric tokens from OCR prompt text.
    prompt = re.sub(r"^\s*(?:\d{1,2}\s+)?(?:marks?\s+)?(?=\S)", "", prompt, flags=re.I)
    prompt = re.sub(r"^(?:list|state|name|mention|give)\s+(?:any\s+)?(?:\d+|two|three|four|five|six)\s+", "", prompt, flags=re.I)
    prompt = re.sub(r"^(?:what\s+is|what\s+are|define|explain|describe|discuss|why|how)\s+", "", prompt, flags=re.I)
    concept = (topic or prompt).strip(" .?:").strip()
    kind = classify_question(question)
    detail = {"numerical": "worked example solved problem", "algorithm": "step by step worked example",
              "diagram": "diagram explained", "comparison": "comparison explained",
              "programming": "code implementation demonstration", "long_answer": "detailed lecture"}.get(kind, "concept explanation")
    base = " ".join(x for x in (concept, module_title, subject_code) if x).strip()
    return list(dict.fromkeys((f"{concept} {detail}", f"{base} KTU lecture", f"{base} Malayalam lecture",
                               f"{base} English lecture")))


def _tokens(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9+#-]{3,}", (text or "").lower())
            if t not in {"the", "and", "for", "with", "from", "explain", "describe", "discuss"}}


@dataclass
class Assessment:
    score: int | None
    quality: str
    evidence_level: str
    publishable: bool
    reason: str
    relevant_timestamp: int | None = None
    dimensions: dict[str, int] = field(default_factory=dict)


def assess(question: dict, candidate: dict) -> Assessment:
    """Score candidate using accessible transcript/chapter evidence only."""
    if candidate.get("availability") in {"unavailable", "private", "deleted"}:
        return Assessment(None, "REJECTED", "UNVERIFIABLE", False, "Video is unavailable.")
    transcript = candidate.get("transcript_text") or candidate.get("transcript")
    chapters = candidate.get("chapters") or []
    if isinstance(transcript, list):
        transcript = " ".join(str(x.get("text", "")) if isinstance(x, dict) else str(x) for x in transcript)
    if transcript and str(transcript).strip():
        evidence, content = "TRANSCRIPT_VERIFIED", str(transcript)
    elif chapters:
        evidence = "CHAPTER_VERIFIED"
        content = " ".join(str(c.get("title", "")) for c in chapters if isinstance(c, dict))
    else:
        return Assessment(None, "UNVERIFIABLE", "METADATA_ONLY", False,
                          "Title and description cannot verify teaching quality.")
    lower = content.lower()
    title = (candidate.get("title") or "").lower()
    qtokens = _tokens(" ".join(filter(None, [question.get("topic"), question.get("question_text")]))
    )
    ctokens = _tokens(content)
    overlap = len(qtokens & ctokens) / max(1, len(qtokens))
    typ = classify_question(question)
    demonstration = {"numerical": ("example", "solve", "calculation", "problem"),
                     "algorithm": ("step", "example", "iteration", "algorithm"),
                     "diagram": ("diagram", "architecture", "figure", "draw"),
                     "programming": ("code", "implement", "program", "function"),
                     "comparison": ("compare", "difference", "versus", "comparison")}.get(typ, ("example", "because", "therefore"))
    topic_hit = bool(qtokens & ctokens)
    if not topic_hit:
        return Assessment(0, "REJECTED", evidence, False, "Accessible content has no question-concept overlap.")
    algorithm_signatures = {
        "dijkstra": r"shortest path|relax|tentative distance|nearest node",
        "binary search": r"midpoint|middle element|half the|search interval",
        "bubble sort": r"adjacent|neighbouring|neighboring|swap",
    }
    requested = [signature for name, signature in algorithm_signatures.items()
                 if name in (question.get("question_text") or "").lower()]
    if typ == "algorithm" and any(not re.search(signature, lower) for signature in requested):
        return Assessment(0, "REJECTED", evidence, False,
                          "Accessible content omits the defining steps of the requested algorithm.")
    dimensions = {
        "teaching": min(100, 30 + min(4, len(re.findall(r"\b(first|then|therefore|because|example|step|next)\b", lower))) * 12),
        "relevance": round(overlap * 100),
        "correctness": 70 if len(ctokens) >= 30 else 45,
        "completeness": min(100, round(len(ctokens) / (50 if (question.get("marks") or 0) >= 7 else 25) * 100)),
        "exam_usefulness": 55 + (25 if any(x in lower for x in demonstration) else 0) + (10 if "exam" in lower or "ktu" in title else 0),
    }
    score = round(sum(dimensions[k] * WEIGHTS[k] for k in WEIGHTS))
    quality = next(label for label, threshold in THRESHOLDS.items() if score >= threshold)
    publishable = score >= PUBLISH_MINIMUM and evidence in {"TRANSCRIPT_VERIFIED", "CHAPTER_VERIFIED"}
    return Assessment(score, quality, evidence, publishable,
                      f"{evidence.lower().replace('_', ' ')} supports concept overlap and {typ} requirements.",
                      dimensions=dimensions)


def rank_candidates(question: dict, candidates: list[dict]) -> list[tuple[dict, Assessment]]:
    """Rank candidates per question and collapse duplicate canonical IDs."""
    unique = {}
    for candidate in candidates:
        vid = canonical_video_id(candidate.get("url") or candidate.get("webpage_url")) or candidate.get("video_id")
        if not vid or vid in unique:
            continue
        unique[vid] = candidate
    ranked = [(candidate, assess(question, candidate)) for candidate in unique.values()]
    return sorted(ranked, key=lambda pair: (pair[1].publishable, pair[1].score or -1), reverse=True)


def cache_is_valid(record: dict, now: datetime | None = None, max_age_days: int = 30) -> bool:
    try:
        checked = datetime.fromisoformat(record["last_checked"].replace("Z", "+00:00"))
    except (KeyError, ValueError, TypeError):
        return False
    now = now or datetime.now(UTC)
    return checked.tzinfo is not None and 0 <= (now - checked).total_seconds() < max_age_days * 86400
