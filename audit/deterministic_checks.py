#!/usr/bin/env python3
"""Stage A: exhaustive deterministic validation of the KTU Vault.

Scans ALL questions, answers, papers, subjects, syllabi, question images,
source PDFs and ``data/question-topic-videos.json``. Production PostgreSQL is
opened in a READ ONLY transaction; no LLM or YouTube network calls are made and
no proposed correction is auto-applied.

Outputs (compact JSONL / JSON under ``audit/``):
    QUESTION_RESULTS.jsonl   one record per question (58,355)
    ANSWER_RESULTS.jsonl     one record per answer + MISSING_ANSWER per unanswered question
    VIDEO_RESULTS.jsonl      one record per question-video association (29,071)
    PROPOSED_FIXES.jsonl     concrete, unapplied suggestions for deterministic issues
    CHECKPOINT.json          stage status, counters, batch config, per-subject progress
    RESULT_CACHE.jsonl       content-hash cache (engine)
    ERRORS.jsonl             structured errors (engine; empty when clean)
    USAGE_LOG.jsonl          usage tracking skeleton (engine; zero LLM calls)

Usage:
    .venv/bin/python audit/deterministic_checks.py [--batch-size 1000] [--concurrency 2]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlparse

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "audit"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from sqlalchemy import text  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from audit_engine import (  # noqa: E402
    AUDIT_DIR,
    DEFAULT_MODEL,
    AuditEngine,
    EngineConfig,
    content_hash,
    load_jsonl,
)

DATA_DIR = PROJECT_ROOT / "data"
FIGURES_DIR = DATA_DIR / "extracted-figures"
QTV_PATH = DATA_DIR / "question-topic-videos.json"
YC_PATH = DATA_DIR / "youtube-classes.json"
INVENTORY_PATH = AUDIT_DIR / "INVENTORY.json"

YT_ID_RE = re.compile(r"(?:[?&]v=|youtu\.be/|/embed/)([A-Za-z0-9_-]{11})")
YT_HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be", "www.youtu.be"}
OCR_FLAG_RE = re.compile(r"ocr|split_from_merged", re.I)
PAPER_OCR_FLAG_RE = re.compile(r"^ocr", re.I)
LOW_OCR_CONFIDENCE = 0.8
VALID_QNUM_RE = re.compile(r"^(\d{1,3})[a-zA-Z]?$")
SUB_MARKER_RE = re.compile(r"(?:^|[\s;:])\(?([a-d])\)[\s.:]")
NORM_WS_RE = re.compile(r"\s+")
CONTENT_WORD_RE = re.compile(r"[a-z]{4,}")
GARBAGE_WORD_RE = re.compile(
    r"[\ufffd\u25a1€]|\*t\*|\*\*|\b(?:Morks|PARf|Modute|l0|I I|W2t|ffi)\b", re.I
)
PLACEHOLDER_RE = re.compile(
    r"(?i)(?:\b(?:todo|tbd|placeholder|lorem ipsum|insert answer|answer not found)\b"
    r"|\b(?:unable to generate|cannot generate|not available|coming soon|no answer provided)\b"
    r"|^\s*(?:n/?a|none|unknown)\s*$)",
    re.M,
)
TOO_SHORT_CHARS = 150
MIN_DUPLICATE_QTEXT_CHARS = 20

STOPWORDS = frozenset(
    """
    the a an and or of to in for is are was were be been being with on at by from as it its
    this that these those what which who how why when where do does did can could should would
    will shall may might must explain describe discuss define state list give write find
    calculate determine compare distinguish between various steps involved different types
    following about using use any two three four six all not no than then also into over under
    such same each other more most module ktu lecture part question answer marks
    """.split()
)

FIX_ACTIONS: dict[str, tuple[str, str]] = {
    # code -> (severity, concrete suggested action; never auto-applied)
    "MISSING_ANSWER": ("high", "Generate an answer and route to Stage C verification; do not mark as verified."),
    "EMPTY_ANSWER": ("high", "Regenerate empty answer content and verify against source PDF."),
    "MISSING_MARKS": ("medium", "Infer marks from paper instructions/structure and confirm against source PDF."),
    "UNCERTAIN_MARKS": ("low", "Confirm inferred/uncertain marks against the marks label in the source PDF."),
    "DUPLICATE_QUESTION_NUMBER": ("medium", "Disambiguate question_number using subquestion/choice_group or re-extract from PDF."),
    "INVALID_QUESTION_NUMBER": ("high", "Re-extract a valid question number from the source PDF."),
    "DUPLICATE_QUESTION_TEXT": ("medium", "Review duplicated question text; split OCR duplication or merge into semantic cluster."),
    "MISSING_QUESTION_IMAGE": ("high", "Recrop the question figure from the source PDF or clear has_figure after review."),
    "FIGURE_FLAG_MISMATCH": ("low", "Reconcile question.has_figure with question_figures rows."),
    "MISSING_SOURCE_PDF": ("high", "Relink paper to an existing question_paper source_document or restore missing PDF."),
    "OCR_ARTIFACT": ("high", "Correct OCR text from the source PDF crop before Stage B/C."),
    "MULTI_QUESTION_MERGED": ("high", "Split merged multi-question text into distinct rows with subquestion labels."),
    "INCOMPLETE_MATH_EXPRESSION": ("high", "Repair truncated/unbalanced math expression from the source PDF figure."),
    "INVALID_DB_RELATIONSHIP": ("high", "Repair broken foreign-key relationship in a reviewed, backed-up migration."),
    "PLACEHOLDER_ANSWER": ("high", "Replace placeholder answer text and verify against source PDF/topic."),
    "TOO_SHORT_ANSWER": ("medium", "Expand overly short answer or confirm it fully answers the question in Stage C."),
    "DUPLICATE_ANSWER_TEXT": ("medium", "Review hash-identical answers for copy/paste errors or valid repeated questions."),
    "URL_INVALID": ("high", "Replace invalid YouTube URL with a canonical watch URL and re-run Stage D."),
    "DUPLICATE_VIDEO_ID": ("low", "Review repeated canonical video ID; keep only associations with matching topics."),
    "PRESCREEN_ZERO_OVERLAP": ("medium", "Prioritise this association in Stage D metadata/transcript relevance check."),
    "PAPER_NON_Q_SOURCE_DOC": ("medium", "Relink paper to a question_paper source document or correct document_type."),
    "PAPER_PARSER_FLAGS": ("low", "Verify paper structure/part counts and marks against the source PDF."),
    "SYLLABUS_EMPTY_MODULE": ("medium", "Populate empty syllabus module content from the official syllabus PDF."),
    "SUBJECT_NO_CURRICULUM_MAPPING": ("low", "Add curriculum mapping or mark subject as inactive."),
    "SUBJECT_NO_SYLLABUS": ("low", "Attach official syllabus record to the subject."),
    "ORPHAN_REFERENCE": ("high", "Repair orphaned foreign-key reference in a reviewed, backed-up migration."),
}


def norm_ws(text: str | None) -> str:
    return NORM_WS_RE.sub(" ", (text or "").strip())


def norm_key(text: str | None) -> str:
    return norm_ws(text).lower()


def content_words(text: str | None) -> set[str]:
    return {
        word for word in CONTENT_WORD_RE.findall((text or "").lower())
        if word not in STOPWORDS
    }


def stable_hash16(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]


def yt_video_id(url: str | None) -> str | None:
    match = YT_ID_RE.search(url or "")
    return match.group(1) if match else None


def url_is_valid_youtube(url: str | None) -> bool:
    if not url:
        return False
    try:
        parsed = urlparse(url)
    except ValueError:
        return False
    return (
        parsed.scheme in {"http", "https"}
        and (parsed.hostname or "").lower() in YT_HOSTS
        and yt_video_id(url) is not None
    )


def resolve_figure_path(file_path: str) -> Path:
    raw = (file_path or "").split("?", 1)[0].split("#", 1)[0]
    if raw.startswith("/figures/"):
        return FIGURES_DIR / raw[len("/figures/") :]
    path = Path(raw)
    return path if path.is_absolute() else PROJECT_ROOT / path


def resolve_source_path(file_path: str) -> Path:
    path = Path(file_path or "")
    return path if path.is_absolute() else PROJECT_ROOT / path


def math_issue_reasons(text: str) -> list[str]:
    """Conservative, deterministic signals of truncated/unbalanced math."""
    reasons: list[str] = []
    if text.count("$") % 2:
        reasons.append("odd_dollar")
    if text.count("\\(") != text.count("\\)"):
        reasons.append("unbalanced_paren_math")
    begins = Counter(re.findall(r"\\begin\{([a-zA-Z*]+)\}", text))
    ends = Counter(re.findall(r"\\end\{([a-zA-Z*]+)\}", text))
    if begins != ends:
        reasons.append("unbalanced_latex_env")
    if text.count("\\left") != text.count("\\right"):
        reasons.append("unbalanced_left_right")
    if re.search(r"(?:[=+\-*/^,:]|\\\\)\s*$", text.strip()):
        reasons.append("trailing_operator")
    for segment in re.findall(r"\$([^$]+)\$", text):
        if segment.count("{") != segment.count("}"):
            reasons.append("unbalanced_braces")
            break
    return reasons


def ocr_text_artifact_reasons(text: str) -> list[str]:
    reasons: list[str] = []
    if any(ch in text for ch in ("\ufffd", "\u25a1", "€")):
        reasons.append("replacement_or_glyph")
    if re.search(r"\*t\*|\*\*|\b(?:Morks|PARf|Modute|l0|I I|W2t|ffi)\b", text, re.I):
        reasons.append("garbled_word")
    return reasons


def merged_subquestion_markers(text: str) -> list[str]:
    return sorted({m.lower() for m in SUB_MARKER_RE.findall(text or "")})


def prescreen_bucket(matches: int, coverage: float) -> str:
    if matches >= 4 and coverage >= 0.30:
        return "HIGH"
    if matches >= 2 and coverage >= 0.15:
        return "MEDIUM"
    if matches >= 1:
        return "LOW"
    return "NONE"


@dataclass
class Snapshot:
    """Read-only snapshot of DB tables and local JSON/file state."""

    schemes: dict[int, tuple] = field(default_factory=dict)
    branches: dict[int, tuple] = field(default_factory=dict)
    semesters: dict[int, tuple] = field(default_factory=dict)
    subjects: dict[int, tuple] = field(default_factory=dict)
    mappings: dict[int, set[int]] = field(default_factory=dict)
    syllabi: dict[int, tuple] = field(default_factory=dict)
    modules: list[tuple] = field(default_factory=list)
    subject_modules: dict[int, list[tuple]] = field(default_factory=dict)
    topics_count: int = 0
    source_docs: dict[int, tuple] = field(default_factory=dict)
    source_exists: dict[int, bool] = field(default_factory=dict)
    papers: dict[int, tuple] = field(default_factory=dict)
    paper_parser_flags: dict[int, list[str]] = field(default_factory=dict)
    questions: dict[int, dict] = field(default_factory=dict)
    figures_by_question: dict[int, list[tuple]] = field(default_factory=dict)
    question_has_image: set[int] = field(default_factory=set)
    answers: list[tuple] = field(default_factory=list)
    answers_by_question: dict[int, list[tuple]] = field(default_factory=dict)
    semantic_clusters: dict[int, tuple] = field(default_factory=dict)
    review_jobs: list[tuple] = field(default_factory=list)
    qtv: dict[str, dict] = field(default_factory=dict)
    qtv_declared_mapped: int | None = None
    yc: dict[str, dict] = field(default_factory=dict)

    # derived indexes
    question_paper: dict[int, int] = field(default_factory=dict)
    question_subject: dict[int, int] = field(default_factory=dict)
    question_scheme: dict[int, str] = field(default_factory=dict)
    question_code: dict[int, str] = field(default_factory=dict)
    question_key: dict[int, str] = field(default_factory=dict)
    question_tokens: dict[int, set[str]] = field(default_factory=dict)
    paper_missing_pdf: set[int] = field(default_factory=set)
    ocr_review_job_qids: set[int] = field(default_factory=set)
    duplicate_qnum_keys: set[tuple] = field(default_factory=set)
    duplicate_qtext_hashes: set[str] = field(default_factory=set)
    qtext_norm_hash: dict[int, str] = field(default_factory=dict)
    answer_norm_hash: dict[int, str] = field(default_factory=dict)
    answer_dedup_groups: dict[str, list[int]] = field(default_factory=dict)
    video_id_counts: Counter = field(default_factory=Counter)
    invalid_question_ids: dict[int, list[str]] = field(default_factory=dict)


def load_snapshot() -> Snapshot:
    snap = Snapshot()
    with SessionLocal() as db:
        # Hard DB-level guarantee: any accidental write is rejected by PostgreSQL.
        db.execute(text("SET TRANSACTION READ ONLY"))

        snap.schemes = {r[0]: (r[1], r[2]) for r in db.execute(text("SELECT id, code, name FROM schemes"))}
        snap.branches = {r[0]: (r[1], r[2]) for r in db.execute(text("SELECT id, code, name FROM branches"))}
        snap.semesters = {r[0]: r[1] for r in db.execute(text("SELECT id, number FROM semesters"))}
        snap.subjects = {
            r[0]: (r[1], r[2], r[3])
            for r in db.execute(text("SELECT id, scheme_id, code, name FROM subjects ORDER BY id"))
        }
        mappings: dict[int, set[int]] = defaultdict(set)
        for sid, bid, semid in db.execute(text("SELECT subject_id, branch_id, semester_id FROM curriculum_mappings")):
            mappings[sid].add(bid)
        snap.mappings = dict(mappings)

        snap.syllabi = {
            r[0]: r[1:]
            for r in db.execute(
                text("SELECT id, subject_id, source_document_id, official_url, verification_status FROM syllabi ORDER BY id")
            )
        }
        snap.modules = db.execute(
            text("SELECT id, syllabus_id, number, title, content FROM modules ORDER BY syllabus_id, number")
        ).all()
        by_syllabus: dict[int, list[tuple]] = defaultdict(list)
        for mod in snap.modules:
            by_syllabus[mod[1]].append(mod)
        snap.subject_modules = {
            syl_id: mods
            for syl_id, mods in by_syllabus.items()
        }
        snap.topics_count = int(db.scalar(text("SELECT count(*) FROM topics")) or 0)

        snap.source_docs = {
            r[0]: r[1:]
            for r in db.execute(
                text("SELECT id, file_path, document_type, checksum_sha256 FROM source_documents ORDER BY id")
            )
        }
        for doc_id, row in snap.source_docs.items():
            snap.source_exists[doc_id] = bool(row[0]) and resolve_source_path(row[0]).is_file()

        snap.papers = {
            r[0]: r[1:]
            for r in db.execute(
                text(
                    "SELECT id, subject_id, source_document_id, exam_year, exam_month, "
                    "exam_type, max_marks, structure, verification_status "
                    "FROM examination_papers ORDER BY id"
                )
            )
        }
        for pid, row in snap.papers.items():
            structure = row[6] or {}
            if isinstance(structure, dict):
                snap.paper_parser_flags[pid] = [
                    str(flag) for flag in (structure.get("parser_flags") or [])
                ]
            doc_id = row[1]
            if doc_id is None or not snap.source_exists.get(doc_id, False):
                snap.paper_missing_pdf.add(pid)

        snap.semantic_clusters = {
            r[0]: r[1:]
            for r in db.execute(text("SELECT id, subject_id, label, canonical_question_id FROM semantic_clusters"))
        }
        snap.review_jobs = db.execute(
            text("SELECT entity_type, entity_id, reason, status FROM content_review_jobs")
        ).all()
        snap.ocr_review_job_qids = {
            int(entity_id)
            for entity_type, entity_id, reason, _status in snap.review_jobs
            if entity_type == "question" and reason and "ocr" in reason.lower()
        }

        for row in db.execute(
            text(
                "SELECT id, paper_id, section, question_number, subquestion, choice_group, "
                "question_text, marks, module_number, topic, question_type, has_figure, "
                "source_page, verification_status, review_flags, question_hash, "
                "semantic_cluster_id, ocr_confidence FROM questions ORDER BY id"
            )
        ):
            qid = row[0]
            snap.questions[qid] = {
                "id": qid,
                "paper_id": row[1],
                "section": row[2],
                "question_number": row[3],
                "subquestion": row[4],
                "choice_group": row[5],
                "question_text": row[6] or "",
                "marks": row[7],
                "module_number": row[8],
                "topic": row[9],
                "question_type": row[10],
                "has_figure": bool(row[11]),
                "source_page": row[12],
                "verification_status": row[13],
                "review_flags": row[14] or [],
                "question_hash": row[15],
                "semantic_cluster_id": row[16],
                "ocr_confidence": row[17],
            }
            paper = snap.papers.get(row[1])
            if paper:
                snap.question_paper[qid] = row[1]
                snap.question_subject[qid] = paper[0]
                scheme_row = snap.subjects.get(paper[0])
                if scheme_row:
                    scheme_code = snap.schemes.get(scheme_row[0], ("", ""))[0]
                    snap.question_scheme[qid] = scheme_code
                    snap.question_code[qid] = scheme_row[1]
                    snap.question_key[qid] = f"{scheme_code}:{scheme_row[1]}"
                snap.question_tokens[qid] = content_words(row[6] or "")

        for qid, file_path in db.execute(
            text("SELECT question_id, file_path FROM question_figures ORDER BY id")
        ):
            snap.figures_by_question.setdefault(qid, []).append(file_path)
            if file_path and resolve_figure_path(file_path).is_file():
                snap.question_has_image.add(qid)

        snap.answers = db.execute(
            text(
                "SELECT id, question_id, content_md, verification_status, quality_status, "
                "provider, model FROM answers ORDER BY id"
            )
        ).all()
        for row in snap.answers:
            snap.answers_by_question.setdefault(row[1], []).append(row)

    qtv_data = json.loads(QTV_PATH.read_text(encoding="utf-8"))
    snap.qtv = qtv_data.get("videos", {})
    snap.qtv_declared_mapped = qtv_data.get("mapped")
    yc_data = json.loads(YC_PATH.read_text(encoding="utf-8"))
    snap.yc = yc_data

    # ---- derived deterministic indexes -------------------------------------
    qnum_keys: Counter = Counter()
    qtext_hashes: Counter = Counter()
    invalid_rel: dict[int, list[str]] = defaultdict(list)
    for qid, q in snap.questions.items():
        key = (q["paper_id"], q["question_number"], q["subquestion"], q["choice_group"])
        qnum_keys[key] += 1
        norm_hash = stable_hash16(norm_key(q["question_text"]))
        snap.qtext_norm_hash[qid] = norm_hash
        if len(norm_ws(q["question_text"])) >= MIN_DUPLICATE_QTEXT_CHARS:
            qtext_hashes[norm_hash] += 1

        # FK chain validation
        if q["paper_id"] not in snap.papers:
            invalid_rel[qid].append("missing_paper")
        else:
            paper_subject = snap.papers[q["paper_id"]][0]
            if paper_subject not in snap.subjects:
                invalid_rel[qid].append("missing_subject")
            elif snap.subjects[paper_subject][0] not in snap.schemes:
                invalid_rel[qid].append("missing_scheme")
        if q["semantic_cluster_id"] is not None and q["semantic_cluster_id"] not in snap.semantic_clusters:
            invalid_rel[qid].append("missing_semantic_cluster")

    snap.duplicate_qnum_keys = {key for key, count in qnum_keys.items() if count > 1}
    snap.duplicate_qtext_hashes = {h for h, count in qtext_hashes.items() if count > 1}
    snap.invalid_question_ids = dict(invalid_rel)

    answer_groups: dict[str, list[int]] = defaultdict(list)
    for row in snap.answers:
        h = stable_hash16(norm_key(row[2]))
        snap.answer_norm_hash[row[0]] = h
        answer_groups[h].append(row[0])
    snap.answer_dedup_groups = dict(answer_groups)

    for entry in snap.qtv.values():
        vid = yt_video_id((entry or {}).get("url", ""))
        if vid:
            snap.video_id_counts[vid] += 1

    return snap


def question_ocr_signals(snap: Snapshot, qid: int, q: dict) -> tuple[bool, list[str]]:
    """Reproduces INVENTORY.json's questions_with_ocr_warnings definition exactly."""
    sources: list[str] = []
    if any(OCR_FLAG_RE.search(str(flag)) for flag in (q["review_flags"] or [])):
        sources.append("question_review_flags")
    paper = snap.papers.get(q["paper_id"])
    paper_flags = snap.paper_parser_flags.get(q["paper_id"], []) if paper else []
    if any(PAPER_OCR_FLAG_RE.search(str(flag)) for flag in paper_flags):
        sources.append("paper_parser_flags")
    if qid in snap.ocr_review_job_qids:
        sources.append("ocr_review_jobs")
    if q["ocr_confidence"] is not None and float(q["ocr_confidence"]) < LOW_OCR_CONFIDENCE:
        sources.append("low_ocr_confidence")
    return bool(sources), sources


