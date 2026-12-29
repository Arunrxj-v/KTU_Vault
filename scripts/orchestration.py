"""Orchestration state manager for the answer-generation run.

Subcommands
-----------
audit               Print live counts from PostgreSQL (overall, scheme, branch, subject).
rebuild             Rebuild/refresh queue.json from the live database.
document-unreadable Create ContentReviewJobs for questions whose text is unusable.
claim               Atomically claim the next unit for a worker and write its assignment.
mark                Update a unit status (authored / loaded / failed / pending).
validate            Validate the batch files a worker wrote for a unit (no DB writes).
load                Validate then load a unit's batches through the versioned loader.
load-ready          Load every unit currently marked "authored".
checkpoint          Recompute checkpoint.json from the database.
status              Compact queue/checkpoint summary.

All queue mutations happen under an exclusive flock so parallel workers can never
claim the same unit.
"""

from __future__ import annotations

import argparse
import fcntl
import json
import sys
from collections import defaultdict
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    Branch,
    ContentReviewJob,
    CurriculumMapping,
    ExaminationPaper,
    Module,
    PredictedQuestion,
    Question,
    Scheme,
    Subject,
    Syllabus,
)

ORCH_DIR = PROJECT_ROOT / "data" / "generated-answers" / "orchestration"
QUEUE = ORCH_DIR / "queue.json"
WORKERS = ORCH_DIR / "workers.json"
CHECKPOINT = ORCH_DIR / "checkpoint.json"
ASSIGN_DIR = ORCH_DIR / "assignments"
OUT_DIR = ORCH_DIR / "out"
LOG_DIR = ORCH_DIR / "logs"
LOCK = ORCH_DIR / "queue.lock"

CHUNK = 40
MAX_ATTEMPTS = 3
ACTIVE_STATUSES = {"in_progress", "authored"}

GENERATED_BY = "SubQ Savant 1.4 (OpenCode)"


def now() -> str:
    return datetime.now(UTC).isoformat()


def ensure_dirs() -> None:
    for d in (ORCH_DIR, ASSIGN_DIR, OUT_DIR, LOG_DIR):
        d.mkdir(parents=True, exist_ok=True)


@contextmanager
def queue_lock():
    ensure_dirs()
    with open(LOCK, "w") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def read_json(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text())


def write_json(path: Path, payload) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
    tmp.replace(path)


def load_queue() -> dict:
    return read_json(QUEUE, {"updated_at": None, "chunk_size": CHUNK, "items": []})


# --------------------------------------------------------------------------- audit


def _unanswered_by_subject(db, include_short: bool = False) -> list[tuple[int, str, str, list[int]]]:
    stmt = (
        select(Subject.id, Subject.code, Subject.name, Question.id, Question.question_text)
        .join(ExaminationPaper, ExaminationPaper.subject_id == Subject.id)
        .join(Question, Question.paper_id == ExaminationPaper.id)
        .where(~select(Answer.id).where(Answer.question_id == Question.id).exists())
        .order_by(Subject.id, Question.id)
    )
    if not include_short:
        stmt = stmt.where(func.length(Question.question_text) > 30)
    reviewed = set(db.scalars(
        select(ContentReviewJob.entity_id).where(
            ContentReviewJob.entity_type == "question", ContentReviewJob.status == "open"
        )
    ).all()) if include_short else set()
    grouped: dict[int, tuple[str, str, list[int]]] = {}
    for sid, code, name, qid, text in db.execute(stmt).all():
        if qid in reviewed:
            continue
        if not include_short and len(text or "") <= 30:
            continue
        if include_short and len(text or "") <= 30 and _classify_short(text) != "usable":
            continue
        if sid not in grouped:
            grouped[sid] = (code, name, [])
        grouped[sid][2].append(qid)
    return [(sid, c, n, ids) for sid, (c, n, ids) in grouped.items()]


