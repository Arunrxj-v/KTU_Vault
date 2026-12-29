#!/usr/bin/env python3
"""Authoring worker loop for the leftover KTU answer-generation queue.

Claims one unit at a time, asks OpenCode (DeepSeek V4.1 Flash) to write the batch
files for that unit, validates them, and marks the unit authored or failed.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = str(ROOT / ".venv" / "bin" / "python")
OPENCODE = "/home/arun/.opencode/bin/opencode"
ORCH = str(ROOT / "scripts" / "orchestration.py")
ORCH_DIR = ROOT / "data" / "generated-answers" / "orchestration"
QUEUE = ORCH_DIR / "queue.json"
ASSIGN_DIR = ORCH_DIR / "assignments"
OUT_DIR = ORCH_DIR / "out"
LOG_DIR = ORCH_DIR / "logs"
PROMPT_TMPL = ORCH_DIR / "author-one-unit-prompt.md"

MODEL = "opencode-go/deepseek-v4.1-flash"
OPEN_TIMEOUT = 3600
IDLE_SLEEP = 30
IDLE_LIMIT = 20
MAX_INNER_TRIES = 2


def now() -> str:
    return datetime.now(UTC).isoformat()


def log(worker: str, entry: dict) -> None:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    path = LOG_DIR / f"answer-worker-{worker}.log"
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"at": now(), **entry}, ensure_ascii=False) + "\n")


def orch(*args: str, timeout: int = 300) -> subprocess.CompletedProcess:
    return subprocess.run(
        [PY, ORCH, *args], cwd=ROOT, capture_output=True, text=True, timeout=timeout
    )


def claim(worker: str) -> str | None:
    res = orch("claim", "--worker", worker, timeout=120)
    out = (res.stdout or "").strip()
    if res.returncode != 0 or not out:
        log(worker, {"event": "claim_error", "rc": res.returncode,
                     "stderr": (res.stderr or "")[-500:]})
        return None
    last = out.splitlines()[-1].strip()
    if last == "STOP":
        return None
    return last


def validate(unit: str) -> tuple[bool, dict]:
    res = orch("validate", unit, timeout=180)
    payload: dict = {}
    try:
        payload = json.loads(res.stdout or "{}")
    except ValueError:
        payload = {"errors": [(res.stdout or "")[-1500:], (res.stderr or "")[-1500:]]}
    payload["rc"] = res.returncode
    return res.returncode == 0, payload


def error_summary(report: dict) -> str:
    parts = []
    for key in ("errors", "missing", "unknown", "duplicates", "invalid"):
        value = report.get(key)
        if value:
            parts.append(f"{key}: {json.dumps(value, ensure_ascii=False)[:1200]}")
    return "; ".join(parts)[:1800] or "validation failed"


def build_prompt(worker: str, unit: str, assign_path: Path) -> str:
    text = PROMPT_TMPL.read_text(encoding="utf-8")
    replacements = {
        "{{WORKER_ID}}": worker,
        "{{UNIT_ID}}": unit,
        "{{ASSIGNMENT_PATH}}": str(assign_path),
        "{{OUT_DIR}}": str(OUT_DIR / unit),
        "{{PY}}": PY,
    }
    for key, value in replacements.items():
        text = text.replace(key, value)
    return text


def ask_opencode(worker: str, unit: str, prompt: str, resume: str | None,
                 timeout: int = OPEN_TIMEOUT) -> tuple[int, str | None, Path]:
    # MODEL is the module-level active model set in main().
    stamp = int(time.time())
    logfile = LOG_DIR / f"opencode-{worker}-{unit}-{stamp}.jsonl"
    cmd = [OPENCODE, "run", "--model", MODEL, "--auto", "--format", "json"]
    if resume:
        cmd += ["--session", resume]
    else:
        cmd += ["--title", f"answer {unit}"]
    cmd.append(prompt)
    log(worker, {"event": "opencode_start", "unit": unit, "resume": bool(resume),
                 "log": str(logfile)})
    with logfile.open("w", encoding="utf-8") as fh:
        proc = subprocess.Popen(cmd, cwd=ROOT, stdout=fh, stderr=subprocess.STDOUT,
                                start_new_session=True)
        try:
            rc = proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()
            rc = -9
    text = logfile.read_text(encoding="utf-8", errors="replace")
    match = re.search(r'"sessionID":"([^"]+)"', text)
    sid = match.group(1) if match else None
    return rc, sid, logfile


def archive_out(unit: str, reason: str) -> None:
    src = OUT_DIR / unit
    if not src.exists():
        return
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    dest_dir = ORCH_DIR / "out-archive" / f"{reason}-{stamp}"
    dest_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(src), str(dest_dir / unit))


def queue_status(unit: str) -> str | None:
    try:
        doc = json.loads(QUEUE.read_text(encoding="utf-8"))
    except Exception:
        return None
    for item in doc.get("items", []):
        if item.get("unit_id") == unit:
            return item.get("status")
    return None


def process_unit(worker: str, assign_path: Path) -> None:
    unit = assign_path.name[:-5] if assign_path.name.endswith(".json") else assign_path.stem
    prompt = build_prompt(worker, unit, assign_path)
    sid: str | None = None
    report: dict = {}
    for attempt in range(1, MAX_INNER_TRIES + 1):
        ask_prompt = prompt if attempt == 1 else (
            f"The validation for unit {unit} failed after your previous batch files were written:\n"
            f"{error_summary(report)}\n\n"
            f"Fix the files in {OUT_DIR / unit} so that "
            f"`{PY} scripts/orchestration.py validate {unit}` exits 0. "
            f"Answer every question id from {assign_path}. Do not run claim, mark or load."
        )
        rc, new_sid, logfile = ask_opencode(worker, unit, ask_prompt, sid if attempt > 1 else None)
        sid = new_sid or sid
        ok, report = validate(unit)
        log(worker, {"event": "attempt", "unit": unit, "attempt": attempt, "rc": rc,
                     "session": sid, "valid": ok, "log": str(logfile),
                     "errors": None if ok else error_summary(report)})
        if ok:
            break
    if ok:
        if queue_status(unit) == "in_progress":
            res = orch("mark", unit, "authored", timeout=120)
            log(worker, {"event": "authored", "unit": unit, "rc": res.returncode,
                         "out": (res.stdout or "").strip()[-200:]})
        else:
            log(worker, {"event": "already_moved", "unit": unit, "status": queue_status(unit)})
        return
    summary = error_summary(report)
    res = orch("mark", unit, "failed", "--error", summary, timeout=120)
    log(worker, {"event": "failed", "unit": unit, "rc": res.returncode, "error": summary})
    archive_out(unit, "invalid")


def main() -> None:
    global MODEL
    parser = argparse.ArgumentParser()
    parser.add_argument("--worker", required=True)
    parser.add_argument("--model", default=MODEL)
    args = parser.parse_args()
    MODEL = args.model
    log(args.worker, {"event": "worker_start", "model": MODEL})
    idle = 0
    while True:
        assign = claim(args.worker)
        if assign is None:
            idle += 1
            if idle >= IDLE_LIMIT:
                log(args.worker, {"event": "worker_idle_exit"})
                return
            time.sleep(IDLE_SLEEP)
            continue
        idle = 0
        path = Path(assign)
        if not path.is_file():
            log(args.worker, {"event": "assignment_missing", "path": assign})
            time.sleep(5)
            continue
        try:
            process_unit(args.worker, path)
        except Exception as exc:  # keep the worker alive on unexpected errors
            log(args.worker, {"event": "worker_error", "error": repr(exc)})
            time.sleep(10)


if __name__ == "__main__":
    main()
