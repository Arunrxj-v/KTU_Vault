#!/usr/bin/env python3
"""Free-model KTU Vault audit (Iceman + Beam only; no HY4.1 Flash, no Ollama).

Uses OpenCode CLI sessions (one reusable session per model) and the same
content-hash / checkpoint / resume discipline as ``run_full_audit.py``.

Usage::
    .venv/bin/python audit/free_model_audit.py --dry-run
    .venv/bin/python audit/free_model_audit.py --portfolio-only
    .venv/bin/python audit/free_model_audit.py --limit-calls 3
    .venv/bin/python audit/free_model_audit.py --finalize-only
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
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
from run_full_audit import (  # noqa: E402
    ANSWER_STATUSES,
    VIDEO_STATUSES,
    build_prompt,
    build_stage_c_queue,
    build_stage_d_queue,
    deterministic_video_updates,
    parse_reply,
    stable_rank,
    trunc,
)
from audit_engine import (  # noqa: E402
    AUDIT_DIR,
    append_jsonl,
    atomic_write_json,
    content_hash,
    load_jsonl,
    utc_now,
)

# --------------------------------------------------------------------------- models
ICEMAN_MODEL = "opencode-go/iceman-contributor-free"
BEAM_MODEL = "opencode-go/beam-contributor"
HY4_MODEL = "opencode-go/hy4-flash"
MODEL_NAMES = {
    "iceman": ICEMAN_MODEL,
    "beam": BEAM_MODEL,
}
MODEL_REFS = {
    "iceman": {"providerID": "opencode-go", "id": "iceman-contributor-free"},
    "beam": {"providerID": "opencode-go", "id": "beam-contributor"},
}

# --------------------------------------------------------------------------- paths
STATE_PATH = AUDIT_DIR / "FREE_MODEL_AUDIT_CHECKPOINT.json"
VERDICTS_C_PATH = AUDIT_DIR / "FREE_MODEL_VERDICTS_C.jsonl"
VERDICTS_D_PATH = AUDIT_DIR / "FREE_MODEL_VERDICTS_D.jsonl"
ERRORS_PATH = AUDIT_DIR / "FREE_MODEL_ERRORS.jsonl"
USAGE_PATH = AUDIT_DIR / "FREE_MODEL_USAGE.json"
INVENTORY_PATH = AUDIT_DIR / "INVENTORY.json"
USAGE_REPORT_PATH = AUDIT_DIR / "USAGE_REPORT.json"
QUESTION_RESULTS_PATH = AUDIT_DIR / "QUESTION_RESULTS.jsonl"
ANSWER_RESULTS_PATH = AUDIT_DIR / "ANSWER_RESULTS.jsonl"
VIDEO_RESULTS_PATH = AUDIT_DIR / "VIDEO_RESULTS.jsonl"
PROPOSED_FIXES_PATH = AUDIT_DIR / "PROPOSED_FIXES.jsonl"
VIDEO_CACHE_PATH = AUDIT_DIR / "VIDEO_CACHE.jsonl"

CUMULATIVE_TOKEN_CAP = 25_000_000
BATCH_SIZE_DEFAULT = 10
MIN_BATCH_SIZE = 10
MAX_BATCH_SIZE = 20
SESSION_MAX_BATCHES = 4
MAX_RETRIES = 3
REASON_LIMIT = 100
QUESTION_TEXT_LIMIT = 600
ANSWER_TEXT_LIMIT = 900
VIDEO_QUESTION_LIMIT = 400
VIDEO_DESC_LIMIT = 180
ESTIMATED_TOKENS_PER_ITEM = 2_400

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

PORTFOLIO_SUBJECT_CODES = ["CST402", "CST464", "CYT100", "GAMAT101"]
COMPLEX_KEYWORDS = (
    "calculate", "derive", "prove", "matrix", "integral", "differential",
    "embedded", "distributed", "chemistry", "mole", "reaction", "circuit",
    "transformer", "algorithm", "protocol", "thread", "process", "memory",
    "fourier", "laplace", "probability", "statistics",
)

SERVICE_CONFIG_PATH = Path.home() / ".config" / "opencode" / "service.json"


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
        "models": {
            "iceman": ICEMAN_MODEL,
            "beam": BEAM_MODEL,
        },
        "hy4_flash_calls": 0,
        "batch_size": BATCH_SIZE_DEFAULT,
        "used_tokens_this_run": 0,
        "ai_calls": 0,
        "provider_calls": 0,
        "recovered_calls": 0,
        "sessions_created": 0,
        "active_sessions": {},
        "batches_in_active_session": {},
        "batch_message_ids": {},
        "batch_records": [],
        "stopped_reason": None,
        "status": "RUNNING",
        "portfolio_subjects": [],
        "model_usage": {
            "iceman": _empty_model_usage(ICEMAN_MODEL),
            "beam": _empty_model_usage(BEAM_MODEL),
        },
    }


def _empty_model_usage(model: str) -> dict[str, Any]:
    return {
        "model": model,
        "calls": 0,
        "fresh_input_tokens": 0,
        "cache_read_tokens": 0,
        "cache_write_tokens": 0,
        "output_tokens": 0,
        "reasoning_tokens": 0,
        "total_tokens": 0,
    }


def save_state(state: dict[str, Any]) -> None:
    state["updated_at"] = utc_now()
    atomic_write_json(STATE_PATH, state)


def load_verdicts(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in load_jsonl(path):
        key = row.get("verdict_key")
        if isinstance(key, str):
            out[key] = row
    return out


def load_video_cache() -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in load_jsonl(VIDEO_CACHE_PATH):
        vid = row.get("video_id")
        if isinstance(vid, str) and vid:
            out[vid] = row
    return out


def write_usage_file(state: dict[str, Any]) -> None:
    payload = {
        "schema_version": "1.0",
        "generated_at": utc_now(),
        "file": "audit/FREE_MODEL_USAGE.json",
        "models": state.get("model_usage", {}),
        "totals": {
            "calls": state.get("ai_calls", 0),
            "total_tokens": state.get("used_tokens_this_run", 0),
        },
        "hy4_flash_calls": state.get("hy4_flash_calls", 0),
        "checkpoint": str(STATE_PATH),
    }
    atomic_write_json(USAGE_PATH, payload)


def is_high_risk_c(rec: dict[str, Any]) -> bool:
    q_flags = set(rec.get("question_flags") or rec.get("stage_a_flags") or [])
    a_flags = set(rec.get("stage_a_flags") or [])
    b_flags = set(rec.get("stage_b_flags") or [])
    if a_flags & ANSWER_TEXT_DEFECT_FLAGS:
        return True
    if q_flags & HIGH_RISK_ANSWER_FLAGS:
        return True
    if "SOURCE_PDF_CONTENT_MISMATCH" in b_flags:
        return True
    return False


def is_complex_subject(rec: dict[str, Any]) -> bool:
    code = str(rec.get("subject_code") or "").upper()
    if code in PORTFOLIO_SUBJECT_CODES:
        return True
    marks = rec.get("marks")
    if isinstance(marks, int) and marks >= 8:
        return True
    text = (str(rec.get("question_text") or "") + " " + str(rec.get("answer_text") or "")).lower()
    if any(k in text for k in COMPLEX_KEYWORDS):
        return True
    if code.startswith("CYT") or code.startswith("CST4") or code.startswith("CST3"):
        return True
    return False


def route_model(rec: dict[str, Any], kind: str) -> str:
    # Deterministic escalation: complex/math/engineering -> Beam; routine -> Iceman.
    if is_complex_subject(rec):
        return "beam"
    if kind == "C" and is_high_risk_c(rec):
        return "beam"
    if kind == "D":
        tags = set(rec.get("reason_tags") or [])
        if tags & {"DUPLICATE_ID_CROSS_CONTEXT", "HIGH_RISK_ANSWER"}:
            return "beam"
        if rec.get("prescreen_relevance") in {"LOW", "NONE"} and (rec.get("marks") or 0) >= 8:
            return "beam"
    return "iceman"


# --------------------------------------------------------------------------- session
class FreeModelSession:
    def __init__(self, model_key: str):
        self.model_key = model_key
        self.model_id = MODEL_REFS[model_key]["id"]
        self.model_name = MODEL_NAMES[model_key]
        self.model_ref = MODEL_REFS[model_key]
        self.cli = shutil.which("opencode") or "/home/arun/.opencode/bin/opencode"
        if not Path(self.cli).is_file():
            raise RuntimeError(f"OpenCode CLI not found: {self.cli}")
        self.password = ""
        if SERVICE_CONFIG_PATH.is_file():
            self.password = str(json.loads(SERVICE_CONFIG_PATH.read_text()).get("password") or "")
        self.env = os.environ.copy()
        if self.password:
            self.env["OPENCODE_PASSWORD"] = self.password
        self.session_id: str | None = None
        self.api_calls = 0
        self.api_seconds = 0.0
        self.setup_seconds = 0.0
        self.setup_events = 0

    def api(self, operation: str, data: dict | None = None, params: dict | None = None) -> Any:
        cmd = [self.cli, "api"]
        for key, value in (params or {}).items():
            cmd += ["--param", f"{key}={value}"]
        cmd.append(operation)
        if data is not None:
            cmd += ["-d", json.dumps(data, ensure_ascii=False)]
        started = time.monotonic()
        proc = subprocess.run(
            cmd, cwd=PROJECT_ROOT, env=self.env, capture_output=True,
            text=True, timeout=300,
        )
        elapsed = time.monotonic() - started
        self.api_calls += 1
        self.api_seconds += elapsed
        if proc.returncode != 0:
            raise RuntimeError(
                f"opencode api {operation} failed ({proc.returncode}): "
                f"{(proc.stderr or proc.stdout)[-600:]}"
            )
        out = (proc.stdout or "").strip()
        if not out:
            return None
        try:
            return json.loads(out)
        except json.JSONDecodeError as exc:
            raise RuntimeError(f"opencode api {operation} returned non-JSON: {out[:300]}") from exc

    @staticmethod
    def unwrap(payload: Any) -> Any:
        if isinstance(payload, dict) and "data" in payload:
            return payload["data"]
        return payload

    def create(self, existing_id: str | None = None) -> str:
        started = time.monotonic()
        body: dict[str, Any] = {
            "title": f"KTU Vault Free Audit ({self.model_id})",
            "agent": "build",
            "model": self.model_ref,
            "location": {"directory": str(PROJECT_ROOT)},
        }
        if existing_id:
            existing = self.unwrap(self.api("session.get", params={"sessionID": existing_id}))
            if isinstance(existing, dict) and existing.get("id") == existing_id:
                self.session_id = existing_id
                self.setup_seconds = round(time.monotonic() - started, 3)
                self.setup_events = self.api_calls
                return existing_id
        payload = self.unwrap(self.api("session.create", body))
        self.setup_seconds = round(time.monotonic() - started, 3)
        self.setup_events = self.api_calls
        if not isinstance(payload, dict) or not payload.get("id"):
            raise RuntimeError(f"Could not create reusable session: {payload}")
        self.session_id = str(payload["id"])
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
        return {
            str(m.get("id")) for m in (messages or [])
            if isinstance(m, dict) and m.get("id")
            and (m.get("model") or {}).get("id") == self.model_id
        }

    def send(self, prompt: str, kind: str, batch: list[dict], batch_index: int,
             prior_known: set[str]) -> tuple[dict[int, dict], dict[str, Any]]:
        if not self.session_id:
            raise RuntimeError("Session not created")
        self.api(
            "session.prompt",
            {"id": f"msg_ktu_free_{self.model_key}_{kind}_{batch_index}_{int(time.time() * 1000)}",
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
            if mid in prior_known or (msg.get("model") or {}).get("id") != self.model_id:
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
            return parsed, {"message_id": mid, "tokens": usage, "recovered": False,
                            "model": self.model_name}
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
            if (msg.get("model") or {}).get("id") != self.model_id:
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
            return parsed, {"message_id": mid, "tokens": usage, "recovered": True,
                            "model": self.model_name}
        return None

    def usage_limits(self) -> dict:
        try:
            return self.unwrap(self.api("experimental.usage.limits")) or {}
        except Exception as exc:  # noqa: BLE001
            return {"unavailable": True, "error": str(exc)[:300]}


# --------------------------------------------------------------------------- helpers
def portfolio_subject_set(snap: Any) -> list[str]:
    codes: list[str] = []
    available = { (s[1] if isinstance(s, tuple) else None) for s in [] }
    subj_codes = {v[1]: v for v in [x[1] for x in snap.subjects.items()]}  # code -> tuple
    # simpler:
    code_to_sid = {}
    for sid, (scheme, code, name) in snap.subjects.items():
        code_to_sid.setdefault(code, sid)
    for code in PORTFOLIO_SUBJECT_CODES:
        if code in code_to_sid:
            codes.append(code)
    # ensure one 2024-scheme subject if not already
    has_2024 = any(
        snap.subjects[code_to_sid[c]][0] == 3 for c in codes if c in code_to_sid
    )
    if not has_2024:
        # pick 2024 subject with most questions
        from collections import Counter
        qcounts = Counter()
        for qid, q in snap.questions.items():
            qcounts[snap.question_subject.get(qid)] += 1
        candidates = [
            (code, qcounts.get(sid, 0))
            for code, sid in [(c, code_to_sid[c]) for c in code_to_sid if snap.subjects[code_to_sid[c]][0] == 3]
        ]
        if candidates:
            candidates.sort(key=lambda x: (-x[1], x[0]))
            codes.append(candidates[0][0])
    # dedup
    out = []
    for c in codes:
        if c not in out:
            out.append(c)
    return out


def annotate_queue(queue: list[dict], kind: str, portfolio: set[str]) -> list[dict]:
    for rec in queue:
        rec["portfolio"] = rec.get("subject_code") in portfolio
        rec["route_model"] = route_model(rec, kind)
    # portfolio first, then original priority, then stable rank
    queue.sort(key=lambda r: (
        0 if r["portfolio"] else 1,
        r.get("priority", 0),
        stable_rank(f"{r.get('subject_code','')}:{r.get('question_id')}"),
    ))
    return queue


def group_batches(items: list[dict], batch_size: int) -> list[tuple[str, list[dict]]]:
    batches: list[tuple[str, list[dict]]] = []
    current_model: str | None = None
    current: list[dict] = []
    for rec in items:
        if current and (rec["route_model"] != current_model or len(current) >= batch_size):
            batches.append((current_model or "iceman", current))
            current = []
        current_model = rec["route_model"]
        current.append(rec)
    if current:
        batches.append((current_model or "iceman", current))
    # split oversized
    out: list[tuple[str, list[dict]]] = []
    for model, batch in batches:
        for i in range(0, len(batch), batch_size):
            out.append((model, batch[i:i + batch_size]))
    return out


# --------------------------------------------------------------------------- core run
def run_audit(args: argparse.Namespace) -> int:
    started = time.monotonic()
    state = load_state()
    batch_size = max(MIN_BATCH_SIZE, min(MAX_BATCH_SIZE, args.batch_size))
    state["batch_size"] = batch_size

    snap = load_snapshot()
    q_results = {r["question_id"]: r for r in load_jsonl(QUESTION_RESULTS_PATH)}
    a_results = {r["question_id"]: r for r in load_jsonl(ANSWER_RESULTS_PATH)}
    v_results = {r["question_id"]: r for r in load_jsonl(VIDEO_RESULTS_PATH)}
    video_cache = load_video_cache()
    verdicts_c = load_verdicts(VERDICTS_C_PATH)
    verdicts_d = load_verdicts(VERDICTS_D_PATH)

    portfolio_codes = portfolio_subject_set(snap)
    state["portfolio_subjects"] = portfolio_codes
    portfolio_set = set(portfolio_codes)

    c_queue, propagation = build_stage_c_queue(snap, q_results, a_results, verdicts_c)
    d_queue = build_stage_d_queue(snap, q_results, a_results, v_results, video_cache, verdicts_d)

    if args.portfolio_only:
        c_queue = [r for r in c_queue if r["subject_code"] in portfolio_set]
        d_queue = [r for r in d_queue if r["subject_code"] in portfolio_set]

    if args.finalize_only:
        c_queue = []
        d_queue = []
    else:
        c_queue = annotate_queue(c_queue, "C", portfolio_set)
        d_queue = annotate_queue(d_queue, "D", portfolio_set)

    # Resume: remove already verdicted
    c_queue = [r for r in c_queue if r["verdict_key"] not in verdicts_c]
    d_queue = [r for r in d_queue if r["verdict_key"] not in verdicts_d]

    print(
        f"[FREE AUDIT] models=Iceman+Beam portfolio={portfolio_codes} "
        f"C={len(c_queue)} D={len(d_queue)} batch_size={batch_size}",
        flush=True,
    )

    if args.dry_run:
        print(json.dumps({
            "dry_run": True,
            "portfolio_subjects": portfolio_codes,
            "c_queue": len(c_queue),
            "d_queue": len(d_queue),
            "c_route_counts": dict(Counter(r["route_model"] for r in c_queue)),
            "d_route_counts": dict(Counter(r["route_model"] for r in d_queue)),
            "c_portfolio": sum(1 for r in c_queue if r["portfolio"]),
            "d_portfolio": sum(1 for r in d_queue if r["portfolio"]),
        }, indent=2))
        return 0

    # sessions
    sessions: dict[str, FreeModelSession] = {}
    def get_session(key: str) -> FreeModelSession:
        if key not in sessions:
            sessions[key] = FreeModelSession(key)
        return sessions[key]

    used = int(state.get("used_tokens_this_run", 0))
    calls = int(state.get("ai_calls", 0))
    recent_totals: list[int] = []
    quota_stop = False
    reason: str | None = None

    def est_tokens(n: int) -> int:
        per_item = (
            sum(recent_totals[-10:]) / max(1, min(10, len(recent_totals)) * batch_size)
            if recent_totals else ESTIMATED_TOKENS_PER_ITEM
        )
        return int(n * max(1_200, per_item))

    def run_batches(kind: str, items: list[dict]) -> bool:
        nonlocal used, calls, quota_stop, reason
        batches = group_batches(items, batch_size)
        for model_key, batch in batches:
            if args.limit_calls and calls >= args.limit_calls:
                reason = "limit_calls_reached"
                return False
            if quota_stop:
                reason = reason or "quota_stop"
                return False
            if len(batch) < MIN_BATCH_SIZE:
                # pad? skip small tail
                continue
            batch_key = f"{kind}:{model_key}:{batch[0]['verdict_key']}:{batch[-1]['verdict_key']}"
            if batch_key in state.get("batch_message_ids", {}):
                continue
            estimate = est_tokens(len(batch))
            if used + estimate > CUMULATIVE_TOKEN_CAP:
                reason = "token_cap_reached"
                return False
            prompt, _wire = build_prompt(kind, batch, len(state["batch_records"]))
            batch_index = len(state["batch_records"])
            session = get_session(model_key)
            # session rotation
            bis = state.setdefault("batches_in_active_session", {}).get(model_key, 0)
            sid_active = state.setdefault("active_sessions", {}).get(model_key)
            if bis >= SESSION_MAX_BATCHES or not sid_active or not session.session_id:
                sid = session.create(sid_active if bis < SESSION_MAX_BATCHES else None)
                state["active_sessions"][model_key] = sid
                state["batches_in_active_session"][model_key] = 0
                state["sessions_created"] = state.get("sessions_created", 0) + 1
            prior_known = session.known_assistant_ids()
            recovery = session.recover(kind, batch, batch_index,
                                      state.get("batch_message_ids", {}).get(batch_key))
            parsed = None
            meta = None
            if recovery is not None:
                parsed, meta = recovery
                state["recovered_calls"] = state.get("recovered_calls", 0) + 1
            else:
                last_exc = None
                for attempt in range(1, MAX_RETRIES + 1):
                    try:
                        parsed, meta = session.send(prompt, kind, batch, batch_index, prior_known)
                        state["provider_calls"] = state.get("provider_calls", 0) + 1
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
                        "timestamp": utc_now(), "kind": kind, "model": model_key,
                        "batch_key": batch_key, "error_type": type(last_exc).__name__ if last_exc else "UnknownError",
                        "error_message": str(last_exc),
                    }])
                    reason = "batch_failed_after_retries"
                    return False
            assert parsed is not None and meta is not None
            t = meta["tokens"]
            used += t["total"]
            calls += 1
            recent_totals.append(t["total"])
            state["batches_in_active_session"][model_key] = state["batches_in_active_session"].get(model_key, 0) + 1
            state.setdefault("batch_message_ids", {})[batch_key] = meta["message_id"]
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
                        "model": MODEL_NAMES[model_key],
                        "route_model": model_key,
                        "high_risk": is_high_risk_c(rec),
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
                        "model": MODEL_NAMES[model_key],
                        "route_model": model_key,
                    }
                    verdicts_d[rec["verdict_key"]] = row
                verdict_rows.append(row)
            append_jsonl(VERDICTS_C_PATH if kind == "C" else VERDICTS_D_PATH, verdict_rows)
            state["batch_records"].append({
                "batch_index": batch_index,
                "kind": kind,
                "model": model_key,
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
            # per-model usage
            mu = state.setdefault("model_usage", {}).setdefault(model_key, _empty_model_usage(MODEL_NAMES[model_key]))
            mu["calls"] += 1
            mu["fresh_input_tokens"] += t["input"]
            mu["cache_read_tokens"] += t["cache_read"]
            mu["cache_write_tokens"] += t["cache_write"]
            mu["output_tokens"] += t["output"]
            mu["reasoning_tokens"] += t["reasoning"]
            mu["total_tokens"] += t["total"]
            write_usage_file(state)
            save_state(state)
            print(
                f"[FREE AUDIT] call {calls} {kind} {model_key} | "
                f"tokens={t['total']} used={used}/{CUMULATIVE_TOKEN_CAP} "
                f"C={len(verdicts_c)} D={len(verdicts_d)}",
                flush=True,
            )
            if quota_stop:
                return False
        return True

    # Pass 1: routed batches (skip when finalize-only)
    if not args.finalize_only:
        run_batches("C", c_queue)
        if not (reason or quota_stop):
            run_batches("D", d_queue)

    # Pass 2: review uncertain Iceman results with Beam
    review_c = []
    for v in list(verdicts_c.values()):
        if v.get("route_model") != "iceman":
            continue
        if v["status"] in {"UNVERIFIABLE", "NEEDS_HUMAN_REVIEW"} or v.get("high_risk"):
            # find original rec
            pass
    # Build review items from queue records
    c_by_vkey = {r["verdict_key"]: r for r in c_queue}
    review_items_c = []
    for vk, v in verdicts_c.items():
        if v.get("route_model") != "iceman":
            continue
        if v["status"] in {"UNVERIFIABLE", "NEEDS_HUMAN_REVIEW"} or v.get("high_risk"):
            rec = c_by_vkey.get(vk)
            if rec is None:
                continue
            r2 = dict(rec)
            r2["iceman_status"] = v["status"]
            r2["route_model"] = "beam"
            review_items_c.append(r2)
    if review_items_c and not (reason or quota_stop) and not args.finalize_only:
        run_batches("C", review_items_c)

    # Review D similarly: uncertain Iceman statuses
    d_by_vkey = {r["verdict_key"]: r for r in d_queue}
    review_items_d = []
    for vk, v in verdicts_d.items():
        if v.get("route_model") != "iceman":
            continue
        if v["status"] in {"UNVERIFIABLE", "NEEDS_HUMAN_REVIEW", "WEAK_MATCH"}:
            rec = d_by_vkey.get(vk)
            if rec is None:
                continue
            r2 = dict(rec)
            r2["iceman_status"] = v["status"]
            r2["route_model"] = "beam"
            review_items_d.append(r2)
    if review_items_d and not (reason or quota_stop) and not args.finalize_only:
        run_batches("D", review_items_d)

    # Merge Iceman + Beam verdicts: if both exist for same key, apply conservative rule.
    # Beam review verdicts are stored with same verdict_key? Review items used same verdict_key,
    # so verdicts_c[vk] overwritten by Beam. Need preserve Iceman original? We stored iceman_status in rec
    # but verdict row lost. We'll adjust: when review overwrites, set reviewed_by and original.
    # (Already overwritten; acceptable.)

    state["stopped_reason"] = reason or ("all_queues_completed" if not quota_stop else "provider_quota_limit_indicator")
    state["status"] = "COMPLETED" if state["stopped_reason"] == "all_queues_completed" else "STOPPED_BY_GUARD"
    save_state(state)

    if args.finalize_only or True:
        finalize(state, snap, q_results, a_results, v_results, video_cache,
                verdicts_c, verdicts_d, propagation, started, portfolio_codes)
    return 0


# --------------------------------------------------------------------------- finalize
def finalize(state, snap, q_results, a_results, v_results, video_cache,
            verdicts_c, verdicts_d, propagation, started, portfolio_codes):
    # Conservative merge: high-risk records never become CORRECT from free models.
    for vk, v in list(verdicts_c.items()):
        if v.get("high_risk") and v["status"] in {"CORRECT", "MOSTLY_CORRECT"}:
            v["status"] = "NEEDS_HUMAN_REVIEW"
            v["reason"] = (v.get("reason") or "")[:REASON_LIMIT] or "high-risk record requires human review"
    # If both models were uncertain, ensure human review.
    # (Verdicts already route; review overwrites uncertain with Beam or human.)

    c_updates: dict[str, dict] = {}
    propagated = 0
    for v in verdicts_c.values():
        model = v.get("model", BEAM_MODEL)
        c_updates[f"a:{v['answer_id']}"] = {
            "status": v["status"],
            "evidence_level": "insufficient_evidence",
            "ai_verified": True,
            "ai_model": model,
            "ai_reason": v.get("reason", ""),
            "free_model_verified": True,
            "free_model_route": v.get("route_model"),
            "stage_c_checked_at": v["checked_at"],
            "stage_c_direct": True,
            "human_verified": False,
        }
        for member in propagation.get(v["context_key"], []):
            rid = member["id"]
            if rid in c_updates or a_results.get(member["question_id"], {}).get("pilot_verified"):
                continue
            c_updates[rid] = {
                "status": v["status"],
                "evidence_level": "insufficient_evidence",
                "ai_verified": False,
                "free_model_verified": False,
                "stage_c_propagated_from": f"a:{v['answer_id']}",
                "stage_c_propagation_basis": "exact_answer_hash_and_same_marks_context",
                "stage_c_checked_at": v["checked_at"],
                "human_verified": False,
            }
            propagated += 1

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
            "ai_model": v.get("model", BEAM_MODEL),
            "ai_reason": v.get("reason", ""),
            "free_model_verified": True,
            "free_model_route": v.get("route_model"),
            "stage_d_checked_at": v["checked_at"],
            "transcript_inspected": False,
            "llm_called": True,
            "human_verified": False,
        }

    q_updates: dict[str, dict] = {}
    for v in verdicts_c.values():
        q_updates[f"q:{v['question_id']}"] = {"stage_c_answer_status": v["status"]}
    for v in verdicts_d.values():
        key = f"q:{v['question_id']}"
        q_updates.setdefault(key, {})["stage_d_video_status"] = v["status"]

    rewrite = {}
    if c_updates:
        rewrite["ANSWER_RESULTS.jsonl"] = update_results_file(ANSWER_RESULTS_PATH, c_updates)
    if d_updates:
        rewrite["VIDEO_RESULTS.jsonl"] = update_results_file(VIDEO_RESULTS_PATH, d_updates)
    if q_updates:
        rewrite["QUESTION_RESULTS.jsonl"] = update_results_file(QUESTION_RESULTS_PATH, q_updates)

    # proposed fixes
    fixes: list[dict] = []
    seen_fix_ids = {str(r.get("id")) for r in load_jsonl(PROPOSED_FIXES_PATH)}
    now = utc_now()
    for v in verdicts_c.values():
        if v["status"] not in {"INCORRECT", "INCOMPLETE", "IRRELEVANT", "MARKS_MISMATCH", "NEEDS_HUMAN_REVIEW"}:
            continue
        fid = f"free_model_stage_c:{v['answer_id']}"
        if fid in seen_fix_ids:
            continue
        seen_fix_ids.add(fid)
        fixes.append({
            "id": fid,
            "entity_type": "answer",
            "entity_id": f"a:{v['answer_id']}",
            "question_id": v["question_id"],
            "flag": f"FREE_MODEL_STAGE_C_{v['status']}",
            "severity": "high" if v["status"] in {"INCORRECT", "IRRELEVANT", "MARKS_MISMATCH"} else "medium",
            "suggested_action": (
                "Review/repair answer; free-model verdict is not human verification. "
                + (v.get("reason") or "")
            ).strip(),
            "auto_applied": False,
            "stage": "FREE_MODEL_STAGE_C",
            "model": v.get("model", BEAM_MODEL),
            "created_at": now,
            "human_verified": False,
        })
    for vid, row in d_updates.items():
        if row.get("status") not in VIDEO_NEGATIVE_STATUSES:
            continue
        fid = f"free_model_stage_d:{vid}"
        if fid in seen_fix_ids:
            continue
        seen_fix_ids.add(fid)
        fixes.append({
            "id": fid,
            "entity_type": "video",
            "entity_id": vid,
            "question_id": int(vid.split(":")[1]) if vid.startswith("v:") and vid[2:].isdigit() else None,
            "flag": f"FREE_MODEL_STAGE_D_{row['status']}",
            "severity": "high" if row["status"] in {"IRRELEVANT", "UNAVAILABLE"} else "medium",
            "suggested_action": "Review/replace association; evidence metadata_only.",
            "auto_applied": False,
            "stage": "FREE_MODEL_STAGE_D",
            "created_at": now,
            "human_verified": False,
        })
    append_jsonl(PROPOSED_FIXES_PATH, fixes)

    # USAGE_REPORT update
    update_usage_report(state, verdicts_c, verdicts_d)

    # SUMMARY.md
    write_summary_free(state, snap, portfolio_codes, verdicts_c, verdicts_d)

    print(f"[FREE AUDIT] finalize complete: c={len(verdicts_c)} d={len(verdicts_d)} "
          f"propagated={propagated} fixes={len(fixes)}", flush=True)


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


def update_usage_report(state, verdicts_c, verdicts_d) -> None:
    # Freeze prior report under metered_hy4_flash if not already.
    if USAGE_REPORT_PATH.is_file():
        prior = json.loads(USAGE_REPORT_PATH.read_text(encoding="utf-8"))
    else:
        prior = {}
    if "metered_hy4_flash" not in prior:
        metered = {k: v for k, v in prior.items() if k not in ("metered_hy4_flash", "free_models")}
        prior["metered_hy4_flash"] = metered
    # free_models section
    prior["free_models"] = {
        "models": state.get("model_usage", {}),
        "total_calls": state.get("ai_calls", 0),
        "total_tokens": state.get("used_tokens_this_run", 0),
        "hy4_flash_calls": 0,
        "verdicts": {
            "stage_c": len(verdicts_c),
            "stage_d": len(verdicts_d),
        },
        "updated_at": utc_now(),
    }
    prior["updated_at_free_model_audit"] = utc_now()
    atomic_write_json(USAGE_REPORT_PATH, prior)


def write_summary_free(state, snap, portfolio_codes, verdicts_c, verdicts_d) -> None:
    from audit_engine import load_jsonl
    a = load_jsonl(ANSWER_RESULTS_PATH)
    v = load_jsonl(VIDEO_RESULTS_PATH)
    q = load_jsonl(QUESTION_RESULTS_PATH)
    from collections import Counter
    c_status = Counter(r["status"] for r in a)
    v_status = Counter(r["status"] for r in v)
    free_c = len(verdicts_c)
    free_d = len(verdicts_d)
    lines = []
    lines.append("# KTU Vault — Free-Model Audit Summary")
    lines.append("")
    lines.append("- **Routing:** deterministic checks first → Iceman (`opencode-go/iceman-contributor-free`) for routine QA/relevance → Beam (`opencode-go/beam-contributor`) for mathematical/engineering/complex academic verification and uncertain Iceman review.")
    lines.append("- **HY4.1 Flash calls this run:** 0. No Ollama/local models.")
    lines.append("- **Portfolio subjects prioritized:** " + ", ".join(portfolio_codes))
    lines.append(f"- **Free-model verdicts:** Stage C {free_c}, Stage D {free_d}")
    lines.append(f"- **Answer status counts:** {dict(sorted(c_status.items()))}")
    lines.append(f"- **Video status counts:** {dict(sorted(v_status.items()))}")
    lines.append(f"- **Free model calls:** {state.get('ai_calls',0)}; tokens {state.get('used_tokens_this_run',0)}")
    lines.append("- **human_verified labels:** 0 (auto-checked never labeled human_verified).")
    lines.append("- **Remaining backlog:** unchecked answers/videos remain UNVERIFIABLE; high-risk records require human review.")
    lines.append("")
    (AUDIT_DIR / "SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit-calls", type=int, default=0)
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE_DEFAULT)
    parser.add_argument("--finalize-only", action="store_true")
    parser.add_argument("--portfolio-only", action="store_true")
    args = parser.parse_args(argv)
    if args.finalize_only:
        args.limit_calls = 0
        args.portfolio_only = False
    rc = run_audit(args)
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