def cmd_audit(_args) -> None:
    with SessionLocal() as db:
        eligible = db.scalar(
            select(func.count(Question.id)).where(func.length(Question.question_text) > 30)
        ) or 0
        answered = db.scalar(
            select(func.count(func.distinct(Answer.question_id)))
            .join(Question, Question.id == Answer.question_id)
            .where(func.length(Question.question_text) > 30)
        ) or 0
        total = db.scalar(select(func.count(Question.id))) or 0
        short = total - eligible
        open_jobs = db.scalar(
            select(func.count(ContentReviewJob.id)).where(ContentReviewJob.status == "open")
        ) or 0
        predicted_total = db.scalar(select(func.count(PredictedQuestion.id))) or 0
        predicted_done = db.scalar(
            select(func.count(PredictedQuestion.id)).where(PredictedQuestion.answer_id.is_not(None))
        ) or 0
        subjects = _unanswered_by_subject(db)
        scheme_rows = db.execute(
            select(Scheme.code, func.count(Question.id))
            .join(Subject, Subject.scheme_id == Scheme.id)
            .join(ExaminationPaper, ExaminationPaper.subject_id == Subject.id)
            .join(Question, Question.paper_id == ExaminationPaper.id)
            .where(
                func.length(Question.question_text) > 30,
                ~select(Answer.id).where(Answer.question_id == Question.id).exists(),
            )
            .group_by(Scheme.code)
        ).all()
        branch_rows = db.execute(
            select(Branch.name, func.count(func.distinct(Question.id)))
            .join(CurriculumMapping, CurriculumMapping.branch_id == Branch.id)
            .join(Subject, Subject.id == CurriculumMapping.subject_id)
            .join(ExaminationPaper, ExaminationPaper.subject_id == Subject.id)
            .join(Question, Question.paper_id == ExaminationPaper.id)
            .where(
                func.length(Question.question_text) > 30,
                ~select(Answer.id).where(Answer.question_id == Question.id).exists(),
            )
            .group_by(Branch.name)
            .order_by(func.count(func.distinct(Question.id)).desc())
        ).all()

    print("LIVE AUDIT")
    print(f"  total questions            : {total}")
    print(f"  eligible (usable text)     : {eligible}")
    print(f"  short/unusable text        : {short}")
    print(f"  answered (stored answers)  : {answered}")
    print(f"  unanswered (eligible)      : {eligible - answered}")
    print(f"  open review jobs           : {open_jobs}")
    print(f"  predicted linked           : {predicted_done}/{predicted_total}")
    print(f"  subjects with unanswered   : {len(subjects)}")
    print("  unanswered by scheme      :", dict(scheme_rows))
    print("  unanswered by branch:")
    for name, count in branch_rows:
        print(f"    {name:60s} {count}")
    print("  top subjects:")
    for sid, code, name, ids in sorted(subjects, key=lambda r: -len(r[3]))[:15]:
        print(f"    {code:10s} {name[:50]:50s} {len(ids)}")


# ------------------------------------------------------------------------- rebuild


def cmd_rebuild(args) -> None:
    with queue_lock():
        with SessionLocal() as db:
            subjects = _unanswered_by_subject(db, include_short=getattr(args, "include_short", False))
        unanswered = {qid for _, _, _, ids in subjects for qid in ids}
        queue = load_queue()
        items = queue.get("items", [])
        by_id = {item["unit_id"]: item for item in items}
        if getattr(args, "reset_active", False):
            for item in items:
                if item["status"] == "in_progress":
                    item["status"] = "pending"
                    item["assigned_worker"] = None

        # Refresh existing units: drop loaded ids, mark completed when exhausted.
        for item in items:
            remaining = [q for q in item["question_ids"] if q in unanswered]
            if not remaining:
                item["question_ids"] = []
                item["unanswered"] = 0
                item["status"] = "completed"
                item["assigned_worker"] = None
                continue
            item["question_ids"] = remaining
            item["unanswered"] = len(remaining)
            if item["status"] == "completed":  # defensive: ids reappeared
                item["status"] = "pending"

        # New units for ids not covered by any existing unit.
        covered: dict[int, set[int]] = defaultdict(set)
        for item in items:
            covered[item["subject_id"]].update(item["question_ids"])
        counters: dict[int, int] = defaultdict(int)
        for item in items:
            suffix = item["unit_id"].rsplit("-u", 1)[-1]
            if suffix.isdigit():
                counters[item["subject_id"]] = max(counters[item["subject_id"]], int(suffix))
        added = 0
        for sid, code, name, ids in subjects:
            leftover = sorted(set(ids) - covered[sid])
            for start in range(0, len(leftover), CHUNK):
                chunk = leftover[start:start + CHUNK]
                counters[sid] += 1
                unit_id = f"s{sid}-u{counters[sid]}"
                if unit_id in by_id:
                    continue
                items.append({
                    "unit_id": unit_id,
                    "subject_id": sid,
                    "subject_code": code,
                    "subject_name": name,
                    "question_ids": chunk,
                    "total": len(chunk),
                    "unanswered": len(chunk),
                    "status": "pending",
                    "assigned_worker": None,
                    "attempts": 0,
                    "batches": [],
                })
                added += 1
        queue.update({"updated_at": now(), "chunk_size": CHUNK, "items": items})
        write_json(QUEUE, queue)
        counts = defaultdict(int)
        for item in items:
            counts[item["status"]] += 1
        print(f"queue rebuilt: {len(items)} units (+{added} new), statuses {dict(counts)}, "
              f"unanswered {sum(item['unanswered'] for item in items)}")