def build_question_items(snap: Snapshot) -> list[dict]:
    items: list[dict] = []
    for qid in sorted(snap.questions):
        q = snap.questions[qid]
        qnum = q["question_number"] or ""
        match = VALID_QNUM_RE.match(qnum)
        invalid_qnum = match is None or not (1 <= int(match.group(1)) <= 100)
        ocr_warning, ocr_sources = question_ocr_signals(snap, qid, q)
        text = q["question_text"]
        flags = []
        if qid not in snap.answers_by_question:
            flags.append("MISSING_ANSWER")
        elif any(not norm_ws(row[2]) for row in snap.answers_by_question[qid]):
            flags.append("EMPTY_ANSWER")
        if q["marks"] is None or q["marks"] <= 0:
            flags.append("MISSING_MARKS")
        if any(
            str(flag) in {
                "marks_inferred_from_instructions",
                "marks_inferred_from_total",
                "marks_position_uncertain",
            }
            for flag in (q["review_flags"] or [])
        ):
            flags.append("UNCERTAIN_MARKS")
        qnum_key = (q["paper_id"], qnum, q["subquestion"], q["choice_group"])
        if qnum_key in snap.duplicate_qnum_keys:
            flags.append("DUPLICATE_QUESTION_NUMBER")
        if invalid_qnum:
            flags.append("INVALID_QUESTION_NUMBER")
        norm_hash = snap.qtext_norm_hash[qid]
        if norm_hash in snap.duplicate_qtext_hashes:
            flags.append("DUPLICATE_QUESTION_TEXT")
        has_image = qid in snap.question_has_image
        if not has_image:
            flags.append("MISSING_QUESTION_IMAGE")
        if q["paper_id"] in snap.paper_missing_pdf:
            flags.append("MISSING_SOURCE_PDF")
        ocr_text_reasons = ocr_text_artifact_reasons(text)
        if ocr_warning or ocr_text_reasons:
            flags.append("OCR_ARTIFACT")
        markers = merged_subquestion_markers(text)
        if len(markers) >= 2:
            flags.append("MULTI_QUESTION_MERGED")
        math_reasons = math_issue_reasons(text)
        if math_reasons:
            flags.append("INCOMPLETE_MATH_EXPRESSION")
        if qid in snap.invalid_question_ids:
            flags.append("INVALID_DB_RELATIONSHIP")

        item = {
            "id": f"q:{qid}",
            "question_id": qid,
            "paper_id": q["paper_id"],
            "subject_id": snap.question_subject.get(qid),
            "scheme": snap.question_scheme.get(qid),
            "subject_code": snap.question_code.get(qid),
            "subject_key": snap.question_key.get(qid),
            "question_text": text,
            "question_number": qnum,
            "marks": q["marks"],
            "has_answer": qid in snap.answers_by_question,
            "has_image": has_image,
            "source_pdf_present": q["paper_id"] not in snap.paper_missing_pdf,
            "ocr_warning": ocr_warning,
            "ocr_sources": ocr_sources,
            "ocr_text_reasons": ocr_text_reasons,
            "merged_markers": markers,
            "math_reasons": math_reasons,
            "relationship_issues": snap.invalid_question_ids.get(qid, []),
            "duplicate_text_group": norm_hash if norm_hash in snap.duplicate_qtext_hashes else None,
            "db_question_hash": q["question_hash"],
            "db_verification_status": q["verification_status"],
            "_flags": flags,
        }
        items.append(item)
    return items


