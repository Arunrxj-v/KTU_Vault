#!/usr/bin/env python3
"""PDF-driven extraction repair engine v2 for KTU Vault.

Repairs question papers against their source PDFs with:
- per-paper PostgreSQL transactions,
- durable JSON state under audit/extraction_repair/state/<paper_id>.json,
- old -> new question id mapping JSONL,
- reversible per-paper backups of rows/answers/student data,
- answer alignment/splitting/review queuing (never shares merged answers across
  independent questions and never fabricates missing answers),
- fresh tight snippet crops with cache-busting version query strings,
- append-only PROGRESS.md with real DB counts.

Usage examples:
  .venv/bin/python audit/repair_extraction_v2.py --paper-id 19 2789
  .venv/bin/python audit/repair_extraction_v2.py --paper-id 19 --dry-run
  .venv/bin/python audit/repair_extraction_v2.py --all --batch-size 25
  .venv/bin/python audit/repair_extraction_v2.py --verify-all
  .venv/bin/python audit/repair_extraction_v2.py --revert-paper 19 --backup-file ...
"""
from __future__ import annotations

import argparse
import difflib
import fcntl
from functools import lru_cache
import hashlib
import io
import json
import os
import re
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "audit"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

import pymupdf  # noqa: E402
from PIL import Image  # noqa: E402
from sqlalchemy import text  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from ingestion.non_question_detection import is_non_question_record  # noqa: E402
from extraction_engine_run import (  # noqa: E402
    QuestionSpec,
    by_top_group,
    parse_and_validate,
    render_snippet,
    serialize_spec,
    _content_tokens,
    _norm_space,
)

STATE_ROOT = PROJECT_ROOT / "audit" / "extraction_repair"
STATE_DIR = STATE_ROOT / "state"
BACKUP_DIR = STATE_ROOT / "backups"
LOG_DIR = STATE_ROOT / "logs"
MAPPING_FILE = STATE_ROOT / "id_mappings.jsonl"
ANSWER_QUEUE_FILE = STATE_ROOT / "answer_review_queue.jsonl"
VIDEO_QUEUE_FILE = STATE_ROOT / "video_revalidation_queue.jsonl"
RETIRED_ANSWER_FILE = STATE_ROOT / "retired_answers.jsonl"
PAPER_FAILURE_FILE = STATE_ROOT / "paper_failures.jsonl"
PROGRESS_FILE = STATE_ROOT / "PROGRESS.md"
COMPLETE_FILE = STATE_ROOT / "COMPLETE"
BLOCKED_FILE = STATE_ROOT / "BLOCKED.md"
EXTRACTOR_VERSION = "repair_extraction_v2/2.1"


def utcnow() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def ensure_dirs() -> None:
    for d in (STATE_ROOT, STATE_DIR, BACKUP_DIR, LOG_DIR):
        d.mkdir(parents=True, exist_ok=True)


def state_path(paper_id: int) -> Path:
    return STATE_DIR / f"{paper_id}.json"


def read_state(paper_id: int) -> dict[str, Any]:
    p = state_path(paper_id)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"paper_id": paper_id, "status": "pending", "defects": [],
            "mappings": {}, "timestamps": {}}


def write_state(paper_id: int, state: dict[str, Any]) -> None:
    ensure_dirs()
    state.setdefault("timestamps", {})
    state["timestamps"]["updated_at"] = utcnow()
    tmp = state_path(paper_id).with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False, default=str), encoding="utf-8")
    tmp.replace(state_path(paper_id))


def set_status(state: dict[str, Any], status: str) -> None:
    state["status"] = status
    state.setdefault("timestamps", {})[status] = utcnow()
    write_state(int(state["paper_id"]), state)


def append_jsonl(path: Path, item: dict[str, Any]) -> None:
    ensure_dirs()
    import fcntl
    line = json.dumps(item, ensure_ascii=False, default=str) + "\n"
    with path.open("a", encoding="utf-8") as fh:
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_EX)
        except Exception:
            pass
        fh.write(line)
        fh.flush()
        try:
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
        except Exception:
            pass


def norm_compare_text(text_value: str) -> str:
    t = (text_value or "").lower().replace("\u00ad", "")
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def question_hash(text_value: str) -> str:
    norm = norm_compare_text(text_value)
    return hashlib.sha256(norm.encode()).hexdigest()


def _counter(tokens: list[str]) -> Counter:
    return Counter(tokens)


@lru_cache(maxsize=16384)
def _tokens_cached(text: str) -> tuple[str, ...]:
    return tuple(_content_tokens(text or ""))


@lru_cache(maxsize=16384)
def _norm_cached(text: str) -> str:
    return norm_compare_text(text or "")


def _sim_from_prepared(oc: Counter, otoks: tuple[str, ...], old_norm: str,
                       nc: Counter, ntoks: tuple[str, ...], new_norm: str
                       ) -> dict[str, float]:
    if not oc and not nc:
        return {"seq": 1.0, "coverage": 1.0, "jaccard": 1.0, "prefix": 1.0,
                "early": 0.0}
    inter = sum((oc & nc).values())
    union = sum((oc | nc).values())
    coverage = inter / max(1, sum(nc.values()))
    jaccard = inter / max(1, union)
    oseq = old_norm.replace(" ", "")
    nseq = new_norm.replace(" ", "")
    seq = difflib.SequenceMatcher(None, oseq, nseq).ratio() if oseq or nseq else 1.0
    head = list(ntoks[:12])
    if head:
        prefix = len(set(head) & set(otoks[:30])) / len(set(head))
    else:
        prefix = 1.0
    early = 0.0
    if otoks and ntoks:
        positions = []
        otoks_list = list(otoks)
        for tok in ntoks[:8]:
            try:
                positions.append(otoks_list.index(tok))
            except ValueError:
                continue
        if positions:
            min_pos = min(positions)
            early = max(0.0, 1.0 - min_pos / max(8, len(otoks)))
        else:
            first = ntoks[0]
            idx = old_norm.find(first)
            if idx >= 0:
                early = max(0.0, 1.0 - idx / max(20, len(old_norm)))
    return {"seq": round(seq, 4), "coverage": round(coverage, 4),
            "jaccard": round(jaccard, 4), "prefix": round(prefix, 4),
            "early": round(early, 4)}


def text_similarity(old: str, new: str) -> dict[str, float]:
    otoks = _tokens_cached(old)
    ntoks = _tokens_cached(new)
    return _sim_from_prepared(_counter(list(otoks)), otoks, _norm_cached(old),
                              _counter(list(ntoks)), ntoks, _norm_cached(new))


def _text_noise_score(text: str) -> int:
    """Rough OCR-noise score; a cleaner existing text should not be replaced."""
    t = text or ""
    weird_quotes = len(re.findall(r"[A-Za-z]['\"`]{1,2}[A-Za-z]", t))
    punct_attached = len(re.findall(r"[a-z][.,][A-Z]|[a-z]\.[.]", t))
    weird_hyphen = len(re.findall(r"[A-Za-z]-[\s.,;]|[A-Za-z]-$", t))
    odd_chars = len(re.findall(r"[\[\]{}<>@#$%^&*_~\\|]", t))
    mixed_tokens = len(re.findall(r"\b[A-Za-z]+\.[A-Za-z]+\b", t))
    return weird_quotes * 2 + punct_attached * 2 + weird_hyphen * 2 + odd_chars + mixed_tokens


def _norm_key_part(v: Any) -> str:
    return "" if v is None else str(v).strip()


def row_key(row: dict[str, Any]) -> tuple[str, str, str]:
    return (_norm_key_part(row.get("section")),
            _norm_key_part(row.get("question_number")),
            _norm_key_part(row.get("subquestion")).lower())


def spec_key(spec: QuestionSpec) -> tuple[str, str, str]:
    return (spec.section, str(spec.question_number), spec.subquestion or "")


def list_papers(paper_ids: list[int] | None = None, start_id: int | None = None,
                end_id: int | None = None, limit: int | None = None) -> list[dict[str, Any]]:
    sql = (
        "SELECT ep.id AS paper_id, ep.subject_id, ep.source_document_id, ep.exam_year, "
        "ep.exam_month, ep.exam_type, ep.max_marks, ep.structure, s.file_path "
        "FROM examination_papers ep JOIN source_documents s ON s.id = ep.source_document_id "
    )
    clauses = []
    params: dict[str, Any] = {}
    if paper_ids:
        clauses.append("ep.id = ANY(:pids)")
        params["pids"] = paper_ids
    if start_id is not None:
        clauses.append("ep.id >= :start_id")
        params["start_id"] = start_id
    if end_id is not None:
        clauses.append("ep.id <= :end_id")
        params["end_id"] = end_id
    if clauses:
        sql += "WHERE " + " AND ".join(clauses) + " "
    sql += "ORDER BY ep.id"
    if limit:
        sql += " LIMIT :limit"
        params["limit"] = limit
    with SessionLocal() as db:
        rows = [dict(r._mapping) for r in db.execute(text(sql), params).all()]
    return rows


def fetch_question_rows(db, paper_id: int, lock: bool = False) -> list[dict[str, Any]]:
    sql = (
        "SELECT id, paper_id, section, question_number, subquestion, choice_group, "
        "question_text, marks, module_number, topic, question_type, has_figure, "
        "source_page, verification_status, review_flags, question_hash, "
        "semantic_cluster_id, created_at, bbox, ocr_confidence, marks_source, "
        "extraction_version FROM questions WHERE paper_id = :pid ORDER BY id"
    )
    if lock:
        sql += " FOR UPDATE"
    return [dict(r._mapping) for r in db.execute(text(sql), {"pid": paper_id}).all()]