# --------------------------------------------------------------- document-unreadable


def _classify_short(text: str) -> str:
    """Return 'usable' or 'unreadable' for a question whose text is <=30 chars."""
    clean = " ".join((text or "").split())
    if len(clean) < 12:
        return "unreadable"
    words = [w for w in clean.split() if any(ch.isalpha() for ch in w)]
    letters = sum(ch.isalpha() for ch in clean)
    if len(words) < 2 or letters < 6:
        return "unreadable"
    # OCR noise: almost no alphabetic content relative to length.
    if letters / max(len(clean), 1) < 0.35:
        return "unreadable"
    lowered = clean.lower().strip(" .():")
    if lowered in {"marks", "module", "modute", "question", "ans", "answer"}:
        return "unreadable"
    return "usable"


def cmd_document_unreadable(_args) -> None:
    with SessionLocal() as db:
        short = db.execute(
            select(Question.id, Question.question_text)
            .where(func.length(Question.question_text) <= 30)
            .order_by(Question.id)
        ).all()
        existing = set(db.scalars(
            select(ContentReviewJob.entity_id).where(ContentReviewJob.entity_type == "question")
        ))
        created = 0
        usable = 0
        for qid, text in short:
            if _classify_short(text or "") == "usable":
                usable += 1
                continue
            if qid in existing:
                continue
            snippet = " ".join((text or "").split())[:120]
            db.add(ContentReviewJob(
                entity_type="question", entity_id=qid, status="open",
                reason=f'unreadable question text ({len(text or "")} chars): "{snippet}"',
            ))
            created += 1
        db.commit()
        print(f"documented {created} unreadable questions; {usable} short-but-usable "
              f"questions left for authoring; jobs already existed for "
              f"{len(short) - created - usable}")


# --------------------------------------------------------------------------- claim


def _assignment_payload(db, item: dict) -> dict:
    qids = item["question_ids"]
    rows = db.execute(
        select(
            Question.id, Question.question_text, Question.marks, Question.module_number,
            Question.section, Question.question_number, Question.subquestion,
            ExaminationPaper.exam_year, ExaminationPaper.exam_month, ExaminationPaper.exam_type,
            Subject.code, Subject.name, Scheme.code,
        )
        .join(ExaminationPaper, ExaminationPaper.id == Question.paper_id)
        .join(Subject, Subject.id == ExaminationPaper.subject_id)
        .join(Scheme, Scheme.id == Subject.scheme_id)
        .where(Question.id.in_(qids))
        .order_by(Question.id)
    ).all()
    branches = db.scalars(
        select(Branch.name)
        .join(CurriculumMapping, CurriculumMapping.branch_id == Branch.id)
        .where(CurriculumMapping.subject_id == item["subject_id"])
        .distinct()
    ).all()
    modules: dict[int, dict] = {}
    syllabus_ids = db.scalars(
        select(Syllabus.id).where(Syllabus.subject_id == item["subject_id"])
    ).all()
    for module in db.scalars(
        select(Module).where(Module.syllabus_id.in_(syllabus_ids)).order_by(Module.number)
    ).all():
        modules[str(module.number)] = {
            "title": module.title,
            "content": (module.content or "")[:1500],
        }
    questions = []
    for (qid, text, marks, module_no, section, qno, sub, year, month, etype,
         subj_code, subj_name, scheme) in rows:
        questions.append({
            "question_id": qid,
            "question_text": text,
            "marks": marks,
            "module_number": module_no,
            "section": section,
            "question_number": qno,
            "subquestion": sub,
            "paper": f"{month} {year} ({etype})",
        })
    subject = rows[0] if rows else None
    return {
        "unit_id": item["unit_id"],
        "created_at": now(),
        "subject": {
            "id": item["subject_id"],
            "code": subject[10] if subject else item["subject_code"],
            "name": subject[11] if subject else item["subject_name"],
            "scheme": subject[12] if subject else None,
            "branches": branches,
        },
        "syllabus_modules": modules,
        "questions": questions,
    }