def check_question(item: dict) -> dict:
    """Pure deterministic check for one question item."""
    flags = list(item["_flags"])
    return {
        "id": item["id"],
        "question_id": item["question_id"],
        "paper_id": item["paper_id"],
        "subject_id": item["subject_id"],
        "scheme": item["scheme"],
        "subject_code": item["subject_code"],
        "status": "FLAGGED" if flags else "PASS",
        "flags": flags,
        "ocr_warning": item["ocr_warning"],
        "ocr_sources": item["ocr_sources"],
        "ocr_text_reasons": item["ocr_text_reasons"],
        "merged_markers": item["merged_markers"],
        "math_reasons": item["math_reasons"],
        "relationship_issues": item["relationship_issues"],
        "duplicate_text_group": item["duplicate_text_group"],
        "has_answer": item["has_answer"],
        "has_image": item["has_image"],
        "source_pdf_present": item["source_pdf_present"],
        "db_question_hash": item["db_question_hash"],
        "verification_status": item["db_verification_status"],
        "evidence_level": "insufficient_evidence",
    }


def build_answer_items(snap: Snapshot) -> list[dict]:
    items: list[dict] = []
    for row in snap.answers:
        ans_id, qid, content, db_verification, quality, provider, model = row
        norm_hash = snap.answer_norm_hash[ans_id]
        group_members = snap.answer_dedup_groups[norm_hash]
        text = content or ""
        char_len = len(norm_ws(text))
        word_count = len(text.split())
        placeholders = sorted(set(PLACEHOLDER_RE.findall(text)))
        flags = []
        if char_len == 0:
            flags.append("EMPTY_ANSWER")
        if placeholders:
            flags.append("PLACEHOLDER_ANSWER")
        if 0 < char_len < TOO_SHORT_CHARS:
            flags.append("TOO_SHORT_ANSWER")
        if len(group_members) > 1:
            flags.append("DUPLICATE_ANSWER_TEXT")
        items.append(
            {
                "id": f"a:{ans_id}",
                "answer_id": ans_id,
                "question_id": qid,
                "subject_key": snap.question_key.get(qid),
                "content_hash": stable_hash16(norm_key(text)),
                "content_sha256": hashlib.sha256(norm_key(text).encode("utf-8")).hexdigest(),
                "dedup_group": f"ag:{norm_hash}",
                "dedup_group_size": len(group_members),
                "dedup_representative": ans_id == min(group_members),
                "char_len": char_len,
                "word_count": word_count,
                "placeholder_matches": placeholders,
                "db_verification_status": db_verification,
                "db_quality_status": quality,
                "provider": provider,
                "model": model,
                "_flags": flags,
            }
        )
    # Explicit MISSING_ANSWER record for every unanswered question.
    for qid in sorted(snap.questions):
        if qid not in snap.answers_by_question:
            items.append(
                {
                    "id": f"a:missing:{qid}",
                    "answer_id": None,
                    "question_id": qid,
                    "subject_key": snap.question_key.get(qid),
                    "content_hash": None,
                    "content_sha256": None,
                    "dedup_group": None,
                    "dedup_group_size": 0,
                    "dedup_representative": False,
                    "char_len": 0,
                    "word_count": 0,
                    "placeholder_matches": [],
                    "db_verification_status": None,
                    "db_quality_status": None,
                    "provider": None,
                    "model": None,
                    "_flags": ["MISSING_ANSWER"],
                }
            )
    items.sort(key=lambda item: (item["question_id"], item["answer_id"] or 0))
    return items


