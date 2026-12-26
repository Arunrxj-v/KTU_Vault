#!/usr/bin/env python3
"""Stages C + D: budget-guarded, resumable audit of answers and video links.

Model: ``opencode-go/hy4-flash`` ONLY (no fallback, no Ollama), through ONE
reusable OpenCode session at a time via ``opencode api`` (rotated every few
batches solely to bound cumulative context-cache replay; never a per-question
session). Production DB is read-only; no fixes are auto-applied.

Budget guard (hard cap): stop ALL AI calls before 25,000,000 cumulative
pilot-style tokens (fresh input + cache_read + cache_write + output + reasoning),
including the 62,063 tokens already spent in the pilot. Usage is measured from
actual assistant message token counters after every call.

Stage C (answers):
  * deterministic Stage A + Stage B already cover structural checks;
  * select one representative per semantic cluster, all deterministic high-risk
    flag groups (OCR artifacts, merged multi-question, incomplete math,
    placeholder/too-short/duplicate answer text, missing/uncertain marks where
    an answer exists, Stage B source-PDF mismatch), then a stratified sample of
    remaining unique answer-content hashes up to the token cap;
  * NEVER blanket-mark a semantic cluster correct: propagate an AI verdict only
    to exact-hash-identical answers with identical marks/context. All others
    stay ``UNVERIFIABLE`` unless individually checked.

Stage D (videos):
  * every one of the 29,071 associations receives an explicit deterministic
    status from ``VIDEO_CACHE.jsonl`` + Stage A pre-screen;
  * only LOW/NONE pre-screen, duplicate video IDs reused across unrelated
    subjects/modules, or high-risk answer associations are sent to AI;
  * each question-video association is judged independently; evidence level is
    ``metadata_only`` unless a transcript was genuinely inspected (never).

Usage::
    .venv/bin/python audit/run_full_audit.py --dry-run
    .venv/bin/python audit/run_full_audit.py --limit-calls 5
    .venv/bin/python audit/run_full_audit.py
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "audit"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from deterministic_checks import load_snapshot, norm_ws  # noqa: E402
from pilot_verify import (  # noqa: E402
    ANSWER_STATUSES,
    MODEL,
    OpenCodeSession,
    VIDEO_STATUSES,
    extract_json_object,
)
from audit_engine import (  # noqa: E402
    AUDIT_DIR,
    append_jsonl,
    atomic_write_json,
    load_jsonl,
    utc_now,
)

CHECKPOINT_PATH = AUDIT_DIR / "CHECKPOINT.json"
INVENTORY_PATH = AUDIT_DIR / "INVENTORY.json"
USAGE_REPORT_PATH = AUDIT_DIR / "USAGE_REPORT.json"
QUESTION_RESULTS_PATH = AUDIT_DIR / "QUESTION_RESULTS.jsonl"
ANSWER_RESULTS_PATH = AUDIT_DIR / "ANSWER_RESULTS.jsonl"
VIDEO_RESULTS_PATH = AUDIT_DIR / "VIDEO_RESULTS.jsonl"
PROPOSED_FIXES_PATH = AUDIT_DIR / "PROPOSED_FIXES.jsonl"
VIDEO_CACHE_PATH = AUDIT_DIR / "VIDEO_CACHE.jsonl"
STATE_PATH = AUDIT_DIR / "FULL_AUDIT_CHECKPOINT.json"
VERDICTS_C_PATH = AUDIT_DIR / "FULL_AUDIT_VERDICTS_C.jsonl"
VERDICTS_D_PATH = AUDIT_DIR / "FULL_AUDIT_VERDICTS_D.jsonl"
ERRORS_PATH = AUDIT_DIR / "FULL_AUDIT_ERRORS.jsonl"

CUMULATIVE_TOKEN_CAP = 25_000_000
BATCH_SIZE = 10
MIN_BATCH_SIZE = 10
MAX_BATCH_SIZE = 20
SESSION_MAX_BATCHES = 4  # bounds cumulative cache_read replay within one session
MAX_RETRIES = 3
REASON_LIMIT = 100
QUESTION_TEXT_LIMIT = 600
ANSWER_TEXT_LIMIT = 900
VIDEO_QUESTION_LIMIT = 400
VIDEO_DESC_LIMIT = 180
ESTIMATED_TOKENS_PER_ITEM = 2_600  # conservative pre-flight estimate (pilot: 2,069)
HIGH_RISK_ANSWER_FLAGS = frozenset(
    {"OCR_ARTIFACT", "MULTI_QUESTION_MERGED", "INCOMPLETE_MATH_EXPRESSION"}
)
ANSWER_TEXT_DEFECT_FLAGS = frozenset(
    {"PLACEHOLDER_ANSWER", "TOO_SHORT_ANSWER", "DUPLICATE_ANSWER_TEXT", "EMPTY_ANSWER"}
)
MARKS_FLAGS = frozenset({"MISSING_MARKS", "UNCERTAIN_MARKS"})
HIGH_RISK_ANSWER_STATUSES = frozenset(
    {"INCORRECT", "INCOMPLETE", "IRRELEVANT", "MARKS_MISMATCH", "NEEDS_HUMAN_REVIEW"}
)
VIDEO_NEGATIVE_STATUSES = frozenset(
    {"IRRELEVANT", "WEAK_MATCH", "UNAVAILABLE", "UNVERIFIABLE", "NEEDS_VIDEO"}
)


def trunc(value: str | None, limit: int) -> str:
    clean = norm_ws(value)
    if len(clean) <= limit:
        return clean
    return clean[:limit].rstrip() + " …[truncated]"


def stable_rank(value: str) -> int:
    return int.from_bytes(hashlib.sha256(value.encode("utf-8")).digest()[:8], "big")


def load_state() -> dict[str, Any]:
    if STATE_PATH.is_file():
        try:
            data = json.loads(STATE_PATH.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except (OSError, json.JSONDecodeError):
            pass
    return {
        "schema_version": "1.0",
        "started_at": utc_now(),
        "updated_at": utc_now(),
        "model": MODEL,
        "cumulative_token_cap": CUMULATIVE_TOKEN_CAP,
        "batch_size": BATCH_SIZE,
        "session_max_batches": SESSION_MAX_BATCHES,
        "used_tokens_this_run": 0,
        "ai_calls": 0,
        "provider_calls": 0,
        "recovered_calls": 0,
        "sessions_created": 0,
        "active_session_id": None,
        "batches_in_active_session": 0,
        "batch_records": [],
        "done_c": [],
        "done_d": [],
        "batch_message_ids": {},
        "batch_stats": [],
        "stopped_reason": None,
        "status": "RUNNING",
    }


def save_state(state: dict[str, Any]) -> None:
    state["updated_at"] = utc_now()
    atomic_write_json(STATE_PATH, state)


def load_video_cache() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in load_jsonl(VIDEO_CACHE_PATH):
        vid = row.get("video_id")
        if isinstance(vid, str) and vid:
            out[vid] = row
    return out


def load_verdicts(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in load_jsonl(path):
        key = row.get("verdict_key")
        if isinstance(key, str):
            out[key] = row
    return out


# --------------------------------------------------------------------- queues
def build_stage_c_queue(
    snap: Any,
    q_results: dict[int, dict],
    a_results: dict[int, dict],
    verdicts_c: dict[str, dict],
) -> tuple[list[dict], dict[str, list[dict]]]:
    """Prioritized representative answers + exact-hash propagation map."""
    by_content: dict[str, list[dict]] = defaultdict(list)
    for row in snap.answers:
        ans_id, qid, content, db_verification, quality, provider, model = row
        if not norm_ws(content):
            continue
        ar = a_results.get(qid, {})
        qr = q_results.get(qid, {})
        context_key = "|".join(
            [
                str(ar.get("content_sha256") or ""),
                str(qr.get("marks") if qr.get("marks") is not None else "none"),
                str(snap.question_code.get(qid) or ""),
                str(snap.qtext_norm_hash.get(qid) or ""),
            ]
        )
        by_content[str(ar.get("dedup_group") or f"single:{ans_id}")].append(
            {
                "id": f"a:{ans_id}",
                "answer_id": ans_id,
                "question_id": qid,
                "answer_text": content or "",
                "marks": qr.get("marks"),
                "subject_code": snap.question_code.get(qid) or "",
                "subject_name": (snap.subjects.get(snap.question_subject.get(qid)) or ("", "", ""))[2],
                "question_text": snap.questions[qid]["question_text"] if qid in snap.questions else "",
                "content_sha256": ar.get("content_sha256"),
                "context_key": context_key,
                "stage_a_flags": set(ar.get("flags") or []),
                "question_flags": set(qr.get("flags") or []),
                "stage_b_flags": set(qr.get("stage_b_flags") or []),
                "pilot_verified": bool(ar.get("pilot_verified")),
            }
        )

    cluster_members: dict[int, list[int]] = defaultdict(list)
    for qid, q in snap.questions.items():
        if q["semantic_cluster_id"] is not None and qid in snap.answers_by_question:
            cluster_members[int(q["semantic_cluster_id"])].append(qid)
    cluster_rep_qids: set[int] = set()
    for cluster_id, (_sid, _label, canonical_qid) in snap.semantic_clusters.items():
        members = cluster_members.get(int(cluster_id), [])
        if canonical_qid and int(canonical_qid) in snap.answers_by_question:
            cluster_rep_qids.add(int(canonical_qid))
        elif members:
            cluster_rep_qids.add(min(members))

    propagation: dict[str, list[dict]] = defaultdict(list)
    reps: list[dict] = []
    for group_key, members in by_content.items():
        for m in members:
            propagation[m["context_key"]].append(m)
        rep = min(members, key=lambda m: m["answer_id"])
        if rep["pilot_verified"]:
            continue
        qid = rep["question_id"]
        q_flags = rep["question_flags"]
        a_flags = rep["stage_a_flags"]
        b_flags = rep["stage_b_flags"]
        hard_risks = (q_flags & HIGH_RISK_ANSWER_FLAGS) | (a_flags & ANSWER_TEXT_DEFECT_FLAGS)
        if "SOURCE_PDF_CONTENT_MISMATCH" in b_flags:
            hard_risks.add("SOURCE_PDF_CONTENT_MISMATCH")
        marks_risks = q_flags & MARKS_FLAGS
        is_cluster_rep = qid in cluster_rep_qids
        if hard_risks or is_cluster_rep:
            tier = 0
            priority = (
                0 if (a_flags & ANSWER_TEXT_DEFECT_FLAGS or "SOURCE_PDF_CONTENT_MISMATCH" in b_flags)
                else 1 if is_cluster_rep
                else 2
            )
            risk_score = len(hard_risks) * 10 + (3 if is_cluster_rep else 0) + len(marks_risks)
        elif marks_risks:
            tier = 1
            priority = 0
            risk_score = len(marks_risks)
        else:
            tier = 2
            priority = 0
            risk_score = 0
        rep = {
            **rep,
            "dedup_group": group_key,
            "group_size": len(members),
            "is_cluster_rep": is_cluster_rep,
            "tier": tier,
            "priority": priority,
            "risk_score": risk_score,
            "verdict_key": f"C:{rep['answer_id']}",
        }
        reps.append(rep)

    # Deterministic ordering: priority tier -> risk score -> stratified hash rank
    reps.sort(
        key=lambda r: (
            r["tier"], r["priority"], -r["risk_score"],
            stable_rank(f"{r['subject_code']}:{r['question_id']}"),
        )
    )
    # Filter already-checked representatives (resume)
    reps = [r for r in reps if r["verdict_key"] not in verdicts_c]
    return reps, dict(propagation)


def build_stage_d_queue(
    snap: Any,
    q_results: dict[int, dict],
    a_results: dict[int, dict],
    v_results: dict[int, dict],
    video_cache: dict[str, dict],
    verdicts_d: dict[str, dict],
) -> list[dict]:
    """Associations eligible for AI: LOW/NONE, cross-subject duplicate ID, high-risk answer."""
    # Duplicate video IDs reused across unrelated subjects or modules.
    vid_contexts: dict[str, set[tuple[str, Any]]] = defaultdict(set)
    for key, entry in snap.qtv.items():
        qid = int(key)
        vid = (entry or {}).get("canonical_video_id")
        if not vid:
            continue
        q = snap.questions.get(qid) or {}
        vid_contexts[vid].add((snap.question_code.get(qid) or "", q.get("module_number")))
    cross_subject_vids = {
        vid for vid, ctx in vid_contexts.items()
        if len({c[0] for c in ctx if c[0]}) > 1 or len(ctx) > 1
    }

    queue: list[dict] = []
    for key in sorted(snap.qtv, key=lambda k: int(k) if str(k).isdigit() else -1):
        qid = int(key)
        vr = v_results.get(qid, {})
        qr = q_results.get(qid, {})
        ar = a_results.get(qid, {})
        if vr.get("pilot_verified"):
            continue
        verdict_key = f"D:{qid}"
        if verdict_key in verdicts_d:
            continue
        vid = vr.get("canonical_video_id")
        prescreen = vr.get("prescreen_relevance") or "NONE"
        cross_subject = bool(vid and vid in cross_subject_vids and vr.get("duplicate_video_id"))
        high_risk_answer = (
            ar.get("status") in HIGH_RISK_ANSWER_STATUSES
            or "SOURCE_PDF_CONTENT_MISMATCH" in (qr.get("stage_b_flags") or [])
        )
        reason_tags = []
        if prescreen in {"LOW", "NONE"}:
            reason_tags.append("LOW_NONE_PRESCREEN")
        if cross_subject:
            reason_tags.append("DUPLICATE_ID_CROSS_CONTEXT")
        if high_risk_answer:
            reason_tags.append("HIGH_RISK_ANSWER")
        if not reason_tags:
            continue
        meta = video_cache.get(vid) if vid else None
        entry = snap.qtv[key] or {}
        q = snap.questions.get(qid) or {}
        subject = snap.subjects.get(snap.question_subject.get(qid)) or ("", "", "")
        priority = 0 if "LOW_NONE_PRESCREEN" in reason_tags else (1 if cross_subject else 2)
        queue.append(
            {
                "question_id": qid,
                "verdict_key": verdict_key,
                "priority": priority,
                "reason_tags": reason_tags,
                "question_text": q.get("question_text") or "",
                "marks": qr.get("marks"),
                "subject_code": snap.question_code.get(qid) or "",
                "subject_name": subject[2],
                "answer_status": ar.get("status") or "UNVERIFIABLE",
                "canonical_video_id": vid,
                "video_title": (meta or {}).get("title") or entry.get("title") or "",
                "video_channel": (meta or {}).get("channel") or entry.get("channel") or "",
                "video_description": (meta or {}).get("description_excerpt") or "",
                "video_duration": (meta or {}).get("duration"),
                "chapters_available": bool((meta or {}).get("chapters_available")),
                "cache_availability": (meta or {}).get("availability") or "not_cached",
                "prescreen_relevance": prescreen,
                "prescreen_matches": vr.get("prescreen_matches"),
                "prescreen_coverage": vr.get("prescreen_coverage"),
            }
        )
    queue.sort(
        key=lambda r: (
            r["priority"],
            stable_rank(f"D:{r['subject_code']}:{r['question_id']}"),
        )
    )
    return queue


# ------------------------------------------------------------------- prompts
def build_prompt(kind: str, batch: list[dict], batch_index: int) -> tuple[str, list[dict]]:
    wire: list[dict] = []
    for rec in batch:
        if kind == "C":
            wire.append(
                {
                    "question_id": rec["question_id"],
                    "subject": f"{rec['subject_code']} - {rec['subject_name']}",
                    "question_text": trunc(rec["question_text"], QUESTION_TEXT_LIMIT),
                    "marks": rec["marks"],
                    "answer_text": trunc(rec["answer_text"], ANSWER_TEXT_LIMIT),
                    "source_pdf": (
                        "mismatch" if "SOURCE_PDF_CONTENT_MISMATCH" in rec["stage_b_flags"]
                        else "question_verified" if "VERIFIED" in " ".join(
                            [rec.get("stage_b_status", "")]
                        ) else "unverified"
                    ),
                }
            )
        else:
            wire.append(
                {
                    "question_id": rec["question_id"],
                    "subject": f"{rec['subject_code']} - {rec['subject_name']}",
                    "question_text": trunc(rec["question_text"], VIDEO_QUESTION_LIMIT),
                    "marks": rec["marks"],
                    "answer_status": rec["answer_status"],
                    "video": {
                        "id": rec["canonical_video_id"],
                        "title": trunc(rec["video_title"], 220),
                        "channel": trunc(rec["video_channel"], 120),
                        "description_excerpt": trunc(rec["video_description"], VIDEO_DESC_LIMIT),
                        "duration_seconds": rec["video_duration"],
                        "chapters_detected": rec["chapters_available"],
                        "availability": rec["cache_availability"],
                    },
                    "prescreen": rec["prescreen_relevance"],
                }
            )
    if kind == "C":
        instruction = (
            "You are auditing KTU Vault question-answer pairs. Judge ONLY from the compact JSON "
            "below; do not call tools and do not claim source-PDF or human verification. "
            f"answer_status MUST be one of: {', '.join(sorted(ANSWER_STATUSES))}. "
            "If source_pdf is 'mismatch' or 'unverified', be conservative and use "
            "UNVERIFIABLE or NEEDS_HUMAN_REVIEW when the text alone cannot settle accuracy. "
            "Return ONLY one compact JSON object (no markdown, no prose):\n"
            '{"results":[{"question_id":<int>,"answer_status":"<STATUS>",'
            '"reason":"<=100 chars, ONLY when answer_status != CORRECT"}]}\n'
            f"One entry per question_id, same order. Batch C{batch_index}.\nITEMS:\n"
        )
    else:
        instruction = (
            "You are independently auditing KTU Vault question-video associations. Judge ONLY "
            "from the compact JSON below; do not call tools. No video was watched and no "
            "transcript was inspected: video relevance is based ONLY on cached metadata, so "
            "video_evidence_level MUST be exactly 'metadata_only'. "
            f"video_status MUST be one of: {', '.join(sorted(VIDEO_STATUSES))}. "
            "Return ONLY one compact JSON object (no markdown, no prose):\n"
            '{"results":[{"question_id":<int>,"video_status":"<STATUS>",'
            '"video_evidence_level":"metadata_only",'
            '"reason":"<=100 chars, ONLY when video_status not in {RELEVANT,EXCELLENT_MATCH}"}]}\n'
            f"One entry per question_id, same order. Batch D{batch_index}.\nITEMS:\n"
        )
    return instruction + json.dumps(wire, ensure_ascii=False, separators=(",", ":")), wire


def parse_reply(text: str, batch: list[dict], kind: str, batch_index: int) -> dict[int, dict]:
    obj = extract_json_object(text)
    results = obj.get("results") if isinstance(obj, dict) else None
    if not isinstance(results, list):
        raise ValueError(f"Batch {kind}{batch_index}: missing results array")
    expected = {r["question_id"] for r in batch}
    parsed: dict[int, dict] = {}
    for item in results:
        if not isinstance(item, dict):
            continue
        try:
            qid = int(item.get("question_id"))
        except (TypeError, ValueError):
            continue
        if qid not in expected:
            continue
        if kind == "C":
            status = str(item.get("answer_status") or "").strip().upper()
            if status not in ANSWER_STATUSES:
                raise ValueError(f"Batch C{batch_index} qid={qid}: invalid answer_status {status!r}")
            reason = norm_ws(str(item.get("reason") or ""))[:REASON_LIMIT] if status != "CORRECT" else ""
            parsed[qid] = {"answer_status": status, "reason": reason}
        else:
            status = str(item.get("video_status") or "").strip().upper()
            if status not in VIDEO_STATUSES:
                raise ValueError(f"Batch D{batch_index} qid={qid}: invalid video_status {status!r}")
            reason = norm_ws(str(item.get("reason") or ""))[:REASON_LIMIT] if status not in {"RELEVANT", "EXCELLENT_MATCH"} else ""
            parsed[qid] = {
                "video_status": status,
                "video_evidence_level": "metadata_only",
                "reason": reason,
            }
    if set(parsed) != expected:
        raise ValueError(f"Batch {kind}{batch_index}: missing verdicts for {sorted(expected - set(parsed))}")
    return parsed


# ------------------------------------------------------------------- session
class FullAuditSession(OpenCodeSession):
    """One reusable OpenCode session at a time, with strict per-prompt reply matching."""

    def create(self, existing_id: str | None = None) -> str:
        import time

        started = time.monotonic()
        body: dict[str, Any] = {
            "title": "KTU Vault Full Audit (C+D)",
            "agent": "build",
            "model": {"providerID": "opencode-go", "id": "hy4-flash"},
            "location": {"directory": str(PROJECT_ROOT)},
        }
        if existing_id:
            existing = self.unwrap(self.api("session.get", params={"sessionID": existing_id}))
            if isinstance(existing, dict) and existing.get("id") == existing_id:
                self.session_id = existing_id
                self.setup_seconds = round(time.monotonic() - started, 3)
                return existing_id
        payload = self.unwrap(self.api("session.create", body))
        if not isinstance(payload, dict) or not payload.get("id"):
            raise RuntimeError(f"Could not create reusable audit session: {payload}")
        self.session_id = str(payload["id"])
        self.setup_seconds = round(time.monotonic() - started, 3)
        return self.session_id

    def known_assistant_ids(self) -> set[str]:
        if not self.session_id:
            return set()
        resp = self.api(
            "session.message.list",
            params={"sessionID": self.session_id, "type": "assistant", "order": "desc", "limit": "30"},
        )
        messages = self.unwrap(resp)
        if isinstance(messages, dict):
            messages = messages.get("messages", [])
        return {str(m.get("id")) for m in (messages or []) if isinstance(m, dict) and m.get("id")}

    def send(self, prompt: str, kind: str, batch: list[dict], batch_index: int,
             prior_known: set[str]) -> tuple[dict[int, dict], dict[str, Any]]:
        if not self.session_id:
            raise RuntimeError("Session not created")
        self.api(
            "session.prompt",
            {"id": f"msg_ktu_full_{kind}_{batch_index}_{int(time.time() * 1000)}",
             "text": prompt, "resume": True},
            {"sessionID": self.session_id},
        )
        self.api("experimental.session.wait", params={"sessionID": self.session_id})
        resp = self.api(
            "session.message.list",
            params={"sessionID": self.session_id, "type": "assistant", "order": "desc", "limit": "10"},
        )
        messages = self.unwrap(resp)
        if isinstance(messages, dict):
            messages = messages.get("messages", [])
        for msg in messages or []:
            mid = str(msg.get("id") or "")
            if mid in prior_known or (msg.get("model") or {}).get("id") != "hy4-flash":
                continue
            parts = msg.get("content") or msg.get("parts") or []
            text = "\n".join(
                p.get("text", "") for p in parts
                if isinstance(p, dict) and p.get("type") == "text" and p.get("text")
            )
            if not text or "results" not in text:
                continue
            try:
                parsed = parse_reply(text, batch, kind, batch_index)
            except Exception:  # noqa: BLE001
                continue
            tokens = msg.get("tokens") or {}
            cache = tokens.get("cache") or {}
            usage = {
                "input": int(tokens.get("input") or 0),
                "output": int(tokens.get("output") or 0),
                "reasoning": int(tokens.get("reasoning") or 0),
                "cache_read": int(cache.get("read") or 0),
                "cache_write": int(cache.get("write") or 0),
            }
            usage["total"] = (
                usage["input"] + usage["cache_read"] + usage["cache_write"]
                + usage["output"] + usage["reasoning"]
            )
            return parsed, {"message_id": mid, "tokens": usage, "recovered": False}
        raise RuntimeError(f"Batch {kind}{batch_index}: no valid new assistant reply in session")

    def recover(self, kind: str, batch: list[dict], batch_index: int,
                message_id: str | None) -> tuple[dict[int, dict], dict[str, Any]] | None:
        if not self.session_id:
            return None
        resp = self.api(
            "session.message.list",
            params={"sessionID": self.session_id, "type": "assistant", "order": "desc", "limit": "30"},
        )
        messages = self.unwrap(resp)
        if isinstance(messages, dict):
            messages = messages.get("messages", [])
        expected = {r["question_id"] for r in batch}
        for msg in messages or []:
            mid = str(msg.get("id") or "")
            if message_id and mid != message_id:
                continue
            parts = msg.get("content") or msg.get("parts") or []
            text = "\n".join(
                p.get("text", "") for p in parts
                if isinstance(p, dict) and p.get("type") == "text" and p.get("text")
            )
            if not text or "results" not in text:
                continue
            try:
                parsed = parse_reply(text, batch, kind, batch_index)
            except Exception:  # noqa: BLE001
                continue
            if set(parsed) != expected:
                continue
            tokens = msg.get("tokens") or {}
            cache = tokens.get("cache") or {}
            usage = {
                "input": int(tokens.get("input") or 0),
                "output": int(tokens.get("output") or 0),
                "reasoning": int(tokens.get("reasoning") or 0),
                "cache_read": int(cache.get("read") or 0),
                "cache_write": int(cache.get("write") or 0),
            }
            usage["total"] = (
                usage["input"] + usage["cache_read"] + usage["cache_write"]
                + usage["output"] + usage["reasoning"]
            )
            return parsed, {"message_id": mid, "tokens": usage, "recovered": True}
        return None


# -------------------------------------------------------- deterministic D pass
def deterministic_video_updates(
    snap: Any, v_results: dict[int, dict], q_results: dict[int, dict],
    video_cache: dict[str, dict],
) -> list[dict]:
    """Explicit deterministic status for EVERY association (0 LLM)."""
    out: list[dict] = []
    for key, entry in snap.qtv.items():
        qid = int(key)
        vr = v_results.get(qid, {})
        if vr.get("pilot_verified") or vr.get("stage_d_ai_verified"):
            continue
        vid = vr.get("canonical_video_id")
        meta = video_cache.get(vid) if vid else None
        prescreen = vr.get("prescreen_relevance") or "NONE"
        flags = list(vr.get("flags") or [])
        update: dict[str, Any] = {
            "id": f"v:{qid}",
            "video_metadata_cached": bool(meta),
            "video_cache_availability": (meta or {}).get("availability"),
            "chapters_available": bool((meta or {}).get("chapters_available")),
            "subtitle_tracks_detected": bool((meta or {}).get("subtitle_tracks_detected")),
            "transcript_inspected": False,
            "youtube_network_called": False,
            "llm_called": False,
            "stage_d_deterministic": True,
            "stage_d_checked_at": utc_now(),
        }
        if meta is None:
            update["status"] = "UNVERIFIABLE"
            update["evidence_level"] = "insufficient_evidence"
            update["stage_d_reason"] = "video_metadata_not_yet_cached"
        elif meta.get("availability") == "unavailable":
            update["status"] = "UNAVAILABLE"
            update["evidence_level"] = "metadata_only"
            update["stage_d_reason"] = "yt_dlp_reports_unavailable"
        elif meta.get("availability") == "error":
            update["status"] = "UNVERIFIABLE"
            update["evidence_level"] = "insufficient_evidence"
            update["stage_d_reason"] = "yt_dlp_metadata_error"
        elif prescreen == "HIGH":
            update["status"] = "RELEVANT"
            update["evidence_level"] = "metadata_only"
            update["stage_d_reason"] = "deterministic_high_lexical_overlap"
        elif prescreen == "MEDIUM":
            update["status"] = "PARTIALLY_RELEVANT"
            update["evidence_level"] = "metadata_only"
            update["stage_d_reason"] = "deterministic_medium_lexical_overlap"
        elif prescreen == "NONE" and "PRESCREEN_ZERO_OVERLAP" in flags:
            update["status"] = "WEAK_MATCH"
            update["evidence_level"] = "metadata_only"
            update["stage_d_reason"] = "deterministic_zero_content_word_overlap"
        else:
            update["status"] = "UNVERIFIABLE"
            update["evidence_level"] = "insufficient_evidence"
            update["stage_d_reason"] = "deterministic_low_overlap_pending_ai_review"
        out.append(update)
    return out


# ------------------------------------------------------------- file rewriting
def update_results_file(path: Path, updates: dict[str, dict]) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    changed = 0
    missing = set(updates)
    for line in lines:
        raw = line.strip()
        if not raw:
            out.append(line)
            continue
        obj = json.loads(raw)
        rid = str(obj.get("id", ""))
        if rid in updates:
            obj.update(updates[rid])
            out.append(json.dumps(obj, ensure_ascii=False, separators=(",", ":")))
            changed += 1
            missing.discard(rid)
        else:
            out.append(line)
    if missing:
        raise RuntimeError(f"{len(missing)} IDs not found in {path.name}")
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text("\n".join(out) + "\n", encoding="utf-8")
    os.replace(tmp, path)
    return {"lines_before": len(lines), "lines_after": len(out), "records_updated": changed}


# ------------------------------------------------------------------ main loop
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Build queues and print plan, 0 AI calls")
    parser.add_argument("--limit-calls", type=int, default=0, help="Stop after N AI calls (smoke test)")
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE)
    parser.add_argument("--finalize-only", action="store_true", help="Merge verdicts + write reports, 0 AI calls")
    args = parser.parse_args(argv)
    batch_size = max(MIN_BATCH_SIZE, min(MAX_BATCH_SIZE, args.batch_size))
    started = time.monotonic()

    pilot_report = json.loads(USAGE_REPORT_PATH.read_text(encoding="utf-8"))
    pilot_block = pilot_report.get("pilot") or pilot_report
    pilot_tokens = int(
        (pilot_block.get("measured_tokens") or pilot_report.get("cumulative") or {}).get("total_tokens")
        or 62_063
    )
    run_cap = CUMULATIVE_TOKEN_CAP - pilot_tokens
    state = load_state()
    state["batch_size"] = batch_size
    state["cumulative_token_cap"] = CUMULATIVE_TOKEN_CAP
    state["pilot_tokens"] = pilot_tokens
    state["run_token_cap"] = run_cap

    snap = load_snapshot()  # SET TRANSACTION READ ONLY
    q_results = {r["question_id"]: r for r in load_jsonl(QUESTION_RESULTS_PATH)}
    a_results = {r["question_id"]: r for r in load_jsonl(ANSWER_RESULTS_PATH)}
    v_results = {r["question_id"]: r for r in load_jsonl(VIDEO_RESULTS_PATH)}
    video_cache = load_video_cache()
    verdicts_c = load_verdicts(VERDICTS_C_PATH)
    verdicts_d = load_verdicts(VERDICTS_D_PATH)
    c_queue, propagation = build_stage_c_queue(snap, q_results, a_results, verdicts_c)
    d_queue = build_stage_d_queue(snap, q_results, a_results, v_results, video_cache, verdicts_d)

    # Phase 1: Stage C priority reps (tier 0 + tier 1 up to 65% of cap), Phase 2:
    # Stage D AI-eligible, Phase 3: Stage C stratified remainder.
    c_priority = [r for r in c_queue if r["tier"] <= 1]
    c_remainder = [r for r in c_queue if r["tier"] == 2]
    print(
        f"[FULL AUDIT] pilot_tokens={pilot_tokens} run_cap={run_cap} "
        f"video_cache={len(video_cache)}/{len(snap.video_id_counts)} | "
        f"C_priority={len(c_priority)} C_remainder={len(c_remainder)} "
        f"D_eligible={len(d_queue)}",
        flush=True,
    )
    if args.dry_run:
        print(json.dumps({
            "dry_run": True, "pilot_tokens": pilot_tokens, "run_cap": run_cap,
            "c_priority": len(c_priority), "c_remainder": len(c_remainder),
            "d_eligible": len(d_queue),
            "c_tier_counts": dict(Counter(r["tier"] for r in c_queue)),
            "d_priority_counts": dict(Counter(r["priority"] for r in d_queue)),
            "estimated_tokens_all_queues": (len(c_queue) + len(d_queue)) * ESTIMATED_TOKENS_PER_ITEM,
        }, indent=2))
        return 0

    if not args.finalize_only:
        session = FullAuditSession()
        used = int(state["used_tokens_this_run"])
        calls = int(state["ai_calls"])
        recent_totals: list[int] = []
        quota_stop = False
        reason = None

        def est_tokens(n: int) -> int:
            per_item = (
                sum(recent_totals[-10:]) / max(1, min(10, len(recent_totals)) * batch_size)
                if recent_totals else ESTIMATED_TOKENS_PER_ITEM
            )
            return int(n * max(1_200, per_item))

        def run_batches(kind: str, items: list[dict], token_budget: int | None = None,
                        soft_budget: bool = False) -> bool:
            nonlocal used, calls, quota_stop, reason
            for idx in range(0, len(items), batch_size):
                if args.limit_calls and calls >= args.limit_calls:
                    reason = "limit_calls_reached"
                    return False
                if quota_stop or used >= run_cap:
                    reason = reason or "token_cap_reached"
                    return False
                batch = items[idx : idx + batch_size]
                if len(batch) < MIN_BATCH_SIZE:
                    return False
                batch_key = f"{kind}:{batch[0]['verdict_key']}:{batch[-1]['verdict_key']}"
                if batch_key in state["batch_message_ids"]:
                    continue
                estimate = est_tokens(len(batch))
                effective_budget = run_cap if token_budget is None else min(run_cap, token_budget)
                if used + estimate > effective_budget:
                    if soft_budget and used + estimate <= run_cap:
                        return False  # phase allocation exhausted; later phases may continue
                    reason = reason or "token_cap_reached"
                    return False
                prompt, _wire = build_prompt(kind, batch, len(state["batch_records"]))
                batch_index = len(state["batch_records"])
                if state["batches_in_active_session"] >= SESSION_MAX_BATCHES or not session.session_id:
                    sid = session.create(state.get("active_session_id")
                                         if state["batches_in_active_session"] < SESSION_MAX_BATCHES
                                         else None)
                    state["active_session_id"] = sid
                    state["batches_in_active_session"] = 0
                    state["sessions_created"] += 1
                prior_known = session.known_assistant_ids()
                recovery = session.recover(kind, batch, batch_index,
                                           state["batch_message_ids"].get(batch_key))
                parsed: dict[int, dict] | None = None
                meta: dict[str, Any] | None = None
                if recovery is not None:
                    parsed, meta = recovery
                    state["recovered_calls"] += 1
                else:
                    last_exc: Exception | None = None
                    for attempt in range(1, MAX_RETRIES + 1):
                        try:
                            parsed, meta = session.send(prompt, kind, batch, batch_index, prior_known)
                            state["provider_calls"] += 1
                            last_exc = None
                            break
                        except Exception as exc:  # noqa: BLE001
                            last_exc = exc
                            limits = session.usage_limits()
                            if (limits.get("go") or {}).get("monthly", {}).get("limited"):
                                quota_stop = True
                                reason = "provider_quota_limited"
                                break
                            time.sleep(1.5 * attempt)
                    if last_exc is not None or meta is None:
                        append_jsonl(ERRORS_PATH, [{
                            "timestamp": utc_now(), "kind": kind, "batch_key": batch_key,
                            "error_type": type(last_exc).__name__ if last_exc else "UnknownError",
                            "error_message": str(last_exc),
                        }])
                        reason = "batch_failed_after_retries"
                        return False
                assert parsed is not None and meta is not None
                t = meta["tokens"]
                used += t["total"]
                calls += 1
                recent_totals.append(t["total"])
                state["batches_in_active_session"] += 1
                state["batch_message_ids"][batch_key] = meta["message_id"]
                now_iso = utc_now()
                verdict_rows = []
                for rec in batch:
                    qid = rec["question_id"]
                    v = parsed[qid]
                    if kind == "C":
                        row = {
                            "verdict_key": rec["verdict_key"],
                            "answer_record_id": rec["id"],
                            "answer_id": rec["answer_id"],
                            "question_id": qid,
                            "context_key": rec["context_key"],
                            "status": v["answer_status"],
                            "reason": v["reason"],
                            "evidence_level": "insufficient_evidence",
                            "checked_at": now_iso,
                            "model": MODEL,
                        }
                        verdicts_c[rec["verdict_key"]] = row
                    else:
                        row = {
                            "verdict_key": rec["verdict_key"],
                            "question_id": qid,
                            "status": v["video_status"],
                            "evidence_level": "metadata_only",
                            "reason": v["reason"],
                            "checked_at": now_iso,
                            "model": MODEL,
                        }
                        verdicts_d[rec["verdict_key"]] = row
                    verdict_rows.append(row)
                append_jsonl(VERDICTS_C_PATH if kind == "C" else VERDICTS_D_PATH, verdict_rows)
                state["batch_records"].append({
                    "batch_index": batch_index,
                    "kind": kind,
                    "batch_key": batch_key,
                    "question_ids": [r["question_id"] for r in batch],
                    "tokens": t,
                    "cumulative_tokens_this_run": used,
                    "message_id": meta["message_id"],
                    "recovered": meta["recovered"],
                    "checked_at": now_iso,
                })
                state["used_tokens_this_run"] = used
                state["ai_calls"] = calls
                save_state(state)
                if calls % 10 == 0:
                    limits = session.usage_limits()
                    monthly = (limits.get("go") or {}).get("monthly") or {}
                    if monthly.get("limited") or float(monthly.get("percent") or 0) >= 95:
                        quota_stop = True
                        reason = "provider_quota_limit_indicator"
                print(
                    f"[FULL AUDIT] call {calls} {kind} | "
                    f"tokens={t['total']} used={used}/{run_cap} "
                    f"(cum={pilot_tokens + used}/{CUMULATIVE_TOKEN_CAP}) | "
                    f"session={state['sessions_created']} "
                    f"C={len(verdicts_c)} D={len(verdicts_d)}",
                    flush=True,
                )
                if quota_stop:
                    return False
            return True

        # Phase 1: Stage C high-risk + cluster + marks-uncertain (45% soft budget)
        run_batches("C", c_priority, token_budget=int(run_cap * 0.45), soft_budget=True)
        # Phase 2: Stage D eligible associations (up to 78% cumulative soft budget)
        if not (reason or quota_stop):
            run_batches("D", d_queue, token_budget=int(run_cap * 0.78), soft_budget=True)
        # Phase 3: remaining Stage C priority + stratified unique answer hashes
        if not (reason or quota_stop):
            run_batches("C", c_priority)
        if not (reason or quota_stop):
            run_batches("C", c_remainder)
        state["stopped_reason"] = reason or ("all_queues_completed" if not quota_stop else "provider_quota_limit_indicator")
        state["status"] = "COMPLETED" if state["stopped_reason"] == "all_queues_completed" else "STOPPED_BY_GUARD"
        save_state(state)

    # ---- merge all verdicts and deterministic results ------------------------
    finalize(state, snap, q_results, a_results, v_results, video_cache,
             verdicts_c, verdicts_d, propagation, pilot_report, started)
    return 0


def finalize(
    state: dict[str, Any], snap: Any, q_results: dict[int, dict],
    a_results: dict[int, dict], v_results: dict[int, dict],
    video_cache: dict[str, dict], verdicts_c: dict[str, dict],
    verdicts_d: dict[str, dict], propagation: dict[str, list[dict]],
    pilot_report: dict[str, Any], started: float,
) -> None:
    pilot_block = pilot_report.get("pilot") or pilot_report
    pilot_tokens = int(
        (pilot_block.get("measured_tokens") or pilot_report.get("cumulative") or {}).get("total_tokens")
        or 62_063
    )
    used = int(state["used_tokens_this_run"])
    # Stage C updates: direct AI checks + exact-hash/same-context propagation only
    c_updates: dict[str, dict] = {}
    propagated = 0
    for v in verdicts_c.values():
        c_updates[f"a:{v['answer_id']}"] = {
            "status": v["status"],
            "evidence_level": "insufficient_evidence",
            "ai_verified": True,
            "ai_model": MODEL,
            "ai_reason": v["reason"],
            "stage_c_checked_at": v["checked_at"],
            "stage_c_direct": True,
        }
        for member in propagation.get(v["context_key"], []):
            rid = member["id"]
            if rid in c_updates or a_results.get(member["question_id"], {}).get("pilot_verified"):
                continue
            c_updates[rid] = {
                "status": v["status"],
                "evidence_level": "insufficient_evidence",
                "ai_verified": False,
                "stage_c_propagated_from": f"a:{v['answer_id']}",
                "stage_c_propagation_basis": "exact_answer_hash_and_same_marks_context",
                "stage_c_checked_at": v["checked_at"],
            }
            propagated += 1

    # Stage D updates: deterministic for every association + AI independent verdicts
    d_updates: dict[str, dict] = {u["id"]: u for u in deterministic_video_updates(
        snap, v_results, q_results, video_cache
    )}
    for v in verdicts_d.values():
        d_updates[f"v:{v['question_id']}"] = {
            "status": v["status"],
            "evidence_level": "metadata_only",
            "stage_d_deterministic": False,
            "stage_d_ai_verified": True,
            "ai_verified": True,
            "ai_model": MODEL,
            "ai_reason": v["reason"],
            "stage_d_checked_at": v["checked_at"],
            "transcript_inspected": False,
            "llm_called": True,
        }

    # Stage C/D back-links on QUESTION_RESULTS.jsonl (never clobber Stage A/B)
    q_updates: dict[str, dict] = {}
    for v in verdicts_c.values():
        q_updates[f"q:{v['question_id']}"] = {"stage_c_answer_status": v["status"]}
    for v in verdicts_d.values():
        key = f"q:{v['question_id']}"
        q_updates.setdefault(key, {})["stage_d_video_status"] = v["status"]

    rewrite = {
        "ANSWER_RESULTS.jsonl": update_results_file(ANSWER_RESULTS_PATH, c_updates),
        "VIDEO_RESULTS.jsonl": update_results_file(VIDEO_RESULTS_PATH, d_updates),
        "QUESTION_RESULTS.jsonl": update_results_file(QUESTION_RESULTS_PATH, q_updates),
    }

    # Proposed fixes (append-only, deduplicated by fix id, auto_applied=false)
    fixes: list[dict] = []
    seen_fix_ids = {
        str(r.get("id")) for r in load_jsonl(PROPOSED_FIXES_PATH)
    }
    now = utc_now()
    for v in verdicts_c.values():
        if v["status"] not in {"INCORRECT", "INCOMPLETE", "IRRELEVANT", "MARKS_MISMATCH", "NEEDS_HUMAN_REVIEW"}:
            continue
        fid = f"stage_c:{v['answer_id']}"
        if fid in seen_fix_ids:
            continue
        seen_fix_ids.add(fid)
        fixes.append({
            "id": fid,
            "entity_type": "answer",
            "entity_id": f"a:{v['answer_id']}",
            "question_id": v["question_id"],
            "flag": f"STAGE_C_{v['status']}",
            "severity": "high" if v["status"] in {"INCORRECT", "IRRELEVANT", "MARKS_MISMATCH"} else "medium",
            "suggested_action": (
                "Review/repair AI-generated answer against the verified source question; "
                "do not auto-apply. " + (v["reason"] or "")
            ).strip(),
            "auto_applied": False,
            "stage": "STAGE_C",
            "model": MODEL,
            "created_at": now,
        })
    for vid, row in d_updates.items():
        if row.get("status") not in VIDEO_NEGATIVE_STATUSES:
            continue
        fid = f"stage_d:{vid}"
        if fid in seen_fix_ids:
            continue
        seen_fix_ids.add(fid)
        fixes.append({
            "id": fid,
            "entity_type": "video",
            "entity_id": vid,
            "question_id": int(vid.split(":")[1]) if vid.startswith("v:") and vid[2:].isdigit() else None,
            "flag": f"STAGE_D_{row['status']}",
            "severity": "high" if row["status"] in {"IRRELEVANT", "UNAVAILABLE"} else "medium",
            "suggested_action": (
                "Review/replace this question-video association; "
                "evidence is metadata_only (no transcript watched)."
            ),
            "auto_applied": False,
            "stage": "STAGE_D",
            "created_at": now,
        })
    append_jsonl(PROPOSED_FIXES_PATH, fixes)

    final_a = [json.loads(l) for l in ANSWER_RESULTS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    final_v = [json.loads(l) for l in VIDEO_RESULTS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    final_q = [json.loads(l) for l in QUESTION_RESULTS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    inv_counts = inventory.get("totals") or inventory.get("counts") or {}

    reconciliation = {
        "questions": {"inventory": inv_counts.get("questions"), "observed": len(final_q),
                      "exact": len(final_q) == inv_counts.get("questions")},
        "answers_and_missing": {"inventory": inv_counts.get("answers_and_missing") or inv_counts.get("questions"),
                                "observed": len(final_a), "exact": len(final_a) == inv_counts.get("questions")},
        "video_associations": {"inventory": inv_counts.get("question_video_associations"),
                               "observed": len(final_v),
                               "exact": len(final_v) == inv_counts.get("question_video_associations")},
        "all_statuses_explicit": {
            "answers": all(bool(r.get("status")) for r in final_a),
            "videos": all(bool(r.get("status")) for r in final_v),
            "questions": all(bool(r.get("stage_b_status")) for r in final_q),
        },
        "no_human_verified_labels": all(
            r.get("evidence_level") != "human_verified" for r in final_a + final_v + final_q
        ),
    }
    reconciliation["all_passed"] = all(
        v["exact"] if isinstance(v, dict) and "exact" in v else bool(v)
        for v in reconciliation.values()
    )

    batch_stats = state["batch_records"]
    fresh = sum(b["tokens"]["input"] for b in batch_stats)
    cache_read = sum(b["tokens"]["cache_read"] for b in batch_stats)
    cache_write = sum(b["tokens"]["cache_write"] for b in batch_stats)
    output = sum(b["tokens"]["output"] for b in batch_stats)
    reasoning = sum(b["tokens"]["reasoning"] for b in batch_stats)
    cumulative_total = pilot_tokens + used
    report = {
        "schema_version": "2.0",
        "generated_at": utc_now(),
        "stage": "FULL_AUDIT",
        "model": MODEL,
        "no_fallback_models": True,
        "hard_cap_tokens": CUMULATIVE_TOKEN_CAP,
        "stopped_reason": state.get("stopped_reason"),
        "final_run": {
            "ai_calls": len(batch_stats),
            "provider_calls": state.get("provider_calls", 0),
            "recovered_calls": state.get("recovered_calls", 0),
            "sessions_created": state.get("sessions_created", 0),
            "session_max_batches": SESSION_MAX_BATCHES,
            "batch_size": state.get("batch_size", BATCH_SIZE),
            "elapsed_seconds": round(time.monotonic() - started, 3),
            "fresh_input_tokens": fresh,
            "cache_read_tokens": cache_read,
            "cache_write_tokens": cache_write,
            "output_tokens": output,
            "reasoning_tokens": reasoning,
            "total_tokens": used,
            "estimated_cost_usd": 0.0,
            "reliable_dollar_cost_exposed": False,
        },
        "cumulative": {
            "pilot_total_tokens": pilot_tokens,
            "final_run_total_tokens": used,
            "total_tokens": cumulative_total,
            "remaining_below_cap": CUMULATIVE_TOKEN_CAP - cumulative_total,
            "cap_respected": cumulative_total < CUMULATIVE_TOKEN_CAP,
            "ai_calls_total": int(pilot_block.get("ai_calls") or 0) + len(batch_stats),
        },
        "pilot": {
            "ai_calls": pilot_block.get("ai_calls"),
            "total_tokens": pilot_tokens,
            "measured_tokens": pilot_block.get("measured_tokens"),
            "quota": pilot_block.get("quota") or pilot_report.get("quota"),
        },
        "queues": {
            "stage_c_direct_ai_checked": len(verdicts_c),
            "stage_c_propagated_exact_hash_same_context": propagated,
            "stage_d_ai_checked": len(verdicts_d),
            "video_metadata_cache_entries": len(video_cache),
            "video_metadata_available": sum(1 for r in video_cache.values() if r.get("availability") == "available"),
        },
        "status_counts": {
            "answers": dict(sorted(Counter(r["status"] for r in final_a).items())),
            "videos": dict(sorted(Counter(r["status"] for r in final_v).items())),
            "video_evidence_levels": dict(sorted(Counter(r["evidence_level"] for r in final_v).items())),
            "stage_b_questions": dict(sorted(Counter(r["stage_b_status"] for r in final_q).items())),
            "stage_a_questions": dict(sorted(Counter(r["status"] for r in final_q).items())),
        },
        "results_files_updated": rewrite,
        "proposed_fixes_appended": len(fixes),
        "reconciliation": reconciliation,
        "per_batch": batch_stats,
    }
    atomic_write_json(USAGE_REPORT_PATH, report)

    cp = json.loads(CHECKPOINT_PATH.read_text(encoding="utf-8"))
    cp["stage"] = "COMPLETED" if state.get("stopped_reason") == "all_queues_completed" else "STOPPED_BY_GUARD"
    cp["status"] = cp["stage"]
    cp["stage_cd"] = {
        "stopped_reason": state.get("stopped_reason"),
        "ai_calls": len(batch_stats),
        "cumulative_tokens": cumulative_total,
        "cap_respected": cumulative_total < CUMULATIVE_TOKEN_CAP,
        "stage_c_direct": len(verdicts_c),
        "stage_c_propagated": propagated,
        "stage_d_ai": len(verdicts_d),
        "video_cache_entries": len(video_cache),
    }
    cp["reconciliation"]["final_all_passed"] = reconciliation["all_passed"]
    atomic_write_json(CHECKPOINT_PATH, cp)
    state["finalized_at"] = utc_now()
    state["reconciliation"] = reconciliation
    save_state(state)
    print(json.dumps({
        "stopped_reason": state["stopped_reason"],
        "cumulative_tokens": cumulative_total,
        "cap_respected": cumulative_total < CUMULATIVE_TOKEN_CAP,
        "stage_c_direct": len(verdicts_c),
        "stage_c_propagated": propagated,
        "stage_d_ai": len(verdicts_d),
        "reconciliation_all_passed": reconciliation["all_passed"],
        "status_counts": report["status_counts"],
    }, indent=2), flush=True)


if __name__ == "__main__":
    raise SystemExit(main())