def cmd_claim(args) -> None:
    with queue_lock():
        queue = load_queue()
        items = queue["items"]
        busy_subjects = {
            item["subject_id"] for item in items if item["status"] in ACTIVE_STATUSES
        }
        candidate = None
        for item in items:
            if item["status"] not in ("pending", "failed"):
                continue
            if item["subject_id"] in busy_subjects:
                continue
            if item.get("attempts", 0) >= MAX_ATTEMPTS:
                continue
            candidate = item
            break
        if candidate is None:
            print("STOP")
            return
        with SessionLocal() as db:
            payload = _assignment_payload(db, candidate)
        candidate.update({
            "status": "in_progress",
            "assigned_worker": args.worker,
            "claimed_at": now(),
            "attempts": candidate.get("attempts", 0) + 1,
        })
        queue["updated_at"] = now()
        write_json(QUEUE, queue)
        assign_path = ASSIGN_DIR / f"{candidate['unit_id']}.json"
        write_json(assign_path, payload)
        workers = read_json(WORKERS, {"workers": []})
        workers["updated_at"] = now()
        workers["workers"] = [
            w for w in workers["workers"] if w.get("worker_id") != args.worker
        ] + [{
            "worker_id": args.worker,
            "assigned_subject": candidate["subject_code"],
            "assigned_unit": candidate["unit_id"],
            "started_at": now(),
            "status": "running",
        }]
        write_json(WORKERS, workers)
        out_dir = OUT_DIR / candidate["unit_id"]
        out_dir.mkdir(parents=True, exist_ok=True)
        print(assign_path)


# ---------------------------------------------------------------------------- mark


def cmd_mark(args) -> None:
    with queue_lock():
        queue = load_queue()
        target = next((i for i in queue["items"] if i["unit_id"] == args.unit), None)
        if target is None:
            print(f"unknown unit {args.unit}", file=sys.stderr)
            sys.exit(1)
        target["status"] = args.status
        target[f"{args.status}_at"] = now()
        if args.status == "failed":
            target["last_error"] = args.error or "unknown error"
        if args.status in ("loaded", "completed", "failed", "pending"):
            target["assigned_worker"] = None
        queue["updated_at"] = now()
        write_json(QUEUE, queue)
        print(f"{args.unit} -> {args.status}")


# ------------------------------------------------------------------------ validate


def _marks_map(qids: list[int]) -> dict[int, int | None]:
    with SessionLocal() as db:
        return dict(db.execute(
            select(Question.id, Question.marks).where(Question.id.in_(qids))
        ).all())