def check_answer(item: dict) -> dict:
    flags = list(item["_flags"])
    if "MISSING_ANSWER" in flags:
        status = "MISSING_ANSWER"
    elif flags:
        status = "NEEDS_HUMAN_REVIEW"
    else:
        status = "UNVERIFIABLE"
    return {
        "id": item["id"],
        "answer_id": item["answer_id"],
        "question_id": item["question_id"],
        "status": status,
        "flags": flags,
        "content_hash": item["content_hash"],
        "content_sha256": item["content_sha256"],
        "dedup_group": item["dedup_group"],
        "dedup_group_size": item["dedup_group_size"],
        "dedup_representative": item["dedup_representative"],
        "char_len": item["char_len"],
        "word_count": item["word_count"],
        "placeholder_matches": item["placeholder_matches"],
        "verification_status": item["db_verification_status"],
        "db_quality_status": item["db_quality_status"],
        "provider": item["provider"],
        "model": item["model"],
        "evidence_level": "insufficient_evidence",
    }


def build_video_items(snap: Snapshot) -> list[dict]:
    items: list[dict] = []
    for key in sorted(snap.qtv, key=lambda k: int(k) if str(k).isdigit() else -1):
        entry = snap.qtv[key] or {}
        try:
            qid = int(key)
        except (TypeError, ValueError):
            continue
        url = entry.get("url") or ""
        video_id = yt_video_id(url)
        url_valid = url_is_valid_youtube(url)
        dup_count = snap.video_id_counts.get(video_id, 0) if video_id else 0
        q_tokens = snap.question_tokens.get(qid, set())
        title = entry.get("title") or ""
        channel = entry.get("channel") or ""
        declared_topic = entry.get("topic") or ""
        independent_tokens = content_words(title) | content_words(channel)
        matches = len(q_tokens & independent_tokens)
        coverage = matches / max(1, len(q_tokens))
        topic_matches = len(q_tokens & content_words(declared_topic))
        flags = []
        if not url_valid:
            flags.append("URL_INVALID")
        if dup_count > 1 and video_id:
            flags.append("DUPLICATE_VIDEO_ID")
        bucket = prescreen_bucket(matches, coverage)
        if bucket == "NONE":
            flags.append("PRESCREEN_ZERO_OVERLAP")
        items.append(
            {
                "id": f"v:{qid}",
                "question_id": qid,
                "subject_key": snap.question_key.get(qid),
                "url": url,
                "canonical_video_id": video_id,
                "url_valid": url_valid,
                "duplicate_video_id": dup_count > 1 and bool(video_id),
                "duplicate_video_id_count": dup_count,
                "title": title,
                "channel": channel,
                "declared_topic": declared_topic,
                "question_tokens_count": len(q_tokens),
                "prescreen_matches": matches,
                "prescreen_coverage": round(coverage, 4),
                "topic_snippet_matches": topic_matches,
                "prescreen_relevance": bucket,
                "_flags": flags,
            }
        )
    return items


