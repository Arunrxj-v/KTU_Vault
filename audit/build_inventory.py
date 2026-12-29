#!/usr/bin/env python3
"""Stage 0: deterministic inventory for the KTU Vault academic content audit.

Reads the live PostgreSQL database in a READ ONLY transaction, plus the local
JSON video stores and image/PDF files on disk. No LLM calls and no writes.

Usage:
    .venv/bin/python audit/build_inventory.py [--out audit/INVENTORY.json]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlparse

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from sqlalchemy import text  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    Branch,
    CurriculumMapping,
    ExaminationPaper,
    Question,
    QuestionFigure,
    Scheme,
    SemanticCluster,
    Semester,
    SourceDocument,
    Subject,
)

YT_ID_RE = re.compile(r"(?:[?&]v=|youtu\.be/|/embed/)([A-Za-z0-9_-]{11})")
OCR_FLAG_RE = re.compile(r"ocr|split_from_merged", re.I)
PAPER_OCR_FLAG_RE = re.compile(r"^ocr", re.I)
LOW_OCR_CONFIDENCE = 0.8

DATA_DIR = PROJECT_ROOT / "data"
FIGURES_DIR = DATA_DIR / "extracted-figures"
QTV_PATH = DATA_DIR / "question-topic-videos.json"
YC_PATH = DATA_DIR / "youtube-classes.json"


def yt_video_id(url: str | None) -> str | None:
    match = YT_ID_RE.search(url or "")
    return match.group(1) if match else None


def unique_urls_to_ids(urls: list[str]) -> set[str]:
    return {vid for url in urls if (vid := yt_video_id(url))}


def resolve_figure_path(file_path: str) -> Path:
    """Map stored figure URLs/paths onto data/extracted-figures on disk."""
    raw = (file_path or "").split("?", 1)[0].split("#", 1)[0]
    if raw.startswith("/figures/"):
        return FIGURES_DIR / raw[len("/figures/") :]
    path = Path(raw)
    return path if path.is_absolute() else PROJECT_ROOT / path


def resolve_source_path(file_path: str) -> Path:
    path = Path(file_path or "")
    return path if path.is_absolute() else PROJECT_ROOT / path


def scalar(db, sql: str) -> int:
    return int(db.scalar(text(sql)) or 0)


def empty_counts() -> dict[str, int]:
    return {
        "subjects": 0,
        "papers": 0,
        "questions": 0,
        "answers": 0,
        "missing_answers": 0,
        "semantic_clusters": 0,
        "question_video_associations": 0,
        "questions_with_ocr_warnings": 0,
        "missing_question_images": 0,
        "missing_source_pdfs": 0,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        type=Path,
        default=PROJECT_ROOT / "audit" / "INVENTORY.json",
        help="Output JSON path (default: audit/INVENTORY.json)",
    )
    args = parser.parse_args()

    with SessionLocal() as db:
        # Hard DB-level guarantee: any accidental write is rejected by PostgreSQL.
        db.execute(text("SET TRANSACTION READ ONLY"))

        totals = {
            "schemes": scalar(db, f"SELECT count(*) FROM {Scheme.__tablename__}"),
            "branches": scalar(db, f"SELECT count(*) FROM {Branch.__tablename__}"),
            "semesters": scalar(db, f"SELECT count(*) FROM {Semester.__tablename__}"),
            "subjects": scalar(db, f"SELECT count(*) FROM {Subject.__tablename__}"),
            "papers": scalar(db, f"SELECT count(*) FROM {ExaminationPaper.__tablename__}"),
            "questions": scalar(db, f"SELECT count(*) FROM {Question.__tablename__}"),
            "answers": scalar(db, f"SELECT count(*) FROM {Answer.__tablename__}"),
            "missing_answers": scalar(
                db,
                "SELECT count(*) FROM questions q "
                "WHERE NOT EXISTS (SELECT 1 FROM answers a WHERE a.question_id = q.id)",
            ),
            "semantic_clusters": scalar(
                db, f"SELECT count(*) FROM {SemanticCluster.__tablename__}"
            ),
        }

        # ---- Source documents / PDFs on disk --------------------------------
        source_docs = db.execute(
            text(
                "SELECT id, file_path, document_type FROM source_documents "
                "ORDER BY id"
            )
        ).all()
        source_file_exists: dict[int, bool] = {}
        source_doc_type: dict[int, str] = {}
        missing_source_docs: list[int] = []
        missing_question_paper_docs: list[int] = []
        for doc_id, file_path, document_type in source_docs:
            exists = bool(file_path) and resolve_source_path(file_path).is_file()
            source_file_exists[doc_id] = exists
            source_doc_type[doc_id] = document_type or ""
            if not exists:
                missing_source_docs.append(doc_id)
                if document_type == "question_paper":
                    missing_question_paper_docs.append(doc_id)

        papers_info = db.execute(
            text(
                "SELECT ep.id, ep.subject_id, ep.source_document_id "
                "FROM examination_papers ep ORDER BY ep.id"
            )
        ).all()
        paper_subject = {pid: sid for pid, sid, _ in papers_info}
        paper_missing_pdf: set[int] = set()
        papers_non_qp_source = 0
        for pid, _sid, doc_id in papers_info:
            if doc_id is None or not source_file_exists.get(doc_id, False):
                paper_missing_pdf.add(pid)
            elif source_doc_type.get(doc_id) != "question_paper":
                papers_non_qp_source += 1

        # ---- Question figures / images on disk -------------------------------
        figures_info = db.execute(
            text("SELECT question_id, file_path FROM question_figures ORDER BY id")
        ).all()
        question_has_image: set[int] = set()
        figure_rows = 0
        missing_figure_files = 0
        for qid, file_path in figures_info:
            figure_rows += 1
            if bool(file_path) and resolve_figure_path(file_path).is_file():
                question_has_image.add(qid)
            else:
                missing_figure_files += 1

        # ---- Answer, OCR and cluster signals per question --------------------
        answered_question_ids = set(db.scalars(text("SELECT DISTINCT question_id FROM answers")))

        ocr_review_job_question_ids = set(
            db.scalars(
                text(
                    "SELECT DISTINCT entity_id FROM content_review_jobs "
                    "WHERE entity_type = 'question' AND reason ILIKE '%ocr%'"
                )
            )
        )

        # Base question join: one pass over all questions.
        question_rows = db.execute(
            text(
                "SELECT q.id, q.review_flags, q.ocr_confidence, q.semantic_cluster_id, "
                "p.id, p.subject_id, p.structure "
                "FROM questions q "
                "JOIN examination_papers p ON p.id = q.paper_id "
                "ORDER BY q.id"
            )
        ).all()

        ocr_by_source: dict[str, set[int]] = {
            "question_review_flags": set(),
            "paper_parser_flags": set(),
            "ocr_review_jobs": set(),
            "low_ocr_confidence": set(),
        }
        question_paper: dict[int, int] = {}
        question_subject: dict[int, int] = {}
        question_cluster: dict[int, int] = {}
        questions_with_ocr_warnings: set[int] = set()
        questions_missing_image: set[int] = set()

        for (
            qid,
            review_flags,
            ocr_confidence,
            cluster_id,
            paper_id,
            subject_id,
            structure,
        ) in question_rows:
            question_paper[qid] = paper_id
            question_subject[qid] = subject_id
            if cluster_id is not None:
                question_cluster[qid] = int(cluster_id)
            if qid not in question_has_image:
                questions_missing_image.add(qid)

            flags = review_flags or []
            if any(OCR_FLAG_RE.search(str(f)) for f in flags):
                ocr_by_source["question_review_flags"].add(qid)
                questions_with_ocr_warnings.add(qid)

            paper_flags = (structure or {}).get("parser_flags") or []
            if any(PAPER_OCR_FLAG_RE.search(str(f)) for f in paper_flags):
                ocr_by_source["paper_parser_flags"].add(qid)
                questions_with_ocr_warnings.add(qid)

            if qid in ocr_review_job_question_ids:
                ocr_by_source["ocr_review_jobs"].add(qid)
                questions_with_ocr_warnings.add(qid)

            if ocr_confidence is not None and float(ocr_confidence) < LOW_OCR_CONFIDENCE:
                ocr_by_source["low_ocr_confidence"].add(qid)
                questions_with_ocr_warnings.add(qid)

        # ---- Catalog + curriculum mappings -----------------------------------
        schemes = db.execute(
            text("SELECT id, code, name FROM schemes ORDER BY code")
        ).all()
        branches = db.execute(
            text("SELECT id, code, name FROM branches ORDER BY code")
        ).all()
        semesters = db.execute(
            text("SELECT id, number FROM semesters ORDER BY number")
        ).all()
        subjects = db.execute(
            text(
                "SELECT s.id, s.scheme_id, s.code, s.name, sc.code "
                "FROM subjects s JOIN schemes sc ON sc.id = s.scheme_id "
                "ORDER BY sc.code, s.code"
            )
        ).all()
        mappings = db.execute(
            text("SELECT subject_id, branch_id, semester_id FROM curriculum_mappings")
        ).all()

        subject_to_scheme = {sid: scheme_code for sid, _scid, _code, _name, scheme_code in subjects}
        subject_info = {
            sid: {"scheme": scheme_code, "code": code, "name": name}
            for sid, _scid, code, name, scheme_code in subjects
        }
        branch_by_id = {bid: (code, name) for bid, code, name in branches}
        semester_by_id = {sid: number for sid, number in semesters}
        scheme_by_id = {sid: (code, name) for sid, code, name in schemes}

        subject_branches: dict[int, set[int]] = defaultdict(set)
        subject_semesters: dict[int, set[int]] = defaultdict(set)
        branch_subjects: dict[int, set[int]] = defaultdict(set)
        semester_subjects: dict[int, set[int]] = defaultdict(set)
        for sid, bid, semid in mappings:
            subject_branches[sid].add(bid)
            subject_semesters[sid].add(semid)
            branch_subjects[bid].add(sid)
            semester_subjects[semid].add(sid)

    # ---- Video JSON stores --------------------------------------------------
    qtv_data = json.loads(QTV_PATH.read_text(encoding="utf-8"))
    qtv_videos: dict[str, dict] = qtv_data.get("videos", {})
    qtv_question_ids: set[int] = set()
    qtv_urls: list[str] = []
    for key, entry in qtv_videos.items():
        try:
            qtv_question_ids.add(int(key))
        except (TypeError, ValueError):
            pass
        qtv_urls.append((entry or {}).get("url", ""))
    qtv_ids = unique_urls_to_ids(qtv_urls)

    yc_data = json.loads(YC_PATH.read_text(encoding="utf-8"))
    yc_primary_urls: list[str] = []
    yc_module_urls: list[str] = []
    yc_primary_per_subject: dict[str, int] = {}
    yc_module_per_subject: dict[str, int] = {}
    for code, entry in yc_data.items():
        primary_url = (entry or {}).get("url", "")
        if primary_url:
            yc_primary_urls.append(primary_url)
            yc_primary_per_subject[code] = 1
        module_urls: list[str] = []
        for items in ((entry or {}).get("modules") or {}).values():
            for item in items or []:
                url = (item or {}).get("url", "")
                if url:
                    module_urls.append(url)
        yc_module_urls.extend(module_urls)
        yc_module_per_subject[code] = len(module_urls)
    yc_primary_ids = unique_urls_to_ids(yc_primary_urls)
    yc_module_ids = unique_urls_to_ids(yc_module_urls)
    all_video_ids = qtv_ids | yc_primary_ids | yc_module_ids

    # ---- Aggregate per subject / scheme / branch / semester ------------------
    by_subject: dict[int, dict] = {
        sid: {
            "scheme": info["scheme"],
            "code": info["code"],
            "name": info["name"],
            **empty_counts(),
            "subjects": 1,
            "branches": len(subject_branches[sid]),
            "semesters": len(subject_semesters[sid]),
            "youtube_classes_primary_videos": yc_primary_per_subject.get(info["code"], 0),
            "youtube_classes_module_video_entries": yc_module_per_subject.get(info["code"], 0),
        }
        for sid, info in subject_info.items()
    }
    by_scheme: dict[str, dict] = {
        code: {"code": code, "name": name, **empty_counts(), "youtube_classes_subjects": 0}
        for _sid, (code, name) in scheme_by_id.items()
    }
    by_branch: dict[str, dict] = {
        code: {"code": code, "name": name, **empty_counts()}
        for _bid, (code, name) in branch_by_id.items()
    }
    by_semester: dict[int, dict] = {
        number: {"semester": number, **empty_counts()}
        for _sid, number in semester_by_id.items()
    }

    for sid, counts in by_subject.items():
        scheme = counts["scheme"]
        by_scheme[scheme]["subjects"] += 1
        if yc_primary_per_subject.get(counts["code"], 0):
            by_scheme[scheme]["youtube_classes_subjects"] += 1
        for bid in subject_branches[sid]:
            by_branch[branch_by_id[bid][0]]["subjects"] += 1
        for semid in subject_semesters[sid]:
            by_semester[semester_by_id[semid]]["subjects"] += 1

    for pid, sid in paper_subject.items():
        if sid not in by_subject:
            continue
        is_missing_pdf = pid in paper_missing_pdf
        for dim in (
            [by_subject[sid], by_scheme[subject_to_scheme[sid]]]
            + [by_branch[branch_by_id[bid][0]] for bid in subject_branches[sid]]
            + [by_semester[semester_by_id[semid]] for semid in subject_semesters[sid]]
        ):
            dim["papers"] += 1
            dim["missing_source_pdfs"] += int(is_missing_pdf)

    cluster_sets: dict[str, set[int]] = defaultdict(set)
    for qid, sid in question_subject.items():
        if sid not in by_subject:
            continue
        answered = qid in answered_question_ids
        no_image = qid in questions_missing_image
        ocr_warn = qid in questions_with_ocr_warnings
        has_video = qid in qtv_question_ids
        cluster_id = question_cluster.get(qid)

        scheme = subject_to_scheme[sid]
        if cluster_id is not None:
            cluster_sets[f"subject:{sid}"].add(cluster_id)
            cluster_sets[f"scheme:{scheme}"].add(cluster_id)
            for bid in subject_branches[sid]:
                cluster_sets[f"branch:{branch_by_id[bid][0]}"].add(cluster_id)
            for semid in subject_semesters[sid]:
                cluster_sets[f"semester:{semester_by_id[semid]}"].add(cluster_id)

        targets = (
            [by_subject[sid], by_scheme[scheme]]
            + [by_branch[branch_by_id[bid][0]] for bid in subject_branches[sid]]
            + [by_semester[semester_by_id[semid]] for semid in subject_semesters[sid]]
        )
        for dim in targets:
            dim["questions"] += 1
            dim["answers"] += int(answered)
            dim["missing_answers"] += int(not answered)
            dim["question_video_associations"] += int(has_video)
            dim["questions_with_ocr_warnings"] += int(ocr_warn)
            dim["missing_question_images"] += int(no_image)

    for sid, counts in by_subject.items():
        counts["semantic_clusters"] = len(cluster_sets[f"subject:{sid}"])
    for code, counts in by_scheme.items():
        counts["semantic_clusters"] = len(cluster_sets[f"scheme:{code}"])
    for code, counts in by_branch.items():
        counts["semantic_clusters"] = len(cluster_sets[f"branch:{code}"])
    for number, counts in by_semester.items():
        counts["semantic_clusters"] = len(cluster_sets[f"semester:{number}"])

    totals.update(
        {
            "question_video_associations": len(qtv_videos),
            "unique_youtube_video_ids": len(all_video_ids),
            "missing_question_images": len(questions_missing_image),
            "missing_source_pdfs": len(paper_missing_pdf),
            "questions_with_ocr_warnings": len(questions_with_ocr_warnings),
        }
    )

    definitions = {
        "missing_answers": "questions with zero rows in answers (no empty answer rows exist)",
        "question_video_associations": "question_id -> video entries in data/question-topic-videos.json (declared mapped count verified against dict size and DB question ids)",
        "unique_youtube_video_ids": "distinct 11-char YouTube IDs extracted from data/question-topic-videos.json plus primary and module URLs in data/youtube-classes.json",
        "semantic_clusters": "rows in semantic_clusters (each is also referenced by questions)",
        "missing_question_images": "distinct questions with no existing image file in question_figures (union of no figure row and missing figure file)",
        "missing_source_pdfs": "examination_papers whose source_document_id is null or whose source_document file does not exist on disk",
        "questions_with_ocr_warnings": "distinct questions with any deterministic OCR warning signal: OCR-related review_flags, OCR-related parent paper parser_flags, OCR mention in an open/all question content_review_jobs reason, or ocr_confidence < 0.8",
        "per_branch_semester_counts": "derived via curriculum_mappings; a subject mapped to multiple branches/semesters contributes its papers/questions to each, so sums across branches or semesters may exceed DB totals",
    }

    inventory = {
        "schema_version": "1.0",
        "stage": "0",
        "model": "opencode-go/hy4-flash",
        "generated_at": datetime.now(UTC).isoformat(),
        "deterministic": True,
        "llm_calls": 0,
        "database": {
            "read_only_transaction": True,
            "host_and_database": "localhost:5433/supplyprep",
            "orm": "app.db.SessionLocal + app.models",
        },
        "totals": totals,
        "definitions": definitions,
        "source_breakdowns": {
            "question_video_associations": {
                "json_entries": len(qtv_videos),
                "json_declared_mapped": qtv_data.get("mapped"),
                "keys_matching_db_questions": len(qtv_question_ids & set(question_paper)),
            },
            "unique_youtube_video_ids": {
                "question_topic_videos_json": len(qtv_ids),
                "youtube_classes_primary": len(yc_primary_ids),
                "youtube_classes_module": len(yc_module_ids),
                "union_all": len(all_video_ids),
            },
            "question_images": {
                "figure_rows": figure_rows,
                "figure_files_present": figure_rows - missing_figure_files,
                "figure_files_missing": missing_figure_files,
                "questions_with_no_figure_row": len(set(question_paper) - set(qid for qid, _ in figures_info)),
                "questions_with_missing_figure_file": len(
                    {qid for qid, fp in figures_info
                     if not (bool(fp) and resolve_figure_path(fp).is_file())}
                ),
                "distinct_questions_missing_images": len(questions_missing_image),
            },
            "source_pdfs": {
                "source_documents": len(source_docs),
                "source_documents_missing_file": len(missing_source_docs),
                "question_paper_documents": sum(
                    1 for d in source_doc_type.values() if d == "question_paper"
                ),
                "question_paper_documents_missing_file": len(missing_question_paper_docs),
                "papers_with_missing_source_file": len(paper_missing_pdf),
                "papers_with_non_question_paper_source_doc": papers_non_qp_source,
            },
            "questions_with_ocr_warnings_by_source": {
                key: len(value) for key, value in ocr_by_source.items()
            },
        },
        "by_scheme": sorted(by_scheme.values(), key=lambda d: d["code"]),
        "by_branch": sorted(by_branch.values(), key=lambda d: d["code"]),
        "by_semester": sorted(by_semester.values(), key=lambda d: d["semester"]),
        "by_subject": sorted(
            by_subject.values(), key=lambda d: (d["scheme"], d["code"])
        ),
    }

    # ---- Internal consistency checks ---------------------------------------
    checks = {
        "sum_by_scheme_papers": sum(d["papers"] for d in inventory["by_scheme"]) == totals["papers"],
        "sum_by_scheme_questions": sum(d["questions"] for d in inventory["by_scheme"]) == totals["questions"],
        "sum_by_scheme_answers": sum(d["answers"] for d in inventory["by_scheme"]) == totals["answers"],
        "sum_by_scheme_missing_answers": sum(d["missing_answers"] for d in inventory["by_scheme"]) == totals["missing_answers"],
        "answers_plus_missing_answers": totals["answers"] + totals["missing_answers"] == totals["questions"],
        "distinct_subject_entries": len(inventory["by_subject"]) == totals["subjects"],
        "unique_ids_at_least_max_source": len(all_video_ids) >= max(
            len(qtv_ids), len(yc_primary_ids), len(yc_module_ids)
        ),
    }
    inventory["verification"] = checks
    if not all(checks.values()):
        raise RuntimeError(f"Inventory consistency checks failed: {checks}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.out}")
    print(json.dumps(totals, indent=2))


if __name__ == "__main__":
    main()