def _validate_unit(unit: dict) -> tuple[list[str], dict]:
    errors: list[str] = []
    info = {"files": 0, "entries": 0, "missing": [], "unknown": [], "duplicates": [],
            "invalid": {}}
    out_dir = OUT_DIR / unit["unit_id"]
    files = sorted(out_dir.glob("batch-*.json"))
    info["files"] = len(files)
    if not files:
        errors.append("no batch files")
        return errors, info
    expected = set(unit["question_ids"])
    marks = _marks_map(unit["question_ids"])
    seen: dict[int, str] = {}
    for path in files:
        try:
            payload = json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
            continue
        answers = payload.get("answers")
        if not isinstance(answers, list):
            errors.append(f"{path.name}: missing answers list")
            continue
        for entry in answers:
            qid = entry.get("question_id")
            info["entries"] += 1
            if qid not in expected:
                info["unknown"].append(qid)
                continue
            if qid in seen:
                info["duplicates"].append(qid)
                continue
            seen[qid] = path.name
            text = (entry.get("answer_md") or "").strip()
            words = len(text.split())
            minimum = max(30, (marks.get(qid) or 4) * 10)
            problems = []
            if not text:
                problems.append("empty")
            elif words < 20:
                problems.append(f"too_short({words})")
            elif words < minimum:
                problems.append(f"too_brief_for_marks({words}<{minimum})")
            if text.count("```") % 2:
                problems.append("unbalanced_code_fence")
            if text.count("$") % 2:
                problems.append("unbalanced_math_delimiters")
            if not entry.get("self_check"):
                problems.append("missing_self_check")
            if problems:
                info["invalid"][qid] = problems
    info["missing"] = sorted(expected - set(seen))
    if info["unknown"]:
        errors.append(f"unknown question ids: {info['unknown'][:10]}")
    if info["duplicates"]:
        errors.append(f"duplicate question ids: {info['duplicates'][:10]}")
    if info["missing"]:
        errors.append(f"missing {len(info['missing'])} question ids: {info['missing'][:10]}")
    if info["invalid"]:
        errors.append(f"invalid answers: {dict(list(info['invalid'].items())[:10])}")
    return errors, info


def cmd_validate(args) -> None:
    queue = load_queue()
    unit = next((i for i in queue["items"] if i["unit_id"] == args.unit), None)
    if unit is None:
        print(f"unknown unit {args.unit}", file=sys.stderr)
        sys.exit(1)
    errors, info = _validate_unit(unit)
    print(json.dumps({"unit": unit["unit_id"], "files": info["files"],
                      "entries": info["entries"], "missing": len(info["missing"]),
                      "invalid": len(info["invalid"]), "errors": errors}, indent=2))
    sys.exit(0 if not errors else 1)


# ---------------------------------------------------------------------------- load


def _load_unit(unit_id: str) -> dict:
    from scripts.load_authored_answers import load_batch

    queue = load_queue()
    unit = next((i for i in queue["items"] if i["unit_id"] == unit_id), None)
    if unit is None:
        raise SystemExit(f"unknown unit {unit_id}")
    errors, info = _validate_unit(unit)
    if errors:
        mark_unit(unit_id, "failed", error="; ".join(errors)[:500])
        return {"unit": unit_id, "status": "failed", "errors": errors}
    loaded = flagged = 0
    for path in sorted((OUT_DIR / unit_id).glob("batch-*.json")):
        stats = load_batch(path)
        loaded += stats["loaded"] + stats.get("unchanged", 0)
        flagged += stats["flagged"]
    mark_unit(unit_id, "loaded", batches=[
        p.name for p in sorted((OUT_DIR / unit_id).glob("batch-*.json"))
    ])
    # Record the completed unit id explicitly; update_checkpoint reads queue state
    # under its own lock, so set last_completed_batch after recomputation.
    checkpoint = update_checkpoint()
    checkpoint["last_completed_batch"] = unit_id
    write_json(CHECKPOINT, checkpoint)
    return {"unit": unit_id, "status": "loaded", "loaded": loaded,
            "flagged": flagged, "remaining": checkpoint["remaining"]}


def mark_unit(unit_id: str, status: str, error: str | None = None,
              batches: list[str] | None = None) -> None:
    with queue_lock():
        queue = load_queue()
        target = next(i for i in queue["items"] if i["unit_id"] == unit_id)
        target["status"] = status
        target[f"{status}_at"] = now()
        if error:
            target["last_error"] = error
        if batches is not None:
            target["batches"] = batches
        if status in ("loaded", "completed", "failed", "pending"):
            target["assigned_worker"] = None
        queue["updated_at"] = now()
        write_json(QUEUE, queue)


def cmd_load(args) -> None:
    result = _load_unit(args.unit)
    print(json.dumps(result, indent=2))
    if result.get("status") != "loaded":
        sys.exit(1)