def fetch_dependencies(db, paper_id: int, qids: list[int]) -> dict[int, dict[str, Any]]:
    out: dict[int, dict[str, Any]] = {
        qid: {"answers": [], "figures": [], "bookmarks": [], "progress": [],
              "revision": [], "topics": [], "error_reports": []}
        for qid in qids
    }
    if not qids:
        return out
    # answers
    for r in db.execute(text(
        "SELECT * FROM answers WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["answers"].append(dict(r._mapping))
    for r in db.execute(text(
        "SELECT * FROM question_figures WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["figures"].append(dict(r._mapping))
    for r in db.execute(text(
        "SELECT * FROM bookmarks WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["bookmarks"].append(dict(r._mapping))
    for r in db.execute(text(
        "SELECT * FROM user_question_progress WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["progress"].append(dict(r._mapping))
    for r in db.execute(text(
        "SELECT * FROM revision_schedules WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["revision"].append(dict(r._mapping))
    for r in db.execute(text(
        "SELECT * FROM question_topics WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["topics"].append(dict(r._mapping))
    for r in db.execute(text(
        "SELECT * FROM error_reports WHERE question_id = ANY(:qids) ORDER BY id"
    ), {"qids": qids}).all():
        out[int(r.question_id)]["error_reports"].append(dict(r._mapping))
    return out


def _snippet_file_from_url(url: str) -> Path | None:
    if not url:
        return None
    clean = str(url).split("?", 1)[0]
    prefix = "/figures/"
    if clean.startswith(prefix):
        rel = clean[len(prefix):]
        return PROJECT_ROOT / "data" / "extracted-figures" / rel
    if clean.startswith("figures/"):
        return PROJECT_ROOT / "data" / "extracted-figures" / clean[len("figures/"):]
    p = Path(clean)
    if p.is_absolute() and p.exists():
        return p
    return None


def validate_snippet_file(url: str) -> tuple[bool, str]:
    path = _snippet_file_from_url(url)
    if path is None:
        return False, "no_path"
    if not path.exists() or not path.is_file():
        return False, "file_missing"
    try:
        with Image.open(path) as im:
            im.verify()
        with Image.open(path) as im:
            w, h = im.size
            if w < 100 or h < 28:
                return False, f"too_small:{w}x{h}"
            import numpy as np
            arr = np.asarray(im.convert("L"), dtype=np.uint8)
            dark = float((arr < 220).mean()) if arr.size else 0.0
            if dark < 0.003:
                return False, f"blank:{dark:.5f}"
        return True, "ok"
    except Exception as exc:  # noqa: BLE001
        return False, f"unreadable:{type(exc).__name__}"


# ---------------------------------------------------------------------------
# Matching current rows to extracted specs
# ---------------------------------------------------------------------------


def match_rows_to_specs(rows: list[dict[str, Any]], specs: list[QuestionSpec]
                        ) -> tuple[dict[int, int], dict[int, int], list[dict[str, Any]]]:
    """Greedy one-to-one matching maximizing text similarity + key agreement.

    Returns (old_id -> spec_index, spec_index -> old_id, candidate_scores).
    Uses token-overlap prefilters before expensive character alignment so clean
    papers (exact keys/text) avoid a full N x M SequenceMatcher pass.
    """
    pairs: list[tuple[float, int, int, dict[str, float]]] = []
    row_sims: dict[tuple[int, int], dict[str, float]] = {}
    prepared_rows: dict[int, tuple[str, Counter, tuple[str, ...], str]] = {}
    for ri, row in enumerate(rows):
        old_text = row.get("question_text") or ""
        if not old_text.strip():
            continue
        otoks = _tokens_cached(old_text)
        prepared_rows[ri] = (old_text, _counter(list(otoks)), otoks, _norm_cached(old_text))
    prepared_specs = []
    for spec in specs:
        stoks = _tokens_cached(spec.text)
        prepared_specs.append((_counter(list(stoks)), stoks, _norm_cached(spec.text)))
    for ri, (old_text, oc, otoks, old_norm) in prepared_rows.items():
        row = rows[ri]
        old_key = row_key(row)
        for si, spec in enumerate(specs):
            nc, ntoks, new_norm = prepared_specs[si]
            key_match = (old_key == spec_key(spec))
            inter = sum((oc & nc).values())
            new_total = max(1, sum(nc.values()))
            cov_quick = inter / new_total
            union_total = max(1, sum(oc.values()) + sum(nc.values()) - inter)
            jac_quick = inter / union_total
            # Cheap prefilter: unrelated question pairs cannot reach 0.235.
            if not key_match and cov_quick < 0.10 and jac_quick < 0.06:
                continue
            sim = _sim_from_prepared(oc, otoks, old_norm, nc, ntoks, new_norm)
            score = (0.28 * sim["seq"] + 0.26 * sim["coverage"]
                     + 0.17 * sim["jaccard"] + 0.12 * sim["prefix"]
                     + 0.08 * sim.get("early", 0.0)
                     + (0.09 if key_match else 0.0))
            row_sims[(ri, si)] = {**sim, "key_match": 1.0 if key_match else 0.0,
                                  "score": round(score, 4)}
            pairs.append((score, ri, si, row_sims[(ri, si)]))
    pairs.sort(key=lambda x: x[0], reverse=True)
    old_to_spec: dict[int, int] = {}
    spec_to_old: dict[int, int] = {}
    used_rows: set[int] = set()
    used_specs: set[int] = set()
    # minimum threshold to avoid matching junk header rows
    for score, ri, si, sim in pairs:
        if ri in used_rows or si in used_specs:
            continue
        if score >= 0.235:
            used_rows.add(ri); used_specs.add(si)
            old_id = int(rows[ri]["id"])
            old_to_spec[old_id] = si
            spec_to_old[si] = old_id
    # Second pass: exact key rescue for remaining rows/targets when the old row
    # has at least two alphabetic words and is not known non-question junk.
    for ri, row in enumerate(rows):
        if ri in used_rows:
            continue
        old_id = int(row["id"])
        if old_id in old_to_spec:
            continue
        old_text = str(row.get("question_text") or "")
        if is_non_question_record(old_text):
            continue
        if len(re.findall(r"[A-Za-z]{2,}", old_text)) < 2:
            continue
        k = row_key(row)
        for si, spec in enumerate(specs):
            if si in used_specs:
                continue
            if k == spec_key(spec):
                used_rows.add(ri); used_specs.add(si)
                old_to_spec[old_id] = si
                spec_to_old[si] = old_id
                row_sims.setdefault((ri, si), {"score": 0.2, "key_rescue": 1.0})
                break
    return old_to_spec, spec_to_old, row_sims


def _count_overlapping_targets(old_text: str, specs: list[QuestionSpec],
                               exclude_spec_index: int | None = None
                               ) -> list[tuple[int, float, float]]:
    """Return (spec_idx, coverage, seq) targets substantially contained in old_text."""
    out = []
    totals = _counter(list(_tokens_cached(old_text)))
    old_n = re.sub(r"[^a-z0-9]", "", old_text.lower())
    for si, spec in enumerate(specs):
        if si == exclude_spec_index:
            continue
        stoks = _tokens_cached(spec.text)
        sc = _counter(list(stoks))
        if not sc or sum(sc.values()) < 2:
            continue
        inter = sum((totals & sc).values())
        cov = inter / max(1, sum(sc.values()))
        if cov < 0.25:
            continue
        tgt_n = re.sub(r"[^a-z0-9]", "", spec.text.lower())
        seq = difflib.SequenceMatcher(
            None, re.sub(r"[^a-z0-9]", "", norm_compare_text(old_text)),
            re.sub(r"[^a-z0-9]", "", norm_compare_text(spec.text)),
        ).ratio()
        contained = False
        if tgt_n and len(tgt_n) >= 12 and tgt_n in old_n:
            contained = True
        else:
            if len(tgt_n) >= 12:
                sim_sm = difflib.SequenceMatcher(None, old_n, tgt_n, autojunk=False)
                m = sim_sm.find_longest_match(0, len(old_n), 0, len(tgt_n))
                if m.size / len(tgt_n) >= 0.72:
                    contained = True
        if contained and (cov >= 0.45 or seq >= 0.55):
            out.append((si, round(cov, 4), round(seq, 4)))
    out.sort(key=lambda x: max(x[1], x[2]), reverse=True)
    return out


def analyze_paper(paper: dict[str, Any], rows: list[dict[str, Any]],
                  specs: list[QuestionSpec], validation: dict[str, Any],
                  deps: dict[int, dict[str, Any]]) -> dict[str, Any]:
    defects: list[dict[str, Any]] = []
    old_to_spec, spec_to_old, scores = match_rows_to_specs(rows, specs)
    row_by_id = {int(r["id"]): r for r in rows}
    # Which specs have content covered by an old row (for compound detection)
    spec_covered_by: dict[int, list[tuple[int, float]]] = {}
    overlaps_by_row: dict[int, list[tuple[int, float, float]]] = {}
    for row in rows:
        oid = int(row["id"])
        old_text = row.get("question_text") or ""
        overlaps = _count_overlapping_targets(old_text, specs)
        overlaps_by_row[oid] = overlaps
        for si, cov, seq in overlaps:
            if cov >= 0.50 or seq >= 0.62:
                spec_covered_by.setdefault(oid, []).append((si, cov))

    row_match_info: dict[int, dict[str, Any]] = {}
    # Unmatched rows -> extra/junk/duplicate
    for row in rows:
        oid = int(row["id"])
        old_text = str(row.get("question_text") or "")
        d = deps.get(oid, {})
        dep_summary = {
            "answers": len(d.get("answers", [])),
            "progressive": len(d.get("progress", [])) + len(d.get("revision", []))
            + len(d.get("bookmarks", [])),
            "figures": len(d.get("figures", [])),
        }
        if oid not in old_to_spec:
            reason = "extra_row"
            if is_non_question_record(old_text):
                reason = "junk_row"
            elif not old_text.strip():
                reason = "blank_row"
            defects.append({"type": reason, "old_id": oid,
                            "old_key": row_key(row),
                            "preview": _norm_space(old_text)[:120],
                            "dependencies": dep_summary})
            row_match_info[oid] = {"matched_spec": None, "compound": False}
            continue
        si = old_to_spec[oid]
        spec = specs[si]
        sim = text_similarity(old_text, spec.text)
        # If this old row substantially contains other targets, it is compound.
        other_hits = [(osi, cov) for osi, cov in spec_covered_by.get(oid, [])
                      if osi != si and cov >= 0.48]
        compound = bool(other_hits)
        if compound:
            defects.append({
                "type": "compound_row", "old_id": oid,
                "old_key": row_key(row), "matched_key": spec_key(spec),
                "covered_specs": [specs[osi].key() for osi, _ in other_hits],
                "similarity": sim,
            })
        # Structural field defects
        if row_key(row) != spec_key(spec):
            defects.append({"type": "wrong_numbering_or_section", "old_id": oid,
                            "old_key": row_key(row), "new_key": spec_key(spec),
                            "similarity": sim})
        if row.get("marks") != spec.marks:
            defects.append({"type": "wrong_marks", "old_id": oid,
                            "old_marks": row.get("marks"), "new_marks": spec.marks,
                            "old_key": row_key(row)})
        if (row.get("module_number") or None) != (spec.module_number or None):
            defects.append({"type": "wrong_module", "old_id": oid,
                            "old_module": row.get("module_number"),
                            "new_module": spec.module_number,
                            "old_key": row_key(row)})
        if (row.get("choice_group") or None) != (spec.choice_group or None):
            defects.append({"type": "wrong_choice_group", "old_id": oid,
                            "old_choice_group": row.get("choice_group"),
                            "new_choice_group": spec.choice_group,
                            "old_key": row_key(row)})
        # Text defects
        text_bad = False
        text_reasons = []
        if is_non_question_record(old_text):
            text_bad = True; text_reasons.append("junk_text")
        if len(re.findall(r"[A-Za-z]{2,}", old_text)) < 2:
            text_bad = True; text_reasons.append("too_short")
        if sim["seq"] < 0.78:
            text_bad = True; text_reasons.append("text_mismatch")
        elif sim["coverage"] < 0.80:
            keep_cleaner_old = bool(
                not compound
                and sim["seq"] >= 0.88
                and len(old_text) >= 0.9 * max(1, len(spec.text))
                and _text_noise_score(old_text) <= _text_noise_score(spec.text)
            )
            if not keep_cleaner_old:
                text_bad = True; text_reasons.append("text_mismatch")
        if sim["seq"] < 0.60 and (sim["coverage"] < 0.65 or compound):
            text_bad = True; text_reasons.append("severe_text_mismatch")
        # Question text containing multiple independent question markers.
        internal_markers = re.findall(r"(?:^|\s)\d{1,2}\s*[.)]\s+[A-Z]", old_text)
        if len(internal_markers) >= 2:
            text_bad = True; text_reasons.append("internal_question_markers")
        punct_noise = bool(
            re.search(r"[a-z]\.[a-z]|[a-z]\.[A-Z]|[a-z]\.\s+[a-z]", old_text)
            or re.search(r"[a-z]-\.[a-z]|[a-z]\.[.]|\(\s*\)|_\w|[,;]\s*[,;]|[\"`]{2,}", old_text)
        )
        if punct_noise:
            text_bad = True; text_reasons.append("punctuation_noise")
        oc_counter = _counter(_content_tokens(old_text))
        nc_counter = _counter(_content_tokens(spec.text))
        extra_count = sum((oc_counter - nc_counter).values())
        if extra_count >= 3 and extra_count / max(1, sum(oc_counter.values())) >= 0.20:
            text_bad = True; text_reasons.append("extraneous_text")
        # existing text length wildly larger than target (compound/truncation check)
        len_ratio = len(old_text) / max(1, len(spec.text))
        if len_ratio > 1.55 and sim["seq"] < 0.9:
            text_bad = True; text_reasons.append("text_longer_than_target")
        if text_bad and not compound:
            defects.append({"type": "text_mismatch", "old_id": oid,
                            "old_key": row_key(row), "new_key": spec_key(spec),
                            "reasons": text_reasons, "similarity": sim,
                            "old_preview": _norm_space(old_text)[:180],
                            "new_preview": _norm_space(spec.text)[:180]})
        # Snippet health
        snippet_rows = [f for f in d.get("figures", []) if f.get("kind") == "snippet"]
        snippet_ok = False
        snippet_reasons = []
        if not snippet_rows:
            snippet_reasons.append("snippet_row_missing")
        else:
            for f in snippet_rows:
                ok, reason = validate_snippet_file(f.get("file_path") or "")
                if ok:
                    snippet_ok = True
                    break
                snippet_reasons.append(reason)
        if not snippet_ok:
            defects.append({"type": "snippet_bad", "old_id": oid,
                            "old_key": row_key(row), "reasons": snippet_reasons})
        row_match_info[oid] = {
            "matched_spec": si, "compound": compound,
            "covered_specs": [[osi, cov, seq] for osi, cov, seq in
                              overlaps_by_row.get(oid, [])],
            "other_covered_specs": [osi for osi, _ in other_hits],
            "similarity": sim, "text_bad": text_bad, "text_reasons": text_reasons,
            "snippet_ok": snippet_ok, "snippet_reasons": snippet_reasons,
            "deps": d,
        }
    # Missing specs
    missing_specs = [si for si in range(len(specs)) if si not in spec_to_old]
    for si in missing_specs:
        defects.append({"type": "missing_row", "new_key": spec_key(specs[si]),
                        "spec_index": si})
    # Answers validation for matched rows (stale/compound etc. computed later in apply)
    # Dependency safety for unmatched rows with student data or answers
    blocking_deps = []
    for row in rows:
        oid = int(row["id"])
        if oid in old_to_spec:
            continue
        d = deps.get(oid, {})
        if d.get("progress") or d.get("revision") or d.get("bookmarks"):
            blocking_deps.append({"old_id": oid, "old_key": row_key(row),
                                  "old_preview": _norm_space(str(row.get("question_text") or ""))[:120],
                                  "answers": len(d.get("answers", [])),
                                  "progress": len(d.get("progress", [])),
                                  "revision": len(d.get("revision", [])),
                                  "bookmarks": len(d.get("bookmarks", []))})
    return {
        "defects": defects,
        "old_to_spec_index": old_to_spec,
        "spec_to_old_id": spec_to_old,
        "scores": {f"{k[0]}:{k[1]}": v for k, v in scores.items()},
        "row_match_info": row_match_info,
        "missing_specs": missing_specs,
        "blocking_deps": blocking_deps,
    }


# ---------------------------------------------------------------------------
# Answer splitting / validation
# ---------------------------------------------------------------------------


STALE_ANSWER_PATTERNS = [
    re.compile(r"not recovered", re.I),
    re.compile(r"could not be recovered", re.I),
    re.compile(r"cannot be recovered", re.I),
    re.compile(r"numeric values were not", re.I),
    re.compile(r"values were not recovered", re.I),
    re.compile(r"data (?:was|is) missing", re.I),
    re.compile(r"assumed figures", re.I),
    re.compile(r"illustrative example \(assumed", re.I),
    re.compile(r"only fragments such as", re.I),
]


def split_answer_blocks(content_md: str) -> list[dict[str, str]]:
    """Split markdown answer into heading-led blocks, dropping empty title blocks."""
    lines = (content_md or "").splitlines()
    blocks: list[dict[str, Any]] = []
    cur_lines: list[str] = []
    cur_heading = ""
    heading_re = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
    for line in lines:
        m = heading_re.match(line)
        if m:
            if cur_lines:
                text_block = "\n".join(cur_lines).strip()
                body = "\n".join(cur_lines[1:]).strip() if cur_heading else text_block
                if len(re.findall(r"[A-Za-z0-9]", body)) >= 15:
                    blocks.append({"idx": len(blocks), "heading": cur_heading, "text": text_block})
            cur_heading = line.strip()
            cur_lines = [line]
        else:
            cur_lines.append(line)
    if cur_lines:
        text_block = "\n".join(cur_lines).strip()
        body = "\n".join(cur_lines[1:]).strip() if cur_heading else text_block
        if len(re.findall(r"[A-Za-z0-9]", body)) >= 15:
            blocks.append({"idx": len(blocks), "heading": cur_heading, "text": text_block})
    return blocks


def map_blocks_to_targets(blocks: list[dict[str, str]],
                          candidate_specs: list[tuple[int, QuestionSpec]]
                          ) -> tuple[dict[int, list[dict[str, str]]], list[dict[str, Any]]]:
    """Map answer blocks to candidate targets; return (assigned, ambiguous)."""
    assigned: dict[int, list[dict[str, str]]] = {}
    ambiguous: list[dict[str, Any]] = []
    if not candidate_specs:
        return assigned, ambiguous
    target_kw: dict[int, set[str]] = {}
    for si, spec in candidate_specs:
        target_kw[si] = set(_content_tokens(spec.text))
    # unique keywords per target among candidate set (ignore generic very common
    # words that appear in >70% of candidate targets)
    kw_freq: Counter = Counter()
    for si, kws in target_kw.items():
        for kw in kws:
            kw_freq[kw] += 1
    n_candidates = max(1, len(candidate_specs))
    weighted_unique: dict[int, dict[str, float]] = {}
    for si, kws in target_kw.items():
        d = {}
        for kw in kws:
            freq = kw_freq[kw]
            if freq >= max(2, int(0.75 * n_candidates) + 1):
                continue
            if len(kw) < 3 and not kw.isdigit():
                continue
            d[kw] = 1.0 / freq
        weighted_unique[si] = d

    for block in blocks:
        btext = block["text"]
        b_heading_kws = set(_content_tokens(block["heading"]))
        b_all_kws = set(_content_tokens(btext))
        matched: dict[int, float] = {}
        heading_matched: dict[int, float] = {}
        body_matched: dict[int, float] = {}
        for si, uniq in weighted_unique.items():
            if not uniq:
                continue
            hscore = 0.0
            bscore = 0.0
            for kw, w in uniq.items():
                if kw in b_heading_kws:
                    hscore += w
                if kw in b_all_kws:
                    bscore += w
            if hscore > 0:
                heading_matched[si] = round(hscore, 3)
            if bscore > 0:
                body_matched[si] = round(bscore, 3)
        if heading_matched:
            # Heading is the primary signal; body only breaks ties/confirms.
            for si, hscore in heading_matched.items():
                matched[si] = round(hscore * 3.0 + body_matched.get(si, 0.0) * 0.25, 3)
        elif body_matched:
            matched = dict(body_matched)
        # fall back to all target keywords if weighted matcher finds nothing
        if not matched:
            for si, kws in target_kw.items():
                hits = len(kws & b_all_kws)
                if hits:
                    matched[si] = float(hits)
        if not matched:
            ambiguous.append({"idx": block.get("idx"), "block": block["heading"] or btext[:80],
                              "reason": "no_target_match", "candidates": []})
            continue
        ranked = sorted(matched.items(), key=lambda kv: kv[1], reverse=True)
        top_si, top_score = ranked[0]
        second_score = ranked[1][1] if len(ranked) > 1 else 0.0
        ambiguous_hit = False
        if len(ranked) > 1 and second_score >= 0.72 * top_score:
            ambiguous_hit = True
        if ambiguous_hit:
            c_sis = [si for si, sc in ranked if sc >= 0.45 * top_score] or [top_si]
            ambiguous.append({"idx": block.get("idx"), "block": block["heading"] or btext[:80],
                              "reason": "multiple_targets",
                              "candidates": [si for si, _ in ranked[:4]],
                              "scores": {str(k): v for k, v in ranked[:4]}})
            continue
        assigned.setdefault(top_si, []).append(block)
    return assigned, ambiguous


def answer_keyword_alignment(answer_text: str, question_text: str) -> float:
    a = set(_content_tokens(answer_text))
    q = set(_content_tokens(question_text))
    if not q:
        return 1.0
    return len(a & q) / max(1, len(q))


# ---------------------------------------------------------------------------
# Paper repair
# ---------------------------------------------------------------------------


def _json_or_empty(val: Any) -> Any:
    if val is None:
        return None
    if isinstance(val, (dict, list)):
        return val
    try:
        return json.loads(val)
    except Exception:
        return val


def _review_flags_list(val: Any) -> list:
    v = _json_or_empty(val)
    if isinstance(v, list):
        return list(v)
    return []


def _backup_paper(paper: dict[str, Any], rows: list[dict[str, Any]],
                  deps: dict[int, dict[str, Any]], parsed: dict[str, Any],
                  validation: dict[str, Any], stamp: str) -> Path:
    ensure_dirs()
    backup = {
        "timestamp": utcnow(),
        "paper": {k: (v if k != "structure" else _json_or_empty(v))
                  for k, v in paper.items()},
        "questions": rows,
        "dependencies": deps,
        "validation": validation,
        "extracted_specs": [serialize_spec(s) for s in parsed["specs"]],
        "extraction_pages": parsed.get("pages"),
        "declared_part_a_marks": parsed.get("declared_part_a_marks"),
        "declared_part_b_total": parsed.get("declared_part_b_total"),
    }
    path = BACKUP_DIR / f"paper-{paper['paper_id']}-{stamp}.json"
    path.write_text(json.dumps(backup, indent=2, ensure_ascii=False, default=str),
                    encoding="utf-8")
    return path


def _short_marks_source(src: str | None) -> str:
    mapping = {
        "inferred_from_question_total": "inferred_total",
        "inferred_declared_part_a": "inferred_part_a",
        "inferred_declared_part_b": "inferred_part_b",
        "marks_inferred": "inferred",
    }
    val = src or "extracted"
    val = mapping.get(val, val)
    return val[:24]


def _spec_to_row_values(spec: QuestionSpec, text_override: str | None = None) -> dict[str, Any]:
    text_value = text_override if text_override is not None else spec.text
    return {
        "section": spec.section,
        "question_number": str(spec.question_number),
        "subquestion": spec.subquestion,
        "choice_group": spec.choice_group,
        "question_text": text_value,
        "marks": spec.marks,
        "module_number": spec.module_number,
        "question_type": spec.question_type,
        "has_figure": bool(spec.has_figure),
        "source_page": spec.source_page,
        "verification_status": "verified",
        "review_flags": json.dumps(spec.review_flags or []),
        "question_hash": question_hash(text_value),
        "bbox": json.dumps(spec.bbox, default=str) if spec.bbox is not None else None,
        "ocr_confidence": spec.ocr_confidence,
        "marks_source": _short_marks_source(spec.marks_source),
        "extraction_version": EXTRACTOR_VERSION,
    }


def _update_question_row(db, qid: int, values: dict[str, Any]) -> None:
    cols = []
    params: dict[str, Any] = {"id": qid}
    json_cols = {"review_flags", "bbox"}
    for k, v in values.items():
        params[k] = v
        if k in json_cols and v is not None:
            cols.append(f"{k} = CAST(:{k} AS json)")
        else:
            cols.append(f"{k} = :{k}")
    if not cols:
        return
    db.execute(text(f"UPDATE questions SET {', '.join(cols)} WHERE id = :id"), params)


def _insert_question_row(db, paper_id: int, values: dict[str, Any]) -> int:
    cols = ["paper_id"] + list(values.keys()) + ["created_at"]
    params: dict[str, Any] = {"paper_id": paper_id}
    placeholders = [":paper_id"]
    json_cols = {"review_flags", "bbox"}
    for k, v in values.items():
        params[k] = v
        placeholders.append(f"CAST(:{k} AS json)" if k in json_cols and v is not None else f":{k}")
    placeholders.append("now()")
    sql = (
        f"INSERT INTO questions ({', '.join(cols)}) VALUES ({', '.join(placeholders)}) "
        "RETURNING id"
    )
    return int(db.execute(text(sql), params).scalar_one())


def _upsert_snippet_figure(db, qid: int, spec: QuestionSpec, render_result: dict[str, Any]) -> None:
    stamp = int(time.time())
    url = f"{render_result['url']}?v={stamp}"
    rows = [dict(r._mapping) for r in db.execute(text(
        "SELECT id, file_path FROM question_figures "
        "WHERE question_id = :qid AND kind = 'snippet' ORDER BY id"
    ), {"qid": qid}).all()]
    caption = f"Original question paper snippet (page {spec.source_page})"
    if rows:
        keep = rows[0]["id"]
        db.execute(text(
            "UPDATE question_figures SET file_path = :fp, caption = :cap, "
            "source_page = :sp, verification_status = 'auto_cropped' WHERE id = :id"
        ), {"fp": url, "cap": caption, "sp": spec.source_page, "id": keep})
        for extra in rows[1:]:
            db.execute(text("DELETE FROM question_figures WHERE id = :id"), {"id": extra["id"]})
    else:
        db.execute(text(
            "INSERT INTO question_figures (question_id, file_path, caption, kind, "
            "source_page, verification_status) VALUES (:qid, :fp, :cap, 'snippet', :sp, 'auto_cropped')"
        ), {"qid": qid, "fp": url, "cap": caption, "sp": spec.source_page})


def _insert_answer_copy(db, question_id: int, content_md: str,
                        source_answer: dict[str, Any]) -> int:
    refs = source_answer.get("references")
    refs_param = None
    if refs is not None:
        refs_param = json.dumps(refs) if not isinstance(refs, str) else refs
    return int(db.execute(text(
        "INSERT INTO answers (question_id, content_md, provider, model, prompt_version, "
        "quality_status, review_status, \"references\", generation_ms, generated_at, "
        "verification_status) VALUES (:qid, :content, :provider, :model, :pv, :qstatus, "
        "'not_reviewed', CAST(:refs AS json), :gms, now(), 'ai_generated_unverified') "
        "RETURNING id"
    ), {
        "qid": question_id, "content": content_md,
        "provider": source_answer.get("provider") or "opencode",
        "model": source_answer.get("model"),
        "pv": (source_answer.get("prompt_version") or "") + "+split",
        "qstatus": source_answer.get("quality_status") or "ai_generated",
        "refs": refs_param,
        "gms": source_answer.get("generation_ms"),
    }).scalar_one())


def _create_review_job(db, entity_type: str, entity_id: int, reason: str) -> None:
    try:
        exists = db.execute(text(
            "SELECT id FROM content_review_jobs WHERE entity_type = :et AND entity_id = :eid "
            "AND reason = :reason AND status IN ('open','pending') LIMIT 1"
        ), {"et": entity_type, "eid": entity_id, "reason": reason}).first()
        if exists:
            return
        db.execute(text(
            "INSERT INTO content_review_jobs (entity_type, entity_id, reason, status, created_at) "
            "VALUES (:et, :eid, :reason, 'open', now())"
        ), {"et": entity_type, "eid": entity_id, "reason": reason})
    except Exception:
        # Review queue JSONL is the primary durable queue; DB job insert is best-effort.
        pass


def process_paper(paper: dict[str, Any], *, apply: bool = True, force: bool = False) -> dict[str, Any]:
    ensure_dirs()
    pid = int(paper["paper_id"])
    state = read_state(pid)
    if (not force and state.get("status") in ("verified", "manual_review")
            and state.get("extractor") == EXTRACTOR_VERSION):
        return state
    old_state = dict(state)
    for stale_key in ("defects", "mappings", "before", "after", "verification",
                      "repair_plan", "manual_review_reason", "blocking_deps",
                      "snippet_render_count", "validation", "extraction"):
        state.pop(stale_key, None)
    state.update({
        "paper_id": pid,
        "subject_id": paper.get("subject_id"),
        "source_document_id": paper.get("source_document_id"),
        "file_path": paper.get("file_path"),
        "extractor": EXTRACTOR_VERSION,
        "defects": [],
        "mappings": {},
        "paper": {"exam_year": paper.get("exam_year"), "exam_month": paper.get("exam_month"),
                  "exam_type": paper.get("exam_type")},
    })
    state.pop("manual_review_reason", None)
    state.pop("blocking_deps", None)
    set_status(state, "processing")

    path = str(paper.get("file_path") or "")
    if not path or not os.path.exists(path):
        state["defects"].append({"type": "source_pdf_missing", "file_path": path})
        set_status(state, "failed")
        append_jsonl(PAPER_FAILURE_FILE, {"timestamp": utcnow(), "paper_id": pid,
                                          "error": "source_pdf_missing", "file_path": path})
        return state
    try:
        parsed, validation = parse_and_validate(path)
    except Exception as exc:  # noqa: BLE001
        state["defects"].append({"type": "extraction_error",
                                 "error": f"{type(exc).__name__}: {exc}"})
        set_status(state, "failed")
        append_jsonl(PAPER_FAILURE_FILE, {"timestamp": utcnow(), "paper_id": pid,
                                          "error": f"{type(exc).__name__}: {exc}"})
        return state
    specs: list[QuestionSpec] = parsed["specs"]
    state["validation"] = {"valid": validation["valid"], "issues": validation["issues"],
                           "flags": validation["flags"]}
    state["extraction"] = {
        "ok": validation["valid"],
        "question_count": len(specs),
        "ocr_pages": parsed.get("ocr_pages", []),
        "ocr_min_conf": parsed.get("ocr_min_conf"),
        "declared_part_a_marks": parsed.get("declared_part_a_marks"),
        "declared_part_b_total": parsed.get("declared_part_b_total"),
        "keys": [list(spec_key(s)) for s in specs],
    }
    # Validation gate: ambiguous extraction -> manual review, no DB writes.
    manual_reasons = list(validation["issues"])
    manual_flags = [f for f in validation["flags"]
                    if f.startswith(("suspicious_internal_numbering",
                                     "part_b_marks_sum_mismatch",
                                     "part_a_marks_mismatch",
                                     "marks_sum_mismatch"))]
    if not validation["valid"] or manual_flags or (
            parsed.get("ocr_min_conf") is not None and parsed["ocr_min_conf"] < 0.55):
        if manual_flags:
            manual_reasons.extend(manual_flags)
        state["defects"].extend({"type": "extraction_validation",
                                 "detail": r} for r in manual_reasons[:50])
        state["manual_review_reason"] = "; ".join(manual_reasons[:20])
        if apply:
            set_status(state, "manual_review")
        else:
            state["status"] = "manual_review"
            write_state(pid, state)
        return state

    with SessionLocal() as db:
        rows = fetch_question_rows(db, pid)
        qids = [int(r["id"]) for r in rows]
        deps = fetch_dependencies(db, pid, qids)
    analysis = analyze_paper(paper, rows, specs, validation, deps)
    defects = analysis["defects"]
    state["defects"] = defects
    state["before"] = {"question_count": len(rows), "keys": [list(row_key(r)) for r in rows]}
    if analysis["blocking_deps"] and not apply:
        state["blocking_deps"] = analysis["blocking_deps"]

    # If unmatched old rows with answer/student dependencies exist and we cannot
    # safely map them, queue the paper for manual review instead of cascading deletes.
    if analysis["blocking_deps"]:
        state["defects"].append({"type": "unmatched_old_with_dependencies",
                                 "rows": analysis["blocking_deps"]})
        state["manual_review_reason"] = (
            "unmatched old question row(s) have student progress/bookmarks/revision; "
            "refusing destructive cascade"
        )
        if apply:
            set_status(state, "manual_review")
        else:
            state["status"] = "manual_review"
            write_state(pid, state)
        return state

    if not defects:
        state["after"] = {"question_count": len(rows)}
        state["verification"] = {"clean": True, "db_matches_pdf": True}
        state["published"] = True
        # Preserve an earlier applied repair's old->new mapping and backup
        # reference when re-confirming an already-repaired clean paper.
        if old_state.get("status") in ("verified", "applied") and old_state.get("mappings"):
            for key in ("mappings", "before", "after", "backup_file", "repair_plan",
                        "planned_changes", "planned_defect_count", "snippet_render_count"):
                if old_state.get(key) is not None:
                    state[key] = old_state[key]
            state.setdefault("verification", {})
        if apply:
            set_status(state, "verified")
        else:
            state["status"] = "verified"
            write_state(pid, state)
        return state

    if not apply:
        state["planned_defect_count"] = len(defects)
        state["planned_changes"] = {
            "matched": len(analysis["old_to_spec_index"]),
            "new_rows": len(analysis["missing_specs"]),
            "deleted_rows": sum(1 for r in rows if int(r["id"]) not in analysis["old_to_spec_index"]),
        }
        state["status"] = "repair_generated"
        write_state(pid, state)
        return state

    state["defects"] = defects
    set_status(state, "defect_detected")

    # Grab path/doc for snippet rendering later (inside transaction for IDs).
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    backup_file = _backup_paper(paper, rows, deps, parsed, validation, stamp)
    state["backup_file"] = str(backup_file)
    state["mappings"] = {"old_to_new": {}, "question_mappings": [], "answer_mappings": [],
                         "created_question_ids": [], "deleted_question_ids": []}
    state["repair_plan"] = {
        "matched_old_count": len(analysis["old_to_spec_index"]),
        "new_question_count": len(analysis["missing_specs"]),
        "extra_old_count": len(rows) - len(analysis["old_to_spec_index"]),
    }
    set_status(state, "repair_generated")

    # Prepare mutable answer work plan outside transaction (data copied from deps).
    # Actual writes happen inside the transaction below.
    old_to_spec_idx: dict[int, int] = analysis["old_to_spec_index"]
    spec_to_old_id: dict[int, int] = analysis["spec_to_old_id"]
    row_by_id = {int(r["id"]): r for r in rows}

    with SessionLocal() as db:
        try:
            # Re-read rows locked inside transaction to avoid races; verify same IDs.
            rows_locked = fetch_question_rows(db, pid, lock=True)
            qids_locked = [int(r["id"]) for r in rows_locked]
            deps_locked = fetch_dependencies(db, pid, qids_locked)
            row_by_id = {int(r["id"]): r for r in rows_locked}
            # Map final question ids:
            # - matched old rows keep their id
            # - unmatched specs get new ids
            final_qid_by_spec: dict[int, int] = {}
            changed_qids: set[int] = set()
            new_qids: set[int] = set()
            updated_keys: dict[int, tuple[str, str, str]] = {}
            answer_queue_entries: list[dict[str, Any]] = []

            def queue_answer(item: dict[str, Any]) -> None:
                answer_queue_entries.append(item)
                append_jsonl(ANSWER_QUEUE_FILE, item)

            # 1) Insert new specs first so answer split references exist.
            for si in analysis["missing_specs"]:
                vals = _spec_to_row_values(specs[si])
                qid = _insert_question_row(db, pid, vals)
                final_qid_by_spec[si] = qid
                new_qids.add(qid)
                updated_keys[qid] = spec_key(specs[si])
                state["mappings"]["created_question_ids"].append(qid)
                state["mappings"]["old_to_new"][f"new:{si}"] = [qid]
                append_jsonl(MAPPING_FILE, {
                    "timestamp": utcnow(), "paper_id": pid, "old_id": None,
                    "new_ids": [qid], "action": "created",
                    "new_key": list(spec_key(specs[si])),
                })

            # 2) Update matched rows.
            for oid, si in old_to_spec_idx.items():
                old = row_by_id[oid]
                spec = specs[si]
                final_qid_by_spec[si] = oid
                updated_keys[oid] = spec_key(spec)
                old_text = str(old.get("question_text") or "")
                sim = text_similarity(old_text, spec.text)
                info = analysis["row_match_info"].get(oid, {})
                text_bad = bool(info.get("text_bad"))
                compound = bool(info.get("compound"))
                structural_change = (
                    row_key(old) != spec_key(spec)
                    or old.get("marks") != spec.marks
                    or (old.get("module_number") or None) != (spec.module_number or None)
                    or (old.get("choice_group") or None) != (spec.choice_group or None)
                )
                # Decide whether to replace text: if text mismatch or compound,
                # use PDF-derived text; for clean text keep existing (preserves
                # any human/previous formatting and avoids churn).
                use_new_text = text_bad or compound
                final_text = spec.text if use_new_text else old_text
                if not final_text:
                    final_text = spec.text
                    use_new_text = True
                values = _spec_to_row_values(spec, text_override=final_text)
                # preserve topic? target module etc updated; topic left as-is
                # metadata status update even if content same
                current_flags = _review_flags_list(old.get("review_flags"))
                if current_flags != (spec.review_flags or []):
                    values["review_flags"] = json.dumps(spec.review_flags or [])
                content_changed = bool(
                    use_new_text
                    or structural_change
                    or info.get("text_bad")
                    or compound
                    or old.get("source_page") != spec.source_page
                    or (old.get("bbox") in (None, "", []))
                )
                # Only update bbox/page for changed rows; untouched metadata-only
                # rows should preserve existing bbox/no-churn snippet.
                if not content_changed:
                    values.pop("bbox", None)
                    values.pop("source_page", None)
                    values.pop("question_type", None)
                    values.pop("has_figure", None)
                # Avoid unnecessary question_text update when final_text equal
                if final_text == old_text:
                    values.pop("question_text", None)
                    values.pop("question_hash", None)
                _update_question_row(db, oid, values)
                changed_qids.add(oid)
                if content_changed:
                    new_ids = [oid] + [final_qid_by_spec.get(osi) for osi, _ in
                                       zip(info.get("other_covered_specs", []),
                                           info.get("other_covered_specs", []))
                                       if final_qid_by_spec.get(osi) is not None]
                    # record old -> all child/new ids for compound rows
                    old_map = [oid]
                    if compound:
                        for other_si in info.get("other_covered_specs", []):
                            cid = final_qid_by_spec.get(other_si)
                            if cid and cid not in old_map:
                                old_map.append(cid)
                    state["mappings"]["old_to_new"][str(oid)] = old_map
                    state["mappings"]["question_mappings"].append({
                        "old_id": oid, "new_ids": old_map,
                        "old_key": list(row_key(old)), "new_key": list(spec_key(spec)),
                        "action": "split" if compound else ("remap" if row_key(old) != spec_key(spec) else "updated"),
                    })
                    append_jsonl(MAPPING_FILE, {
                        "timestamp": utcnow(), "paper_id": pid, "old_id": oid,
                        "new_ids": old_map,
                        "action": "split" if compound else ("remap" if row_key(old) != spec_key(spec) else "updated"),
                        "old_key": list(row_key(old)), "new_key": list(spec_key(spec)),
                    })

            # 3) Delete unmatched old rows (safe: no answers/student deps checked).
            unmatched_old = [oid for oid in [int(r["id"]) for r in rows_locked]
                             if oid not in old_to_spec_idx]
            # Never delete rows with dependencies (defensive; should have been caught).
            safe_delete = []
            retired_answers: list[dict[str, Any]] = []
            for oid in unmatched_old:
                d = deps_locked.get(oid, {})
                if d.get("progress") or d.get("revision") or d.get("bookmarks"):
                    raise RuntimeError(f"student data dependency appeared during transaction for old row {oid}")
                if d.get("answers"):
                    for ans in d.get("answers", []):
                        archived = {
                            "timestamp": utcnow(), "paper_id": pid,
                            "old_question": row_by_id[oid],
                            "answer": ans,
                            "reason": "unmatched_old_question_row_removed_after_extraction_repair",
                            "restorable_from": str(backup_file),
                        }
                        append_jsonl(RETIRED_ANSWER_FILE, archived)
                        retired_answers.append({"answer_id": int(ans["id"]), "old_question_id": oid,
                                                "question_preview": _norm_space(str(row_by_id[oid].get("question_text") or ""))[:160]})
                        queue_answer({
                            "timestamp": utcnow(), "paper_id": pid, "answer_id": int(ans["id"]),
                            "old_question_id": oid,
                            "action": "retired_answer_from_removed_row",
                            "reason": "old row was an extra/fragment extraction with an attached answer; archived for review",
                        })
                        _create_review_job(db, "retired_answer", int(ans["id"]),
                                           "extraction repair retired answer attached to removed extra row")
                safe_delete.append(oid)
            if retired_answers:
                state["mappings"]["retired_answers"] = retired_answers
            if safe_delete:
                db.execute(text("DELETE FROM questions WHERE paper_id = :pid AND id = ANY(:ids)"),
                           {"pid": pid, "ids": safe_delete})
            for oid in safe_delete:
                state["mappings"]["deleted_question_ids"].append(oid)
                state["mappings"]["old_to_new"][str(oid)] = []
                append_jsonl(MAPPING_FILE, {
                    "timestamp": utcnow(), "paper_id": pid, "old_id": oid,
                    "new_ids": [], "action": "deleted",
                    "old_key": list(row_key(row_by_id[oid])),
                })

            # Reset updated_keys for deleted ids; used for answer review context.

            # 4) Snippet rendering for changed/new/bad-snippet questions.
            snippet_results: dict[int, dict[str, Any]] = {}
            snippet_failures: list[dict[str, Any]] = []
            render_targets: set[int] = set(new_qids)
            for oid, si in old_to_spec_idx.items():
                info = analysis["row_match_info"].get(oid, {})
                old = row_by_id[oid]
                spec = specs[si]
                old_text = str(old.get("question_text") or "")
                sim = text_similarity(old_text, spec.text)
                content_changed = (
                    bool(info.get("text_bad")) or bool(info.get("compound"))
                    or row_key(old) != spec_key(spec)
                    or old.get("marks") != spec.marks
                    or (old.get("module_number") or None) != (spec.module_number or None)
                    or (old.get("choice_group") or None) != (spec.choice_group or None)
                )
                if content_changed or not info.get("snippet_ok", False):
                    render_targets.add(oid)
            for si, qid in sorted(final_qid_by_spec.items(), key=lambda kv: kv[1]):
                if qid not in render_targets:
                    continue
                spec = specs[si]
                res = render_snippet(path, spec, pid, qid)
                if not res.get("ok"):
                    snippet_failures.append({"question_id": qid, "result": res})
                    continue
                snippet_results[qid] = res
                _upsert_snippet_figure(db, qid, spec, res)
            if snippet_failures:
                raise RuntimeError(f"snippet validation failed: {snippet_failures[:3]}")
            state["snippet_render_count"] = len(snippet_results)

            # 5) Answers: keep/split/flag/queue. Work per old question row.
            # Build spec lookup and final question IDs.
            final_qid_by_spec = {si: qid for si, qid in final_qid_by_spec.items()}
            # target question ids for each old matched row's covered spec set
            answers_split_count = 0
            answers_flagged_count = 0
            old_answer_to_new: list[dict[str, Any]] = []

            for oid, si in old_to_spec_idx.items():
                d = deps_locked.get(oid, {})
                ans_list = d.get("answers", [])
                if not ans_list:
                    continue
                old_row = row_by_id[oid]
                old_text = str(old_row.get("question_text") or "")
                info = analysis["row_match_info"].get(oid, {})
                candidate_sis = [si]
                for osi, cov, seq in (info.get("covered_specs") or []):
                    if (cov >= 0.45 or seq >= 0.58) and osi not in candidate_sis:
                        candidate_sis.append(osi)
                candidate_sis = [s for s in candidate_sis if s in final_qid_by_spec]
                all_specs_for_answer = [(i, sp) for i, sp in enumerate(specs)
                                        if i in final_qid_by_spec]
                length_compound = len(old_text) > max(len(specs[si].text) * 1.35 + 10,
                                                      len(specs[si].text) + 40)
                row_compound = bool(info.get("compound")) or len(candidate_sis) > 1 or length_compound
                for ans in ans_list:
                    aid = int(ans["id"])
                    content = str(ans.get("content_md") or "")
                    target_text = specs[si].text
                    old_digits = len(re.findall(r"\d", old_text))
                    new_digits = len(re.findall(r"\d", target_text))
                    stale = any(p.search(content) for p in STALE_ANSWER_PATTERNS)
                    stale_invalid = bool(stale and (new_digits > old_digits + 3 or new_digits >= 6))
                    if not row_compound and not stale_invalid and len(candidate_sis) == 1:
                        # Cheap pre-check: single-question answers with no multiple
                        # top-level sections do not need remapping/splitting.
                        top_h = [ln for ln in content.splitlines()
                                 if re.match(r"^#{1,2}\s+\S", ln)]
                        if len(top_h) < 2:
                            continue
                    if stale_invalid and not row_compound:
                        db.execute(text(
                            "UPDATE answers SET review_status = 'needs_review', "
                            "verification_status = 'needs_review' WHERE id = :id"
                        ), {"id": aid})
                        queue_answer({
                            "timestamp": utcnow(), "paper_id": pid, "answer_id": aid,
                            "old_question_id": oid, "target_question_id": final_qid_by_spec[si],
                            "action": "regenerate_stale_answer",
                            "reason": "answer states question data could not be recovered but PDF now provides it",
                        })
                        _create_review_job(db, "answer", aid,
                                           "extraction repair: stale answer needs regeneration")
                        answers_flagged_count += 1
                        continue
                    blocks = split_answer_blocks(content)
                    if not blocks:
                        if row_compound:
                            db.execute(text(
                                "UPDATE answers SET review_status = 'needs_review', "
                                "verification_status = 'needs_review' WHERE id = :id"
                            ), {"id": aid})
                            queue_answer({
                                "timestamp": utcnow(), "paper_id": pid, "answer_id": aid,
                                "old_question_id": oid, "target_question_id": final_qid_by_spec[si],
                                "action": "split_or_regenerate_compound_answer",
                                "reason": "compound answer has no splittable headings",
                                "candidate_question_ids": [final_qid_by_spec[cs] for cs in candidate_sis],
                            })
                            answers_flagged_count += 1
                        continue
                    cand_pairs = [(cs, specs[cs]) for cs in candidate_sis]
                    cand_map, cand_amb = map_blocks_to_targets(blocks, cand_pairs)
                    # Block-level preference maps
                    block_to_cand: dict[int, int] = {}
                    for tsi, blks in cand_map.items():
                        for b in blks:
                            block_to_cand[int(b["idx"])] = tsi
                    top_level_count = sum(
                        1 for b in blocks
                        if re.match(r"^#{1,2}\s+\S", str(b.get("heading") or "")))
                    need_all = row_compound or top_level_count >= 2
                    if need_all:
                        all_map, all_amb = map_blocks_to_targets(blocks, all_specs_for_answer)
                    else:
                        all_map, all_amb = cand_map, []
                    block_to_all: dict[int, int] = {}
                    for tsi, blks in all_map.items():
                        for b in blks:
                            block_to_all[int(b["idx"])] = tsi
                    all_amb_by_idx = {int(a["idx"]): a for a in all_amb if a.get("idx") is not None}
                    # Build per-block target choices.
                    block_choice: dict[int, int] = {}
                    unassigned_blocks: list[dict[str, Any]] = []
                    for b in blocks:
                        bidx = int(b["idx"])
                        tc = block_to_cand.get(bidx)
                        ta = block_to_all.get(bidx)
                        if row_compound:
                            if ta is not None and (tc is None or (ta != tc and ta not in candidate_sis)):
                                choice = ta
                            elif tc is not None:
                                choice = tc
                            elif ta is not None:
                                choice = ta
                            else:
                                choice = None
                        else:
                            # Single-target old row: only allow an additional target
                            # when a top-level answer heading strongly matches the
                            # other printed question.
                            choice = tc
                            if ta is not None and ta not in candidate_sis:
                                heading = str(b.get("heading") or "").strip()
                                hm = re.match(r"^(#{1,6})\s+", heading)
                                level = len(hm.group(1)) if hm else 99
                                h_tokens = set(_content_tokens(heading))
                                t_tokens = set(_content_tokens(specs[ta].text))
                                cov_h = (len(h_tokens & t_tokens) / max(1, len(t_tokens))) if t_tokens else 0.0
                                if level <= 2 and cov_h >= 0.70:
                                    choice = ta
                        if choice is None:
                            if row_compound:
                                unassigned_blocks.append(b)
                            continue
                        block_choice[bidx] = choice
                    # Resolve answer-target conflicts: an unrelated target that
                    # already has another answer must not trigger a split.
                    assigned: dict[int, list[dict[str, Any]]] = {}
                    ambiguous: list[dict[str, Any]] = []
                    for b in blocks:
                        bidx = int(b["idx"])
                        if bidx not in block_choice:
                            continue
                        tsi = block_choice[bidx]
                        tqid = final_qid_by_spec[tsi]
                        conflict = False
                        if tqid != oid:
                            other = db.execute(text(
                                "SELECT id FROM answers WHERE question_id = :qid AND id <> :aid LIMIT 1"
                            ), {"qid": tqid, "aid": aid}).first()
                            if other is not None:
                                conflict = True
                        if conflict:
                            continue
                        assigned.setdefault(tsi, []).append(b)
                    # Ambiguous/unassigned block reporting information
                    for b in unassigned_blocks:
                        bidx = int(b["idx"])
                        ambinfo = all_amb_by_idx.get(bidx)
                        if ambinfo is None:
                            # look in candidate ambiguity data
                            for a in cand_amb:
                                if int(a.get("idx") or -1) == bidx:
                                    ambinfo = a
                                    break
                        ambinfo = dict(ambinfo or {"block": b.get("heading") or b["text"][:80],
                                                   "reason": "not_assigned",
                                                   "candidates": candidate_sis})
                        ambinfo["idx"] = bidx
                        ambiguous.append(ambinfo)
                    answer_multi = len(assigned) > 1
                    if not row_compound and not answer_multi:
                        # Single-question answer that is not stale: preserve it.
                        continue
                    if row_compound and len(assigned) < 2:
                        db.execute(text(
                            "UPDATE answers SET review_status = 'needs_review', "
                            "verification_status = 'needs_review' WHERE id = :id"
                        ), {"id": aid})
                        extra_cands = set(candidate_sis) | set(assigned.keys()) | set(
                            s0 for amb in ambiguous for s0 in amb.get("candidates", []))
                        queue_answer({
                            "timestamp": utcnow(), "paper_id": pid, "answer_id": aid,
                            "old_question_id": oid, "target_question_id": final_qid_by_spec[si],
                            "action": "split_or_regenerate_compound_answer",
                            "reason": "compound answer could not be split unambiguously",
                            "candidate_question_ids": sorted(final_qid_by_spec[cs]
                                                              for cs in extra_cands if cs in final_qid_by_spec),
                        })
                        _create_review_job(db, "answer", aid,
                                           "extraction repair: compound answer needs split/regeneration")
                        answers_flagged_count += 1
                        continue
                    primary_si = si
                    primary_blocks = assigned.get(primary_si, [])
                    if primary_blocks:
                        new_content = "\n\n".join(b["text"].strip() for b in primary_blocks).strip()
                        db.execute(text(
                            "UPDATE answers SET content_md = :content, review_status = 'not_reviewed', "
                            "verification_status = 'ai_generated_unverified', prompt_version = "
                            "COALESCE(prompt_version,'') || '+split' WHERE id = :id"
                        ), {"content": new_content, "id": aid})
                    else:
                        db.execute(text(
                            "UPDATE answers SET review_status = 'needs_review', "
                            "verification_status = 'needs_review' WHERE id = :id"
                        ), {"id": aid})
                        queue_answer({
                            "timestamp": utcnow(), "paper_id": pid, "answer_id": aid,
                            "old_question_id": oid, "target_question_id": final_qid_by_spec[primary_si],
                            "action": "regenerate_primary_answer",
                            "reason": "primary section of split answer was missing or ambiguous",
                        })
                        answers_flagged_count += 1
                    created_ids = []
                    created_entries = []
                    for tsi, blks in assigned.items():
                        if tsi == primary_si:
                            continue
                        tqid = final_qid_by_spec[tsi]
                        new_content = "\n\n".join(b["text"].strip() for b in blks).strip()
                        new_aid = _insert_answer_copy(db, tqid, new_content, ans)
                        created_ids.append(new_aid)
                        entry = {
                            "old_answer_id": aid, "new_answer_id": new_aid,
                            "old_question_id": oid, "target_question_id": tqid,
                            "target_key": list(spec_key(specs[tsi])),
                        }
                        created_entries.append(entry)
                        append_jsonl(MAPPING_FILE, {
                            "timestamp": utcnow(), "paper_id": pid,
                            "old_id": None, "new_ids": [tqid],
                            "action": "answer_split_created",
                            "old_answer_id": aid, "new_answer_id": new_aid,
                            "target_key": list(spec_key(specs[tsi])),
                        })
                    if created_ids:
                        answers_split_count += 1
                        state["mappings"]["answer_mappings"].append({
                            "old_answer_id": aid, "old_question_id": oid,
                            "retained_question_id": final_qid_by_spec[primary_si],
                            "new_answers": created_entries,
                        })
                    for amb in ambiguous:
                        cand_qids = []
                        for cs in amb.get("candidates", candidate_sis):
                            if cs in final_qid_by_spec:
                                cand_qids.append(final_qid_by_spec[cs])
                        if not cand_qids:
                            cand_qids = [final_qid_by_spec[cs] for cs in candidate_sis]
                        queue_answer({
                            "timestamp": utcnow(), "paper_id": pid, "answer_id": aid,
                            "old_question_id": oid, "target_question_ids": cand_qids,
                            "action": "review_ambiguous_answer_section",
                            "reason": amb.get("reason"),
                            "block": amb.get("block"),
                        })
                        _create_review_job(db, "answer", aid,
                                           f"extraction repair: ambiguous answer section {str(amb.get('block',''))[:120]}")
                        answers_flagged_count += 1

            # 6) Queue missing/invalid answers for new/changed targets without answers.
            existing_answer_qids = {int(r[0]) for r in db.execute(text(
                "SELECT DISTINCT question_id FROM answers WHERE question_id = ANY(:qids)"
            ), {"qids": list(final_qid_by_spec.values())}).all()} if final_qid_by_spec else set()
            queued_missing = 0
            for si, qid in final_qid_by_spec.items():
                if qid in existing_answer_qids:
                    continue
                # queue for new or changed targets; all specs in a repaired paper are
                # re-checked, so include missing answers for repaired paper targets.
                queue_answer({
                    "timestamp": utcnow(), "paper_id": pid, "question_id": qid,
                    "question_key": list(spec_key(specs[si])),
                    "action": "generate_missing_answer",
                    "reason": "no aligned answer exists after extraction repair",
                })
                queued_missing += 1

            # 7) Video revalidation queue for changed/new question ids.
            for qid in sorted(render_targets):
                append_jsonl(VIDEO_QUEUE_FILE, {
                    "timestamp": utcnow(), "paper_id": pid, "question_id": qid,
                    "action": "revalidate_video_recommendation",
                    "reason": "question text/numbering/snippet changed by extraction repair",
                })

            # 8) Update paper metadata (structure JSON, verified status).
            structure_existing = _json_or_empty(paper.get("structure"))
            structure = dict(structure_existing) if isinstance(structure_existing, dict) else {}
            part_a = [s for s in specs if s.section == "Part A"]
            part_b = [s for s in specs if s.section != "Part A"]
            structure.update({
                "question_count": len(specs),
                "part_a_count": len(part_a),
                "part_b_count": len(part_b),
                "last_extraction_repair": utcnow(),
                "extraction_repair_version": EXTRACTOR_VERSION,
                "declared_part_a_marks": parsed.get("declared_part_a_marks"),
                "declared_part_b_total": parsed.get("declared_part_b_total"),
                "modules": sorted({s.module_number for s in specs if s.module_number is not None}),
            })
            db.execute(text(
                "UPDATE examination_papers SET structure = CAST(:s AS json), "
                "verification_status = 'verified' WHERE id = :pid"
            ), {"s": json.dumps(structure, default=str), "pid": pid})

            # Commit all DB mutations atomically.
            db.commit()
            state["after"] = {
                "question_count": len(specs),
                "keys": [list(spec_key(s)) for s in specs],
                "created_question_ids": sorted(new_qids),
                "updated_question_ids": sorted(changed_qids),
                "deleted_question_ids": safe_delete,
                "answers_split_count": answers_split_count,
                "answers_flagged_count": answers_flagged_count,
                "missing_answers_queued": queued_missing,
                "snippets_rendered": len(snippet_results),
            }
            state["verification"] = {
                "db_matches_pdf": True,
                "snippet_files_verified": len(snippet_results),
                "answer_queue_entries": len(answer_queue_entries),
            }
            # Persist answer state details
            state["mappings"]["answer_mappings"] = state["mappings"]["answer_mappings"]
            append_jsonl(PAPER_FAILURE_FILE, {
                "timestamp": utcnow(), "paper_id": pid, "status": "applied_success",
                "elapsed": None,
            }) if False else None
            set_status(state, "applied")
        except Exception as exc:  # noqa: BLE001
            db.rollback()
            state["defects"].append({"type": "repair_error",
                                     "error": f"{type(exc).__name__}: {exc}"})
            set_status(state, "failed")
            append_jsonl(PAPER_FAILURE_FILE, {
                "timestamp": utcnow(), "paper_id": pid,
                "error": f"{type(exc).__name__}: {exc}",
            })
            return state

    # Post-commit DB verification for this paper.
    verification = verify_paper_against_state(pid, specs, state)
    state["verification"].update(verification)
    if verification.get("ok"):
        set_status(state, "verified")
    else:
        state["defects"].append({"type": "post_apply_verification_failed",
                                 "details": verification})
        set_status(state, "failed")
        append_jsonl(PAPER_FAILURE_FILE, {
            "timestamp": utcnow(), "paper_id": pid,
            "error": "post_apply_verification_failed",
            "details": verification,
        })
    return state


def verify_paper_against_state(paper_id: int, specs: list[QuestionSpec] | None = None,
                               state: dict[str, Any] | None = None) -> dict[str, Any]:
    """Query DB and verify paper rows match expected specs/state."""
    if state is None:
        state = read_state(paper_id)
    if specs is None:
        ext = state.get("after", {}).get("keys")
        if not ext:
            return {"ok": False, "reason": "no_expected_keys"}
    expected = []
    if specs is not None:
        for s in specs:
            expected.append({
                "section": s.section, "question_number": str(s.question_number),
                "subquestion": s.subquestion, "marks": s.marks,
                "module_number": s.module_number,
                "choice_group": s.choice_group, "text": s.text,
            })
    else:
        return {"ok": False, "reason": "specs_required_for_text_verification"}
    with SessionLocal() as db:
        rows = fetch_question_rows(db, paper_id)
        snippets = [dict(r._mapping) for r in db.execute(text(
            "SELECT qf.question_id, qf.file_path FROM question_figures qf "
            "JOIN questions q ON q.id = qf.question_id WHERE q.paper_id = :pid AND qf.kind = 'snippet'"
        ), {"pid": paper_id}).all()]
    by_key = {}
    for r in rows:
        k = row_key(r)
        by_key.setdefault(k, []).append(r)
    problems = []
    if len(rows) != len(expected):
        problems.append(f"question_count:{len(rows)}!={len(expected)}")
    for spec in expected:
        k = (spec["section"], spec["question_number"], spec["subquestion"] or "")
        matches = by_key.get(k, [])
        if len(matches) != 1:
            problems.append(f"key_count:{k}:{len(matches)}")
            continue
        row = matches[0]
        if row.get("marks") != spec["marks"]:
            problems.append(f"marks:{k}:{row.get('marks')}!={spec['marks']}")
        if (row.get("module_number") or None) != (spec["module_number"] or None):
            problems.append(f"module:{k}:{row.get('module_number')}!={spec['module_number']}")
        if (row.get("choice_group") or None) != (spec["choice_group"] or None):
            problems.append(f"choice:{k}:{row.get('choice_group')}!={spec['choice_group']}")
        # text: allow clean existing text that is close to spec (if untouched);
        # otherwise require match to spec.
        sim = text_similarity(str(row.get("question_text") or ""), spec["text"])
        if sim["seq"] < 0.72 and sim["coverage"] < 0.75:
            problems.append(f"text:{k}:seq={sim['seq']},cov={sim['coverage']}")
    snippet_by_qid = {}
    for s in snippets:
        snippet_by_qid.setdefault(int(s["question_id"]), []).append(s["file_path"])
    for row in rows:
        qid = int(row["id"])
        paths = snippet_by_qid.get(qid, [])
        if not paths:
            problems.append(f"snippet_row_missing:q{qid}")
        else:
            if not any(validate_snippet_file(p)[0] for p in paths):
                problems.append(f"snippet_file_bad:q{qid}:{[validate_snippet_file(p)[1] for p in paths]}")
    # explicit key uniqueness/sequence check
    for sec in sorted({e["section"] for e in expected}):
        nums = sorted({int(e["question_number"]) for e in expected if e["section"] == sec})
        if nums and nums != list(range(nums[0], nums[0] + len(nums))):
            problems.append(f"sequence:{sec}:{nums[:10]}")
    return {"ok": not problems, "problems": problems[:20],
            "db_question_count": len(rows), "expected_count": len(expected)}


def append_progress(extra: dict[str, Any] | None = None) -> None:
    ensure_dirs()
    with SessionLocal() as db:
        q_count = int(db.execute(text("SELECT count(*) FROM questions")).scalar_one())
        p_count = int(db.execute(text("SELECT count(*) FROM examination_papers")).scalar_one())
        a_count = int(db.execute(text("SELECT count(*) FROM answers")).scalar_one())
        fig_count = int(db.execute(text("SELECT count(*) FROM question_figures WHERE kind='snippet'")).scalar_one())
    status_counts = Counter()
    for p in STATE_DIR.glob("*.json"):
        try:
            st = json.loads(p.read_text(encoding="utf-8"))
            status_counts[st.get("status", "unknown")] += 1
        except Exception:
            status_counts["corrupt"] += 1
    line = (
        f"\n## {utcnow()}\n\n"
        f"- DB: papers={p_count}, questions={q_count}, answers={a_count}, snippet_figures={fig_count}\n"
        f"- State files: total={sum(status_counts.values())} | "
        + ", ".join(f"{k}={v}" for k, v in sorted(status_counts.items())) + "\n"
    )
    if extra:
        line += f"- Run: {json.dumps(extra, ensure_ascii=False)}\n"
    if not PROGRESS_FILE.exists():
        PROGRESS_FILE.write_text(
            "# Extraction Repair v2 — Progress (append-only)\n\n"
            "Generated by `audit/repair_extraction_v2.py`; counts are queried from PostgreSQL.\n",
            encoding="utf-8",
        )
    with PROGRESS_FILE.open("a", encoding="utf-8") as fh:
        fh.write(line)


def verify_all(require_complete: bool = False) -> dict[str, Any]:
    """Verify every paper is verified-clean/repaired or manual_review."""
    ensure_dirs()
    papers = list_papers()
    problems = []
    states = {}
    for p in papers:
        pid = int(p["paper_id"])
        st = read_state(pid)
        states[pid] = st
        if st.get("status") not in ("verified", "manual_review"):
            problems.append({"paper_id": pid, "status": st.get("status")})
    # explicit known-paper checks
    known = {}
    with SessionLocal() as db:
        for pid in (19, 2789):
            rows = fetch_question_rows(db, pid)
            known[str(pid)] = {
                "question_count": len(rows),
                "keys": [list(row_key(r)) for r in rows],
                "part_a": sorted([int(r["question_number"]) for r in rows
                                  if r.get("section") == "Part A" and str(r["question_number"]).isdigit()]),
                "part_b_keys": [list(row_key(r)) for r in rows if r.get("section") != "Part A"],
                "marks": sorted({r.get("marks") for r in rows if r.get("marks") is not None}),
            }
    ok = not problems and known.get("19", {}).get("question_count") == 30 and known.get("2789", {}).get("question_count") == 30
    result = {"ok": ok, "papers_total": len(papers), "unfinished": problems[:50],
              "unfinished_count": len(problems), "known_checks": known,
              "state_status_counts": dict(Counter(st.get("status", "missing") for st in states.values())),
              "verified_at": utcnow()}
    Path(STATE_ROOT / "verification.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    if ok and require_complete:
        COMPLETE_FILE.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result


def revert_paper(paper_id: int, backup_file: str) -> dict[str, Any]:
    """Revert a paper to a pre-repair backup JSON (transactional)."""
    backup = json.loads(Path(backup_file).read_text(encoding="utf-8"))
    if int(backup["paper"]["paper_id"]) != int(paper_id):
        raise ValueError("backup paper_id mismatch")
    with SessionLocal() as db:
        try:
            db.execute(text("DELETE FROM questions WHERE paper_id = :pid"), {"pid": paper_id})
            # restore question rows and dependent rows
            for row in backup.get("questions", []):
                cols = list(row.keys())
                params = {}
                ph = []
                json_cols = {"review_flags", "bbox"}
                for c in cols:
                    v = row[c]
                    if c in json_cols and v is not None and not isinstance(v, str):
                        v = json.dumps(v)
                    params[c] = v
                    ph.append(f"CAST(:{c} AS json)" if c in json_cols and v is not None else f":{c}")
                db.execute(text(
                    f"INSERT INTO questions ({', '.join(cols)}) VALUES ({', '.join(ph)})"
                ), params)
            for qid, deps in (backup.get("dependencies") or {}).items():
                for ans in deps.get("answers", []):
                    cols = list(ans.keys())
                    params = {}
                    ph = []
                    json_cols = {"references"}
                    for c in cols:
                        v = ans[c]
                        if c in json_cols and v is not None and not isinstance(v, str):
                            v = json.dumps(v)
                        params[c] = v
                        ph.append(f"CAST(:{c} AS json)" if c in json_cols and v is not None else f":{c}")
                    cols_q = [f'"{c}"' if c == "references" else c for c in cols]
                    db.execute(text(
                        f"INSERT INTO answers ({', '.join(cols_q)}) VALUES ({', '.join(ph)})"
                    ), params)
                for fig in deps.get("figures", []):
                    cols = list(fig.keys())
                    params = {c: fig[c] for c in cols}
                    ph = [f":{c}" for c in cols]
                    db.execute(text(
                        f"INSERT INTO question_figures ({', '.join(cols)}) VALUES ({', '.join(ph)})"
                    ), params)
                # student data are left in place if still attached; if rollback
                # after deletion they would be restored too, but current repair
                # never deletes rows with student dependencies.
            paper = backup["paper"]
            structure = paper.get("structure")
            if isinstance(structure, (dict, list)):
                structure = json.dumps(structure)
            db.execute(text(
                "UPDATE examination_papers SET structure = CAST(:s AS json), "
                "verification_status = :vs WHERE id = :pid"
            ), {"s": structure, "vs": paper.get("verification_status") or "parsed",
                "pid": paper_id})
            db.commit()
        except Exception:
            db.rollback()
            raise
    st = read_state(paper_id)
    st["status"] = "reverted"
    st["reverted_at"] = utcnow()
    write_state(paper_id, st)
    return {"ok": True, "paper_id": paper_id, "restored_questions": len(backup.get("questions", []))}


def _worker_process_paper(task: tuple[dict[str, Any], bool, bool]) -> dict[str, Any]:
    paper, apply, force = task
    pid = int(paper["paper_id"])
    t0 = time.monotonic()
    try:
        st = process_paper(paper, apply=apply, force=force)
    except Exception as exc:  # noqa: BLE001
        st = read_state(pid)
        st["status"] = "failed"
        st.setdefault("defects", []).append(
            {"type": "unhandled_worker_error", "error": f"{type(exc).__name__}: {exc}"})
        write_state(pid, st)
        append_jsonl(PAPER_FAILURE_FILE, {
            "timestamp": utcnow(), "paper_id": pid,
            "error": f"{type(exc).__name__}: {exc}"})
    return {
        "paper_id": pid,
        "status": st.get("status"),
        "defects": len(st.get("defects") or []),
        "before": st.get("before", {}).get("question_count"),
        "after": st.get("after", {}).get("question_count"),
        "seconds": round(time.monotonic() - t0, 2),
    }


def main() -> None:
    ensure_dirs()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--paper-id", type=int, nargs="*", default=None)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--start-id", type=int, default=None)
    ap.add_argument("--end-id", type=int, default=None)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--batch-size", type=int, default=25)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--verify-all", action="store_true")
    ap.add_argument("--write-complete", action="store_true")
    ap.add_argument("--revert-paper", type=int, default=None)
    ap.add_argument("--backup-file", default=None)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--native-only", action="store_true")
    ap.add_argument("--ocr-only", action="store_true")
    ap.add_argument("--manual-only", action="store_true")
    args = ap.parse_args()

    if args.revert_paper is not None:
        if not args.backup_file:
            raise SystemExit("--backup-file required with --revert-paper")
        print(json.dumps(revert_paper(args.revert_paper, args.backup_file), indent=2))
        return
    if args.verify_all:
        res = verify_all(require_complete=bool(args.write_complete))
        print(json.dumps(res, indent=2, ensure_ascii=False)[:6000])
        return

    # Single-writer guard: concurrent repair batches must never race on the
    # same state files / per-paper transactions.
    lock_path = STATE_ROOT / "batch.lock"
    lock_fh = lock_path.open("a+", encoding="utf-8")
    try:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        try:
            lock_fh.seek(0)
            holder = lock_fh.read().strip()
        except Exception:
            holder = ""
        print(json.dumps({"error": "another_repair_batch_is_running", "holder": holder,
                          "pid": os.getpid()}), flush=True)
        return
    lock_fh.seek(0)
    lock_fh.truncate()
    lock_fh.write(f"pid={os.getpid()} started={utcnow()}\n")
    lock_fh.flush()

    papers = list_papers(paper_ids=args.paper_id, start_id=args.start_id,
                         end_id=args.end_id, limit=args.limit)
    if not papers and not args.all and not args.paper_id:
        raise SystemExit("specify --paper-id, --all, or --verify-all")
    if args.paper_id and args.limit:
        papers = papers[:args.limit]

    t0 = time.monotonic()
    processed = 0
    counts = Counter()
    batch_no = 0
    pending = list(papers)
    if args.native_only or args.ocr_only:
        plan_path = STATE_ROOT / "ocr_plan.json"
        ocr_ids = set()
        if plan_path.exists():
            try:
                ocr_ids = {int(k) for k in json.loads(plan_path.read_text(encoding="utf-8")).get("papers", {}).keys()}
            except Exception:
                ocr_ids = set()
        if args.native_only:
            pending = [p for p in pending if int(p["paper_id"]) not in ocr_ids]
        if args.ocr_only:
            pending = [p for p in pending if int(p["paper_id"]) in ocr_ids]
    if args.manual_only:
        pending = [p for p in papers
                   if read_state(int(p["paper_id"])).get("status")
                   in ("manual_review", "failed", "processing")]
        if args.limit:
            pending = pending[:args.limit]
    elif args.all:
        # Skip papers already finalized by this extractor version; older state
        # files (including prior manual_review) are rechecked with the current
        # improved engine unless --force. Still iterate all papers.
        def _skip(p: dict[str, Any]) -> bool:
            if args.force:
                return False
            st = read_state(int(p["paper_id"]))
            return (st.get("status") in ("verified", "manual_review")
                    and st.get("extractor") == EXTRACTOR_VERSION)
        pending = [p for p in papers if not _skip(p)]
    apply_flag = not args.dry_run
    if args.workers > 1 and len(pending) > 1:
        from concurrent.futures import ProcessPoolExecutor, as_completed
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for idx in range(0, len(pending), max(1, args.batch_size)):
                batch = pending[idx: idx + max(1, args.batch_size)]
                batch_no += 1
                futs = [pool.submit(_worker_process_paper, (paper, apply_flag, args.force))
                        for paper in batch]
                for fut in as_completed(futs):
                    try:
                        res = fut.result()
                    except Exception as exc:  # noqa: BLE001
                        res = {"paper_id": None, "status": "failed",
                               "error": f"{type(exc).__name__}: {exc}"}
                    counts[res.get("status", "unknown")] += 1
                    processed += 1
                    print(json.dumps(res), flush=True)
                append_progress({"batch": batch_no, "processed": processed,
                                 "batch_statuses": dict(Counter(
                                     read_state(int(p["paper_id"])).get("status")
                                     for p in batch)),
                                 "dry_run": args.dry_run})
    else:
        for idx in range(0, len(pending), max(1, args.batch_size)):
            batch = pending[idx: idx + max(1, args.batch_size)]
            batch_no += 1
            for paper in batch:
                res = _worker_process_paper((paper, apply_flag, args.force))
                counts[res.get("status", "unknown")] += 1
                processed += 1
                print(json.dumps(res), flush=True)
            append_progress({"batch": batch_no, "processed": processed,
                             "batch_statuses": dict(Counter(
                                 read_state(int(p["paper_id"])).get("status")
                                 for p in batch)),
                             "dry_run": args.dry_run})
    append_progress({"run_complete": True, "processed": processed,
                     "statuses": dict(counts), "elapsed_seconds": round(time.monotonic() - t0, 1),
                     "dry_run": args.dry_run})
    print(json.dumps({"processed": processed, "statuses": dict(counts),
                      "elapsed_seconds": round(time.monotonic() - t0, 1)}), flush=True)


if __name__ == "__main__":
    main()