def check_video(item: dict) -> dict:
    return {
        "id": item["id"],
        "question_id": item["question_id"],
        "status": "UNVERIFIABLE",
        "canonical_video_id": item["canonical_video_id"],
        "url": item["url"],
        "url_valid": item["url_valid"],
        "duplicate_video_id": item["duplicate_video_id"],
        "duplicate_video_id_count": item["duplicate_video_id_count"],
        "prescreen_relevance": item["prescreen_relevance"],
        "prescreen_method": "lexical_content_word_overlap_v1",
        "prescreen_matches": item["prescreen_matches"],
        "prescreen_coverage": item["prescreen_coverage"],
        "topic_snippet_matches": item["topic_snippet_matches"],
        "flags": list(item["_flags"]),
        "youtube_network_called": False,
        "llm_called": False,
        "evidence_level": "insufficient_evidence",
    }


def make_fix(
    entity_type: str,
    entity_id: str | int,
    question_id: int | None,
    subject_key: str | None,
    code: str,
    evidence: dict | None = None,
) -> dict:
    severity, action = FIX_ACTIONS[code]
    return {
        "id": f"fix:{entity_type}:{entity_id}:{code}",
        "entity_type": entity_type,
        "entity_id": entity_id,
        "question_id": question_id,
        "subject_key": subject_key,
        "code": code,
        "severity": severity,
        "suggested_action": action,
        "evidence": evidence or {},
        "auto_applied": False,
        "stage": "A",
        "model": DEFAULT_MODEL,
    }