def cmd_load_ready(_args) -> None:
    queue = load_queue()
    ready = [i["unit_id"] for i in queue["items"] if i["status"] == "authored"]
    print(f"authored units: {len(ready)}")
    for unit_id in ready:
        print(json.dumps(_load_unit(unit_id)))


# ---------------------------------------------------------------------- checkpoint


def update_checkpoint() -> dict:
    with SessionLocal() as db:
        answered = db.scalar(
            select(func.count(func.distinct(Answer.question_id)))
            .join(Question, Question.id == Answer.question_id)
            .where(func.length(Question.question_text) > 30)
        ) or 0
        answer_rows = db.scalar(select(func.count(Answer.id))) or 0
        answered_all = db.scalar(select(func.count(func.distinct(Answer.question_id)))) or 0
        eligible = db.scalar(
            select(func.count(Question.id)).where(func.length(Question.question_text) > 30)
        ) or 0
        predicted_total = db.scalar(select(func.count(PredictedQuestion.id))) or 0
        predicted_done = db.scalar(
            select(func.count(PredictedQuestion.id)).where(PredictedQuestion.answer_id.is_not(None))
        ) or 0
    queue = load_queue()
    loaded_units = [i for i in queue["items"] if i["status"] == "loaded"]
    payload = {
        "updated_at": now(),
        "last_completed_batch": loaded_units[-1]["unit_id"] if loaded_units else None,
        "loaded_answers": answered,
        "loaded_answers_note": "distinct eligible questions (>30 chars) with a stored answer",
        "answer_rows": answer_rows,
        "answered_questions_all": answered_all,
        "remaining": eligible - answered,
        "predicted_total": predicted_total,
        "predicted_linked": predicted_done,
    }
    write_json(CHECKPOINT, payload)
    return payload


def cmd_checkpoint(_args) -> None:
    print(json.dumps(update_checkpoint(), indent=2))


def cmd_release(args) -> None:
    with queue_lock():
        queue = load_queue()
        target = next((i for i in queue["items"] if i["unit_id"] == args.unit), None)
        if target is None:
            print(f"unknown unit {args.unit}", file=sys.stderr)
            sys.exit(1)
        target["status"] = "pending"
        target["assigned_worker"] = None
        queue["updated_at"] = now()
        write_json(QUEUE, queue)
    print(f"{args.unit} released to pending")


def cmd_status(_args) -> None:
    queue = load_queue()
    counts = defaultdict(int)
    for item in queue["items"]:
        counts[item["status"]] += 1
    checkpoint = read_json(CHECKPOINT, {})
    print(json.dumps({
        "updated_at": queue.get("updated_at"),
        "units": len(queue["items"]),
        "statuses": dict(counts),
        "unanswered_in_queue": sum(i["unanswered"] for i in queue["items"]),
        "checkpoint": checkpoint,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("audit")
    rebuild = sub.add_parser("rebuild")
    rebuild.add_argument("--reset-active", action="store_true")
    rebuild.add_argument("--include-short", action="store_true")
    sub.add_parser("document-unreadable")
    claim = sub.add_parser("claim")
    claim.add_argument("--worker", required=True)
    mark = sub.add_parser("mark")
    mark.add_argument("unit")
    mark.add_argument("status", choices=["pending", "authored", "loaded", "failed"])
    mark.add_argument("--error")
    validate = sub.add_parser("validate")
    validate.add_argument("unit")
    load = sub.add_parser("load")
    load.add_argument("unit")
    sub.add_parser("load-ready")
    release = sub.add_parser("release")
    release.add_argument("unit")
    sub.add_parser("checkpoint")
    sub.add_parser("status")
    args = parser.parse_args()
    {
        "audit": cmd_audit,
        "rebuild": cmd_rebuild,
        "document-unreadable": cmd_document_unreadable,
        "claim": cmd_claim,
        "mark": cmd_mark,
        "validate": cmd_validate,
        "load": cmd_load,
        "load-ready": cmd_load_ready,
        "release": cmd_release,
        "checkpoint": cmd_checkpoint,
        "status": cmd_status,
    }[args.command](args)


if __name__ == "__main__":
    main()
