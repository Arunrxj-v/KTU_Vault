#!/usr/bin/env python3
"""Build a deterministic job queue for the free-model audit (Iceman + Beam only).

Reads (read-only):
  - audit/INVENTORY.json
  - audit/QUESTION_RESULTS.jsonl
  - audit/ANSWER_RESULTS.jsonl
  - audit/VIDEO_RESULTS.jsonl
  - audit/FREE_MODEL_AUDIT_CHECKPOINT.json
  - audit/FREE_MODEL_VERDICTS_C.jsonl / audit/FREE_MODEL_VERDICTS_D.jsonl

Writes:
  - audit/JOB_QUEUE.jsonl
  - audit/job_inputs/<job_id>.json (per-job input manifest, deterministic)

No LLM calls. No production DB access. No fixes applied.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "audit"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from audit_engine import AUDIT_DIR, atomic_write_json, load_jsonl, utc_now  # noqa: E402

# Local constants/paths (avoid importing DB-dependent modules).
INVENTORY_PATH = AUDIT_DIR / "INVENTORY.json"
QUESTION_RESULTS_PATH = AUDIT_DIR / "QUESTION_RESULTS.jsonl"
ANSWER_RESULTS_PATH = AUDIT_DIR / "ANSWER_RESULTS.jsonl"
VIDEO_RESULTS_PATH = AUDIT_DIR / "VIDEO_RESULTS.jsonl"
VERDICTS_C_PATH = AUDIT_DIR / "FREE_MODEL_VERDICTS_C.jsonl"
VERDICTS_D_PATH = AUDIT_DIR / "FREE_MODEL_VERDICTS_D.jsonl"

ICEMAN_MODEL = "opencode-go/iceman-contributor-free"
BEAM_MODEL = "opencode-go/beam-contributor"
PORTFOLIO_SUBJECT_CODES = ["CST402", "CST464", "CYT100", "GAMAT101"]

HIGH_RISK_ANSWER_FLAGS = frozenset({"OCR_ARTIFACT", "MULTI_QUESTION_MERGED", "INCOMPLETE_MATH_EXPRESSION"})
ANSWER_TEXT_DEFECT_FLAGS = frozenset({"PLACEHOLDER_ANSWER", "TOO_SHORT_ANSWER", "DUPLICATE_ANSWER_TEXT", "EMPTY_ANSWER"})
MARKS_FLAGS = frozenset({"MISSING_MARKS", "UNCERTAIN_MARKS"})

def stable_rank(value: str) -> int:
    return int.from_bytes(hashlib.sha256(value.encode("utf-8")).digest()[:8], "big")


JOB_QUEUE_PATH = AUDIT_DIR / "JOB_QUEUE.jsonl"
CHECKPOINT_PATH = AUDIT_DIR / "FREE_MODEL_AUDIT_CHECKPOINT.json"
JOB_INPUTS_DIR = AUDIT_DIR / "job_inputs"
JOB_OUTPUTS_DIR = AUDIT_DIR / "job_outputs"

# Job statuses
VALID_STATUSES = {
    "PENDING",
    "ASSIGNED",
    "RUNNING",
    "COMPLETED",
    "FAILED",
    "NEEDS_REVIEW",
    "BLOCKED",
}
# Preserve these statuses from an existing queue (do not reset work in progress/done).
PRESERVE_STATUSES = {
    "ASSIGNED",
    "RUNNING",
    "COMPLETED",
    "FAILED",
    "NEEDS_REVIEW",
    "BLOCKED",
}

CHUNK_SIZE_DEFAULT = 20
PORTFOLIO_PRIORITY = {
    "CST402": 1,
    "CST464": 2,
    "CYT100": 3,
    "GAMAT101": 4,
}


def load_verdicts(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in load_jsonl(path):
        key = row.get("verdict_key")
        if isinstance(key, str):
            out[key] = row
    return out


def load_existing_queue(path: Path) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for row in load_jsonl(path):
        jid = row.get("job_id")
        if isinstance(jid, str) and jid:
            out[jid] = row
    return out


def subject_priority(subject_code: str, portfolio_order: list[str]) -> int:
    if subject_code in PORTFOLIO_PRIORITY:
        return PORTFOLIO_PRIORITY[subject_code]
    # Deterministic order after portfolio: stable by portfolio_order index then name.
    if subject_code in portfolio_order:
        return 100 + portfolio_order.index(subject_code)
    # Unknown subjects go last but deterministic.
    return 1000 + (stable_rank(subject_code) % 1000)


def chunk_items(items: list[dict], chunk_size: int) -> list[list[dict]]:
    return [items[i : i + chunk_size] for i in range(0, len(items), chunk_size)]


def job_id_for(stage: str, subject_code: str, chunk_index: int, record_ids: list[str]) -> str:
    # Deterministic and unique. Include a short hash of record IDs so the ID
    # changes if the underlying scope changes (avoids stale duplicate semantics).
    digest = hashlib.sha256(
        ("|".join(record_ids)).encode("utf-8")
    ).hexdigest()[:10]
    return f"{stage}-{subject_code}-{chunk_index:03d}-{digest}"


def model_for_job(stage: str, records: list[dict]) -> str:
    # Fallback: default to iceman; caller may override.
    return "iceman"


def record_id_for(stage: str, rec: dict[str, Any]) -> str:
    if stage == "C":
        return str(rec.get("verdict_key") or f"C:{rec.get('answer_id')}")
    return str(rec.get("verdict_key") or f"D:{rec.get('question_id')}")


def build_job(
    *,
    stage: str,
    subject_code: str,
    chunk_index: int,
    chunk: list[dict],
    portfolio_order: list[str],
    existing: dict[str, dict],
) -> dict[str, Any]:
    record_ids = [record_id_for(stage, r) for r in chunk]
    jid = job_id_for(stage, subject_code, chunk_index, record_ids)
    assigned_model = model_for_job(stage, chunk)
    model_id = BEAM_MODEL if assigned_model == "beam" else ICEMAN_MODEL
    priority = subject_priority(subject_code, portfolio_order)

    subject_name = str(chunk[0].get("subject_name") or "")
    scope = {
        "stage": stage,
        "subject_code": subject_code,
        "subject_name": subject_name,
        "record_count": len(chunk),
        "record_ids": record_ids,
    }
    input_manifest = JOB_INPUTS_DIR / f"{jid}.json"
    output_file = JOB_OUTPUTS_DIR / f"{jid}.jsonl"

    if stage == "C":
        description = (
            f"Verify {len(chunk)} pending Stage C answer records for {subject_code} "
            f"({subject_name}) using {assigned_model} (read-only evidence)."
        )
        expected_output = {
            "format": "jsonl",
            "one_object_per_record": True,
            "required_fields": [
                "verdict_key",
                "answer_record_id",
                "answer_id",
                "question_id",
                "status",
                "reason",
                "evidence_level",
                "model",
                "route_model",
            ],
            "allowed_statuses": [
                "CORRECT",
                "PARTIALLY_CORRECT",
                "INCORRECT",
                "INCOMPLETE",
                "IRRELEVANT",
                "MARKS_MISMATCH",
                "NEEDS_HUMAN_REVIEW",
                "UNVERIFIABLE",
            ],
        }
        acceptance = [
            "Output file exists at output_file_location with one JSON object per input record.",
            "Every verdict_key in input manifest is present exactly once in output.",
            "No production DB writes; no fixes auto-applied.",
            "Statuses are within allowed_statuses and reasons are evidence-based.",
            "No credentials or student data included.",
        ]
    else:
        description = (
            f"Verify {len(chunk)} pending Stage D video associations for {subject_code} "
            f"({subject_name}) using {assigned_model} (metadata-only evidence)."
        )
        expected_output = {
            "format": "jsonl",
            "one_object_per_record": True,
            "required_fields": [
                "verdict_key",
                "question_id",
                "status",
                "evidence_level",
                "reason",
                "model",
                "route_model",
            ],
            "allowed_statuses": [
                "RELEVANT",
                "PARTIALLY_RELEVANT",
                "WEAK_MATCH",
                "IRRELEVANT",
                "UNAVAILABLE",
                "NEEDS_HUMAN_REVIEW",
                "UNVERIFIABLE",
            ],
        }
        acceptance = [
            "Output file exists at output_file_location with one JSON object per input record.",
            "Every verdict_key in input manifest is present exactly once in output.",
            "No production DB writes; no fixes auto-applied.",
            "Statuses are within allowed_statuses and evidence_level is metadata_only unless transcript inspected.",
            "No credentials or student data included.",
        ]

    prev = existing.get(jid)
    prev_status = str((prev or {}).get("status") or "PENDING")
    status = prev_status if prev_status in PRESERVE_STATUSES else "PENDING"
    retry_count = int((prev or {}).get("retry_count") or 0)
    # If a preserved job points at a different output location, keep it; else normalize.
    prev_output = (prev or {}).get("output_file_location")

    job = {
        "job_id": jid,
        "description": description,
        "assigned_model": assigned_model,
        "assigned_model_id": model_id,
        "priority": priority,
        "subject_code": subject_code,
        "dataset_scope": scope,
        "input_files": [
            str(INVENTORY_PATH.relative_to(PROJECT_ROOT)),
            str(QUESTION_RESULTS_PATH.relative_to(PROJECT_ROOT)),
            str(ANSWER_RESULTS_PATH.relative_to(PROJECT_ROOT)),
            str(VIDEO_RESULTS_PATH.relative_to(PROJECT_ROOT)),
            str(CHECKPOINT_PATH.relative_to(PROJECT_ROOT)),
            str(VERDICTS_C_PATH.relative_to(PROJECT_ROOT)),
            str(VERDICTS_D_PATH.relative_to(PROJECT_ROOT)),
            str(input_manifest.relative_to(PROJECT_ROOT)),
        ],
        "expected_output_format": expected_output,
        "acceptance_criteria": acceptance,
        "dependencies": [],
        "status": status,
        "retry_count": retry_count,
        "output_file_location": str(prev_output) if isinstance(prev_output, str) and prev_output else str(output_file.relative_to(PROJECT_ROOT)),
        "created_at": (prev or {}).get("created_at") or utc_now(),
        "updated_at": utc_now(),
    }
    return job, chunk


def write_job_input_manifest(job: dict[str, Any], records: list[dict[str, Any]]) -> None:
    path = PROJECT_ROOT / str(job["input_files"][-1])
    payload = {
        "job_id": job["job_id"],
        "stage": job["dataset_scope"]["stage"],
        "subject_code": job["subject_code"],
        "subject_name": job["dataset_scope"]["subject_name"],
        "assigned_model": job["assigned_model"],
        "assigned_model_id": job["assigned_model_id"],
        "record_count": len(records),
        "records": records,
        "instructions": {
            "no_llm_outside_worker": True,
            "no_production_db_writes": True,
            "no_fixes_auto_applied": True,
            "no_credentials_or_student_data": True,
            "output_format": job["expected_output_format"],
        },
    }
    atomic_write_json(path, payload)


def summarize_queue(jobs: list[dict[str, Any]]) -> dict[str, Any]:
    by_status = Counter(j["status"] for j in jobs)
    by_model = Counter(j["assigned_model"] for j in jobs)
    by_priority = Counter(j["priority"] for j in jobs)
    by_subject = Counter(j["subject_code"] for j in jobs)
    portfolio = {c for c in PORTFOLIO_SUBJECT_CODES}
    portfolio_jobs = [j for j in jobs if j["subject_code"] in portfolio]
    return {
        "total_jobs": len(jobs),
        "by_status": dict(sorted(by_status.items())),
        "by_model": dict(sorted(by_model.items())),
        "by_priority": {str(k): v for k, v in sorted(by_priority.items())},
        "by_subject": dict(sorted(by_subject.items())),
        "portfolio_subjects": PORTFOLIO_SUBJECT_CODES,
        "portfolio_job_count": len(portfolio_jobs),
        "portfolio_by_subject": dict(sorted(Counter(j["subject_code"] for j in portfolio_jobs).items())),
        "portfolio_by_status": dict(sorted(Counter(j["status"] for j in portfolio_jobs).items())),
        "non_portfolio_job_count": len(jobs) - len(portfolio_jobs),
    }



def _load_question_map() -> dict[int, dict]:
    out: dict[int, dict] = {}
    for r in load_jsonl(QUESTION_RESULTS_PATH):
        qid = r.get("question_id")
        if isinstance(qid, int):
            out[qid] = r
    return out


def _is_high_risk_c(answer_row: dict, question_row: dict) -> bool:
    a_flags = set(answer_row.get("flags") or [])
    q_flags = set(question_row.get("flags") or [])
    b_flags = set(question_row.get("stage_b_flags") or [])
    if a_flags & ANSWER_TEXT_DEFECT_FLAGS:
        return True
    if q_flags & HIGH_RISK_ANSWER_FLAGS:
        return True
    if "SOURCE_PDF_CONTENT_MISMATCH" in b_flags:
        return True
    if q_flags & MARKS_FLAGS:
        return True
    return False


def _route_model(stage: str, subject_code: str, answer_row: dict, question_row: dict, video_row: dict | None = None) -> str:
    code = str(subject_code or "").upper()
    if code in PORTFOLIO_SUBJECT_CODES:
        return "beam"
    marks = question_row.get("marks")
    if isinstance(marks, (int, float)) and marks >= 8:
        return "beam"
    if code.startswith(("CST4", "CST3", "CYT", "ECT", "EET")):
        # Engineering/complex subjects lean to beam for safety.
        pass
    if stage == "C":
        if _is_high_risk_c(answer_row, question_row):
            return "beam"
        status = str(answer_row.get("status") or "")
        if status in {"NEEDS_HUMAN_REVIEW", "INCORRECT", "INCOMPLETE", "IRRELEVANT", "MARKS_MISMATCH"}:
            return "beam"
        return "iceman"
    # Stage D
    vr = video_row or {}
    prescreen = str(vr.get("prescreen_relevance") or "")
    status = str(vr.get("status") or "")
    if prescreen in {"LOW", "NONE"}:
        return "beam" if (isinstance(marks, (int, float)) and marks >= 7) or vr.get("duplicate_video_id") else "iceman"
    if status in {"UNVERIFIABLE", "WEAK_MATCH", "UNAVAILABLE", "IRRELEVANT", "NEEDS_HUMAN_REVIEW"}:
        return "beam"
    if vr.get("duplicate_video_id"):
        return "beam"
    return "iceman"


def _iter_pending_c(qmap: dict[int, dict], verdicts_c: dict[str, dict]) -> list[dict]:
    pending: list[dict] = []
    for r in load_jsonl(ANSWER_RESULTS_PATH):
        status = str(r.get("status") or "")
        if status in {"MISSING_ANSWER", "CORRECT", "MOSTLY_CORRECT"}:
            continue
        answer_id = r.get("answer_id")
        verdict_key = f"C:{answer_id}"
        if verdict_key in verdicts_c:
            continue
        qid = r.get("question_id")
        if not isinstance(qid, int):
            continue
        qr = qmap.get(qid, {})
        subject_code = str(qr.get("subject_code") or r.get("subject_code") or "UNKNOWN")
        rec = {
            "verdict_key": verdict_key,
            "answer_record_id": r.get("id"),
            "answer_id": answer_id,
            "question_id": qid,
            "subject_code": subject_code,
            "status": status,
            "flags": r.get("flags") or [],
            "question_flags": qr.get("flags") or [],
            "stage_b_flags": qr.get("stage_b_flags") or [],
            "marks": qr.get("marks"),
            "verification_status": r.get("verification_status"),
        }
        pending.append(rec)
    pending.sort(key=lambda x: (x["subject_code"], 0 if _is_high_risk_c(x, {"flags": x.get("question_flags"), "stage_b_flags": x.get("stage_b_flags"), "marks": x.get("marks")}) else 1, int(x.get("answer_id") or 0)))
    return pending


def _iter_pending_d(qmap: dict[int, dict], verdicts_d: dict[str, dict]) -> list[dict]:
    pending: list[dict] = []
    for r in load_jsonl(VIDEO_RESULTS_PATH):
        qid = r.get("question_id")
        if not isinstance(qid, int):
            continue
        verdict_key = f"D:{qid}"
        if verdict_key in verdicts_d:
            continue
        status = str(r.get("status") or "")
        prescreen = str(r.get("prescreen_relevance") or "")
        # Skip deterministically verified records (high/medium prescreen with resolved positive status).
        if prescreen in {"HIGH", "MEDIUM"} and status in {"RELEVANT", "EXCELLENT_MATCH", "PARTIALLY_RELEVANT"} and not r.get("duplicate_video_id"):
            continue
        qr = qmap.get(qid, {})
        subject_code = str(qr.get("subject_code") or "UNKNOWN")
        rec = {
            "verdict_key": verdict_key,
            "question_id": qid,
            "subject_code": subject_code,
            "status": status,
            "prescreen_relevance": prescreen,
            "canonical_video_id": r.get("canonical_video_id"),
            "duplicate_video_id": bool(r.get("duplicate_video_id")),
            "duplicate_video_id_count": r.get("duplicate_video_id_count"),
            "flags": r.get("flags") or [],
            "marks": qr.get("marks"),
        }
        pending.append(rec)
    pending.sort(key=lambda x: (x["subject_code"], 0 if x.get("prescreen_relevance") in {"LOW","NONE"} else 1, int(x.get("question_id") or 0)))
    return pending


def build_queue(chunk_size: int = CHUNK_SIZE_DEFAULT) -> list[dict[str, Any]]:
    if not INVENTORY_PATH.is_file():
        raise FileNotFoundError(f"Missing inventory: {INVENTORY_PATH}")
    inventory = json.loads(INVENTORY_PATH.read_text(encoding="utf-8"))
    if not isinstance(inventory, dict) or "by_subject" not in inventory:
        raise ValueError("INVENTORY.json missing expected 'by_subject' key")
    subject_name_map: dict[str, str] = {}
    for entry in inventory.get("by_subject", []):
        code = str(entry.get("code") or "")
        name = str(entry.get("name") or "")
        if code and code not in subject_name_map:
            subject_name_map[code] = name

    qmap = _load_question_map()
    verdicts_c = load_verdicts(VERDICTS_C_PATH)
    verdicts_d = load_verdicts(VERDICTS_D_PATH)
    _checkpoint = json.loads(CHECKPOINT_PATH.read_text(encoding="utf-8")) if CHECKPOINT_PATH.is_file() else {}

    c_pending = _iter_pending_c(qmap, verdicts_c)
    d_pending = _iter_pending_d(qmap, verdicts_d)

    # Defensive: no already-verified records.
    c_pending = [r for r in c_pending if r["verdict_key"] not in verdicts_c]
    d_pending = [r for r in d_pending if r["verdict_key"] not in verdicts_d]

    all_subject_codes = sorted({str(r.get("subject_code") or "") for r in c_pending + d_pending if r.get("subject_code")})
    portfolio_order = [c for c in PORTFOLIO_SUBJECT_CODES if c in all_subject_codes]
    remaining = [c for c in all_subject_codes if c not in PORTFOLIO_PRIORITY]
    portfolio_order = portfolio_order + remaining

    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for rec in c_pending:
        code = str(rec["subject_code"])
        rec["subject_name"] = subject_name_map.get(code, "")
        grouped[("C", code)].append(rec)
    for rec in d_pending:
        code = str(rec["subject_code"])
        rec["subject_name"] = subject_name_map.get(code, "")
        grouped[("D", code)].append(rec)

    existing = load_existing_queue(JOB_QUEUE_PATH)
    jobs: list[dict[str, Any]] = []
    manifests: list[tuple[dict[str, Any], list[dict[str, Any]]]] = []

    def subject_sort_key(code: str) -> tuple[int, str]:
        return (subject_priority(code, portfolio_order), code)

    ordered_subjects = sorted({code for _, code in grouped.keys()}, key=subject_sort_key)
    for subject_code in ordered_subjects:
        for stage in ("C", "D"):
            items = grouped.get((stage, subject_code), [])
            if not items:
                continue
            for idx, chunk in enumerate(chunk_items(items, chunk_size), start=1):
                # assign model per job (beam if any record routes to beam)
                assigned = "iceman"
                for rec in chunk:
                    if _route_model(stage, subject_code, rec if stage == "C" else {}, qmap.get(rec.get("question_id"), {}), rec if stage == "D" else None) == "beam":
                        assigned = "beam"
                        break
                job, chunk_records = build_job(
                    stage=stage,
                    subject_code=subject_code,
                    chunk_index=idx,
                    chunk=chunk,
                    portfolio_order=portfolio_order,
                    existing=existing,
                )
                # override assigned_model based on our routing
                job["assigned_model"] = assigned
                job["assigned_model_id"] = BEAM_MODEL if assigned == "beam" else ICEMAN_MODEL
                job["description"] = job["description"].replace(
                    f"using {('beam' if assigned=='iceman' else 'iceman')}", f"using {assigned}"
                ) if False else job["description"]
                # fix description to reflect actual assignment
                job["description"] = (
                    f"Verify {len(chunk)} pending Stage {stage} {'answer records' if stage=='C' else 'video associations'} for {subject_code} "
                    f"using {assigned} (read-only evidence, no DB writes)."
                )
                jobs.append(job)
                manifests.append((job, chunk_records))

    # No duplicates by job_id (defensive).
    seen: set[str] = set()
    deduped: list[dict[str, Any]] = []
    deduped_manifests: list[tuple[dict[str, Any], list[dict[str, Any]]]] = []
    for job, manifest in zip(jobs, manifests):
        if job["job_id"] in seen:
            continue
        seen.add(job["job_id"])
        deduped.append(job)
        deduped_manifests.append((job, manifest))

    JOB_INPUTS_DIR.mkdir(parents=True, exist_ok=True)
    JOB_OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    for job, records in deduped_manifests:
        write_job_input_manifest(job, records)

    JOB_QUEUE_PATH.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(job, ensure_ascii=False, sort_keys=True) for job in deduped]
    JOB_QUEUE_PATH.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    summary = summarize_queue(deduped)
    summary["generated_at"] = utc_now()
    summary["queue_file"] = str(JOB_QUEUE_PATH.relative_to(PROJECT_ROOT))
    summary["checkpoint_file"] = str(CHECKPOINT_PATH.relative_to(PROJECT_ROOT))
    summary["inventory_file"] = str(INVENTORY_PATH.relative_to(PROJECT_ROOT))
    summary["verdict_files"] = [
        str(VERDICTS_C_PATH.relative_to(PROJECT_ROOT)),
        str(VERDICTS_D_PATH.relative_to(PROJECT_ROOT)),
    ]
    summary["chunk_size"] = chunk_size
    summary["pending_source_counts"] = {
        "stage_c_pending_records": len(c_pending),
        "stage_d_pending_records": len(d_pending),
    }
    atomic_write_json(AUDIT_DIR / "JOB_QUEUE_SUMMARY.json", summary)
    return deduped
def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chunk-size", type=int, default=CHUNK_SIZE_DEFAULT,
                        help="Max records per job (default: 20)")
    parser.add_argument("--print-summary", action="store_true", help="Print summary JSON")
    args = parser.parse_args()

    jobs = build_queue(chunk_size=max(1, args.chunk_size))
    summary = summarize_queue(jobs)
    summary["pending_source_counts"] = {
        "stage_c_pending_records": sum(j["dataset_scope"]["record_count"] for j in jobs if j["dataset_scope"]["stage"] == "C"),
        "stage_d_pending_records": sum(j["dataset_scope"]["record_count"] for j in jobs if j["dataset_scope"]["stage"] == "D"),
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