def catalog_fixes(snap: Snapshot) -> list[dict]:
    """Deterministic findings on papers, subjects, syllabi, images and source PDFs."""
    fixes: list[dict] = []
    for pid, row in sorted(snap.papers.items()):
        subject_id, doc_id = row[0], row[1]
        subject_key = None
        subj = snap.subjects.get(subject_id)
        if subj:
            subject_key = f"{snap.schemes.get(subj[0], ('?',))[0]}:{subj[1]}"
        if doc_id is not None and doc_id in snap.source_docs:
            doc_type = snap.source_docs[doc_id][1]
            if doc_type != "question_paper":
                fixes.append(
                    make_fix(
                        "paper", pid, None, subject_key, "PAPER_NON_Q_SOURCE_DOC",
                        {"source_document_id": doc_id, "document_type": doc_type},
                    )
                )
        if snap.paper_parser_flags.get(pid):
            fixes.append(
                make_fix(
                    "paper", pid, None, subject_key, "PAPER_PARSER_FLAGS",
                    {"parser_flags": snap.paper_parser_flags[pid]},
                )
            )
        if pid in snap.paper_missing_pdf:
            fixes.append(
                make_fix(
                    "paper", pid, None, subject_key, "MISSING_SOURCE_PDF",
                    {"source_document_id": doc_id},
                )
            )
    for sid, (scheme_id, code, name) in sorted(snap.subjects.items()):
        subject_key = f"{snap.schemes.get(scheme_id, ('?',))[0]}:{code}"
        if sid not in snap.mappings:
            fixes.append(
                make_fix("subject", sid, None, subject_key, "SUBJECT_NO_CURRICULUM_MAPPING", {"name": name})
            )
        if not any(syl[0] == sid for syl in snap.syllabi.values()):
            fixes.append(
                make_fix("subject", sid, None, subject_key, "SUBJECT_NO_SYLLABUS", {"name": name})
            )
    for syl_id, row in sorted(snap.syllabi.items()):
        sid, doc_id, official_url, _verification = row
        subj = snap.subjects.get(sid)
        key = f"{snap.schemes.get(subj[0], ('?',))[0]}:{subj[1]}" if subj else None
        for mod in snap.subject_modules.get(syl_id, []):
            if not norm_ws(mod[3]):
                fixes.append(
                    make_fix(
                        "syllabus", syl_id, None, key, "SYLLABUS_EMPTY_MODULE",
                        {"module_id": mod[0], "module_number": mod[2], "title": mod[3]},
                    )
                )
        if sid not in snap.subjects:
            fixes.append(make_fix("syllabus", syl_id, None, key, "ORPHAN_REFERENCE", {"subject_id": sid}))
        if doc_id is not None and not snap.source_exists.get(doc_id, False):
            fixes.append(make_fix("syllabus", syl_id, None, key, "MISSING_SOURCE_PDF", {"source_document_id": doc_id}))
    return fixes


def catalog_validation(snap: Snapshot) -> dict:
    """Counters covering every scanned catalog/domain entity."""
    syllabus_by_subject = {row[0]: syl_id for syl_id, row in snap.syllabi.items()}
    q_per_paper: Counter = Counter(q["paper_id"] for q in snap.questions.values())
    q_per_subject: Counter = Counter(snap.question_subject.values())
    return {
        "schemes": len(snap.schemes),
        "branches": len(snap.branches),
        "semesters": len(snap.semesters),
        "subjects": len(snap.subjects),
        "subjects_with_curriculum_mapping": len(snap.mappings),
        "subjects_with_syllabus": len(syllabus_by_subject),
        "papers": len(snap.papers),
        "papers_with_source_pdf": len(snap.papers) - len(snap.paper_missing_pdf),
        "papers_with_missing_source_pdf": len(snap.paper_missing_pdf),
        "papers_with_non_question_paper_source": sum(
            1 for row in snap.papers.values()
            if row[1] in snap.source_docs and snap.source_docs[row[1]][1] != "question_paper"
        ),
        "papers_with_parser_flags": sum(1 for flags in snap.paper_parser_flags.values() if flags),
        "papers_with_zero_questions": sum(1 for pid in snap.papers if q_per_paper[pid] == 0),
        "syllabi": len(snap.syllabi),
        "modules": len(snap.modules),
        "topics": snap.topics_count,
        "modules_with_empty_content": sum(1 for mod in snap.modules if not norm_ws(mod[3])),
        "source_documents": len(snap.source_docs),
        "source_documents_with_file": sum(1 for ok in snap.source_exists.values() if ok),
        "source_documents_missing_file": sum(1 for ok in snap.source_exists.values() if not ok),
        "questions": len(snap.questions),
        "answers": len(snap.answers),
        "missing_answers": sum(1 for qid in snap.questions if qid not in snap.answers_by_question),
        "question_video_associations": len(snap.qtv),
        "question_figure_rows": sum(len(v) for v in snap.figures_by_question.values()),
        "question_figure_rows_with_file": sum(
            1 for paths in snap.figures_by_question.values() for fp in paths
            if fp and resolve_figure_path(fp).is_file()
        ),
        "questions_with_figure_row": len(snap.figures_by_question),
        "questions_without_figure_row": sum(
            1 for qid in snap.questions if qid not in snap.figures_by_question
        ),
        "questions_with_has_figure_true": sum(
            1 for q in snap.questions.values() if q["has_figure"]
        ),
        "questions_with_any_image_file": len(snap.question_has_image),
        "questions_missing_image": len(snap.questions) - len(snap.question_has_image),
        "semantic_clusters": len(snap.semantic_clusters),
        "content_review_jobs": len(snap.review_jobs),
        "youtube_classes_subjects": len(snap.yc),
        "qtv_json_entries": len(snap.qtv),
        "qtv_declared_mapped": snap.qtv_declared_mapped,
        "qtv_keys_matching_db_questions": (
            sum(1 for k in snap.qtv if int(k) in snap.questions)
            if all(str(k).isdigit() for k in snap.qtv) else None
        ),
        "subjects_with_zero_questions": sum(1 for sid in snap.subjects if q_per_subject[sid] == 0),
        "questions_with_ocr_warning": sum(
            1 for qid, q in snap.questions.items() if question_ocr_signals(snap, qid, q)[0]
        ),
    }


def write_jsonl(path: Path, records: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch-size", type=int, default=1000)
    parser.add_argument("--concurrency", type=int, default=1)
    parser.add_argument("--max-retries", type=int, default=3)
    parser.add_argument("--checkpoint-every", type=int, default=2)
    parser.add_argument("--progress-every", type=int, default=5)
    parser.add_argument("--reset", action="store_true", help="Re-run all streams ignoring resume state")
    parser.add_argument("--out-dir", type=Path, default=AUDIT_DIR)
    args = parser.parse_args(argv)

    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    config = EngineConfig(
        stage="A",
        model=DEFAULT_MODEL,
        batch_size=args.batch_size,
        concurrency=args.concurrency,
        max_retries=args.max_retries,
        checkpoint_every=args.checkpoint_every,
        progress_every=args.progress_every,
        checkpoint_path=out_dir / "CHECKPOINT.json",
        cache_path=out_dir / "RESULT_CACHE.jsonl",
        errors_path=out_dir / "ERRORS.jsonl",
        usage_path=out_dir / "USAGE_LOG.jsonl",
        resume=not args.reset,
        deterministic=True,
    )
    engine = AuditEngine(config)
    engine.checkpoint["status"] = "RUNNING"
    engine.checkpoint["started_at"] = engine.checkpoint.get("started_at") or datetime.now(UTC).isoformat()
    engine.save_checkpoint()

    print("Loading read-only database snapshot ...", flush=True)
    snap = load_snapshot()
    catalog = catalog_validation(snap)
    engine.checkpoint["catalog_validation"] = catalog
    engine.save_checkpoint()
    print(f"Snapshot loaded: {catalog['questions']} questions, {len(snap.answers)} answers, "
          f"{catalog['papers']} papers, {catalog['qtv_json_entries']} video associations", flush=True)

    fixes_by_id: dict[str, dict] = {}
    if engine.config.resume:
        for existing in load_jsonl(out_dir / "PROPOSED_FIXES.jsonl"):
            if existing.get("id"):
                fixes_by_id[existing["id"]] = existing

    def make_collector(kind: str, entity_type: str, id_field: str | None = None):
        def collect(result: dict) -> None:
            for flag in result.get("flags", []):
                entity_id = (result.get(id_field) if id_field else None) or result["id"]
                qid = result.get("question_id")
                subject_key = snap.question_key.get(qid) if qid else None
                digest = result.get("content_hash")
                fix = make_fix(
                    entity_type, entity_id, qid, subject_key, flag,
                    {"status": result.get("status"), "content_hash": digest[:16] if digest else None},
                )
                fixes_by_id[fix["id"]] = fix
        return collect

    question_items = build_question_items(snap)
    question_stream = engine.run_stream(
        name="questions",
        items=question_items,
        output_path=out_dir / "QUESTION_RESULTS.jsonl",
        processor=check_question,
        content_of=lambda item: {k: v for k, v in item.items() if k != "subject_key"},
        subject_of=lambda item: item.get("subject_key"),
        reset=args.reset,
        on_record=make_collector("question", "question", "question_id"),
    )

    answer_items = build_answer_items(snap)
    answer_stream = engine.run_stream(
        name="answers",
        items=answer_items,
        output_path=out_dir / "ANSWER_RESULTS.jsonl",
        processor=check_answer,
        content_of=lambda item: {k: v for k, v in item.items() if k != "subject_key"},
        subject_of=lambda item: item.get("subject_key"),
        reset=args.reset,
        on_record=make_collector("answer", "answer", "answer_id"),
    )

    video_items = build_video_items(snap)
    video_stream = engine.run_stream(
        name="videos",
        items=video_items,
        output_path=out_dir / "VIDEO_RESULTS.jsonl",
        processor=check_video,
        content_of=lambda item: {k: v for k, v in item.items() if k != "subject_key"},
        subject_of=lambda item: item.get("subject_key"),
        reset=args.reset,
        on_record=make_collector("video", "video", "question_id"),
    )

    # Catalog-level deterministic fixes (papers, subjects, syllabi, PDFs, figures).
    for fix in catalog_fixes(snap):
        fixes_by_id[fix["id"]] = fix

    fixes = sorted(fixes_by_id.values(), key=lambda fix: fix["id"])
    write_jsonl(out_dir / "PROPOSED_FIXES.jsonl", fixes)

    # Derive final counters from the complete result streams (resume-safe).
    flag_counts: dict[str, Counter] = {
        "question": Counter(), "answer": Counter(), "video": Counter(), "catalog": Counter()
    }
    status_counts: dict[str, Counter] = {"question": Counter(), "answer": Counter(), "video": Counter()}
    for kind, filename in (
        ("question", "QUESTION_RESULTS.jsonl"),
        ("answer", "ANSWER_RESULTS.jsonl"),
        ("video", "VIDEO_RESULTS.jsonl"),
    ):
        for record in load_jsonl(out_dir / filename):
            status_counts[kind][record.get("status", "UNKNOWN")] += 1
            for flag in record.get("flags", []):
                flag_counts[kind][flag] += 1
    for fix in fixes:
        if fix["entity_type"] in ("paper", "subject", "syllabus", "source_document"):
            flag_counts["catalog"][fix["code"]] += 1

    subject_meta: dict[str, dict] = {}
    for fix in fixes:
        key = fix.get("subject_key")
        if key:
            subject_meta.setdefault(key, {"fixes": 0})
            subject_meta[key]["fixes"] += 1

    # ---- exact reconciliation against Stage 0 INVENTORY.json ---------------
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    inv = inventory["totals"]
    q_records = len(load_jsonl(out_dir / "QUESTION_RESULTS.jsonl"))
    a_records = len(load_jsonl(out_dir / "ANSWER_RESULTS.jsonl"))
    v_records = len(load_jsonl(out_dir / "VIDEO_RESULTS.jsonl"))
    f_records = len(fixes)
    observed = {
        "questions": len(snap.questions),
        "answers": len(snap.answers),
        "missing_answers": sum(1 for qid in snap.questions if qid not in snap.answers_by_question),
        "question_result_records": q_records,
        "answer_result_records": a_records,
        "video_result_records": v_records,
        "proposed_fix_records": f_records,
        "missing_question_images": catalog["questions_missing_image"],
        "missing_source_pdfs": catalog["papers_with_missing_source_pdf"],
        "questions_with_ocr_warnings": catalog["questions_with_ocr_warning"],
        "question_video_associations": len(snap.qtv),
        "unique_youtube_video_ids_in_associations": len(snap.video_id_counts),
    }
    checks = {
        "question_results_match_inventory_questions": q_records == inv["questions"] == len(snap.questions),
        "answers_plus_missing_equals_inventory_questions": len(snap.answers) + observed["missing_answers"] == inv["questions"],
        "answers_match_inventory": len(snap.answers) == inv["answers"],
        "missing_answers_match_inventory": observed["missing_answers"] == inv["missing_answers"],
        "answer_result_records_match_inventory_questions": a_records == inv["questions"],
        "video_results_match_inventory_associations": v_records == inv["question_video_associations"],
        "missing_question_images_match_inventory": observed["missing_question_images"] == inv["missing_question_images"],
        "missing_source_pdfs_match_inventory": observed["missing_source_pdfs"] == inv["missing_source_pdfs"],
        "questions_with_ocr_warnings_match_inventory": observed["questions_with_ocr_warnings"] == inv["questions_with_ocr_warnings"],
        "papers_match_inventory": catalog["papers"] == inv["papers"],
        "subjects_match_inventory": catalog["subjects"] == inv["subjects"],
        "syllabi_subject_coverage_matches": catalog["subjects_with_syllabus"] == len(snap.syllabi),
    }
    reconciliation = {
        "inventory_totals": {
            key: inv[key] for key in (
                "subjects", "papers", "questions", "answers", "missing_answers",
                "question_video_associations", "missing_question_images",
                "missing_source_pdfs", "questions_with_ocr_warnings",
            )
        },
        "observed": observed,
        "checks": checks,
        "all_passed": all(checks.values()),
    }

    # ---- per-subject progress ----------------------------------------------
    q_by_key: Counter = Counter(snap.question_key.get(qid) for qid in snap.questions)
    a_by_key: Counter = Counter(snap.question_key.get(qid) for qid in snap.answers_by_question)
    missing_by_key: Counter = Counter(
        snap.question_key.get(qid) for qid in snap.questions if qid not in snap.answers_by_question
    )
    v_by_key: Counter = Counter(snap.question_key.get(int(k)) for k in snap.qtv if str(k).isdigit())
    papers_by_key: Counter = Counter()
    for pid, row in snap.papers.items():
        subj = snap.subjects.get(row[0])
        if subj:
            papers_by_key[f"{snap.schemes.get(subj[0], ('?',))[0]}:{subj[1]}"] += 1

    per_subject: dict[str, dict] = {}
    for sid, (scheme_id, code, name) in sorted(snap.subjects.items(), key=lambda item: (snap.schemes.get(item[1][0], ("",))[0], item[1][1])):
        key = f"{snap.schemes.get(scheme_id, ('?',))[0]}:{code}"
        progress = engine.checkpoint["per_subject_progress"].get(key, {})
        per_subject[key] = {
            "subject_id": sid,
            "scheme": snap.schemes.get(scheme_id, ("?",))[0],
            "code": code,
            "name": name,
            "papers": papers_by_key[key],
            "questions": q_by_key[key],
            "questions_processed": progress.get("questions", q_by_key[key]),
            "answers": a_by_key[key],
            "missing_answers": missing_by_key[key],
            "answers_processed": progress.get("answers", a_by_key[key] + missing_by_key[key]),
            "videos": v_by_key[key],
            "videos_processed": progress.get("videos", v_by_key[key]),
            "fixes": subject_meta.get(key, {}).get("fixes", 0),
            "status": "COMPLETED" if reconciliation["all_passed"] else "RECONCILIATION_FAILED",
        }

    engine.checkpoint["per_subject_progress"] = per_subject
    engine.checkpoint["reconciliation"] = reconciliation
    engine.checkpoint["counters"].update(
        {
            "questions_with_flags": status_counts["question"]["FLAGGED"],
            "questions_pass": status_counts["question"]["PASS"],
            "answers_with_flags": status_counts["answer"]["NEEDS_HUMAN_REVIEW"],
            "answers_unverifiable": status_counts["answer"]["UNVERIFIABLE"],
            "missing_answer_records": status_counts["answer"]["MISSING_ANSWER"],
            "videos_unverifiable": status_counts["video"]["UNVERIFIABLE"],
            "proposed_fixes": f_records,
            "llm_calls": 0,
            "network_calls": 0,
        }
    )
    engine.checkpoint["flag_counts"] = {
        kind: dict(sorted(counter.items(), key=lambda kv: (-kv[1], kv[0])))
        for kind, counter in flag_counts.items()
    }
    engine.checkpoint["status_counts"] = {
        kind: dict(sorted(counter.items())) for kind, counter in status_counts.items()
    }
    engine.checkpoint["streams_summary"] = {
        "questions": question_stream,
        "answers": answer_stream,
        "videos": video_stream,
    }
    engine.checkpoint["outputs"] = {
        name: str(out_dir / filename) for name, filename in (
            ("questions", "QUESTION_RESULTS.jsonl"),
            ("answers", "ANSWER_RESULTS.jsonl"),
            ("videos", "VIDEO_RESULTS.jsonl"),
            ("proposed_fixes", "PROPOSED_FIXES.jsonl"),
        )
    }
    engine.checkpoint["completed_at"] = datetime.now(UTC).isoformat()
    engine.save_checkpoint(status="COMPLETED" if reconciliation["all_passed"] else "RECONCILIATION_FAILED")

    print(json.dumps(reconciliation, indent=2), flush=True)
    if not reconciliation["all_passed"]:
        raise RuntimeError("Stage A reconciliation failed; see audit/CHECKPOINT.json")
    print(f"Stage A complete. Wrote {f_records} proposed fixes. "
          f"LLM calls: 0, network calls: 0.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
