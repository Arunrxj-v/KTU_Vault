"""Load authored model answers from batch files into the database.

Batch format (data/generated-answers/batches/batch-XXXX.json):
{
  "batch": 1,
  "generated_by": "SubQ Savant 1.4 (OpenCode)",
  "answers": [
    {"question_id": 12, "answer_md": "# ...", "self_check": "units verified"}
  ]
}

Every answer is validated before insertion. Existing answers are versioned, never
silently destroyed. A checkpoint file records the last processed batch.
"""

import json
import sys
from datetime import UTC, datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    AnswerVersion,
    ContentReviewJob,
    ExaminationPaper,
    Question,
    Subject,
)

BATCH_DIR = PROJECT_ROOT / "data" / "generated-answers" / "batches"
CHECKPOINT = PROJECT_ROOT / "data" / "generated-answers" / "checkpoint.json"
GENERATOR = "SubQ Savant 1.4 (OpenCode)"
MODEL = "SubQ Savant 1.4"


def load_json_tolerant(path: Path) -> dict:
    """Load a batch file, escaping stray literal newlines and trailing commas."""
    raw = path.read_text()
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        pass
    out: list[str] = []
    in_string = escaped = False
    for ch in raw:
        if in_string:
            if escaped:
                out.append(ch)
                escaped = False
            elif ch == "\\":
                out.append(ch)
                escaped = True
            elif ch == '"':
                out.append(ch)
                in_string = False
            elif ch == "\n":
                out.append("\\n")
            elif ch == "\t":
                out.append("\\t")
            else:
                out.append(ch)
        else:
            if ch == '"':
                in_string = True
            out.append(ch)
    fixed = _strip_trailing_commas("".join(out))
    data = json.loads(fixed)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False))
    return data


def _strip_trailing_commas(raw: str) -> str:
    out: list[str] = []
    in_string = escaped = False
    for i, ch in enumerate(raw):
        if in_string:
            out.append(ch)
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
            out.append(ch)
            continue
        if ch == ",":
            rest = raw[i + 1:].lstrip()
            if rest[:1] in ("}", "]"):
                continue  # drop trailing comma
        out.append(ch)
    return "".join(out)


def _sanitize(text: str) -> str:
    """Remove characters PostgreSQL text cannot store (NUL) and stray controls."""
    text = (text or "").replace("\x00", "")
    return "".join(ch for ch in text if ch in "\n\t" or ord(ch) >= 32)


def validate(answer_md: str, marks: int | None) -> list[str]:
    answer_md = _sanitize(answer_md)
    issues = []
    text = (answer_md or "").strip()
    words = len(text.split())
    if words < 20:
        issues.append("too_short")
    minimum = 40 if marks is None else max(30, marks * 10)
    if words < minimum:
        issues.append(f"too_brief_for_marks({words}<{minimum})")
    if "```" in text and text.count("```") % 2:
        issues.append("unbalanced_code_fence")
    if text.count("$") % 2:
        issues.append("unbalanced_math_delimiters")
    return issues


def propagate_identical(db) -> int:
    """Reuse an answer only for exact normalized-text duplicates with the same marks."""
    copied = 0
    # One query for every unanswered target instead of one query per answered hash.
    targets: dict[tuple[str, int | None], list[int]] = {}
    for qid, qhash, marks in db.execute(
        select(Question.id, Question.question_hash, Question.marks)
        .outerjoin(Answer, Answer.question_id == Question.id)
        .where(Answer.id.is_(None))
    ).all():
        targets.setdefault((qhash, marks or None), []).append(qid)
    if not targets:
        return 0
    answered = db.execute(
        select(Question.question_hash, Question.marks, Answer.content_md)
        .join(Answer, Answer.question_id == Question.id)
        .distinct(Question.question_hash, Question.marks)
    ).all()
    for qhash, marks, content in answered:
        for target_id in targets.get((qhash, marks or None), []):
            db.add(Answer(
                question_id=target_id,
                content_md=content,
                provider="opencode",
                model=MODEL,
                prompt_version="authored-v1-reused",
                quality_status="ai_generated",
                review_status="not_reviewed",
                references=[{"kind": "reuse",
                             "title": "Identical question text and marks; answer reused"}],
            ))
            copied += 1
    db.commit()
    return copied


def load_batch(path: Path) -> dict:
    payload = load_json_tolerant(path)
    stats = {"batch": payload.get("batch"), "loaded": 0, "skipped": 0, "flagged": 0}
    with SessionLocal() as db:
        for entry in payload["answers"]:
            question = db.get(Question, entry["question_id"])
            if question is None:
                stats["skipped"] += 1
                continue
            issues = validate(entry["answer_md"], question.marks)
            if issues:
                db.add(ContentReviewJob(
                    entity_type="question", entity_id=question.id,
                    reason=f"authored answer rejected: {', '.join(issues)}",
                ))
                db.commit()
                stats["flagged"] += 1
                continue
            answer_md = _sanitize(entry["answer_md"])
            existing = db.scalar(
                select(Answer).where(Answer.question_id == question.id)
                .order_by(Answer.id.desc())
            )
            if existing is not None:
                if existing.content_md == answer_md:
                    stats["unchanged"] = stats.get("unchanged", 0) + 1
                    continue
                version = (db.query(AnswerVersion)
                           .filter(AnswerVersion.answer_id == existing.id).count())
                db.add(AnswerVersion(
                    answer_id=existing.id, version=version + 1,
                    content_md=existing.content_md,
                    change_note="replaced by authored answer",
                ))
                existing.content_md = answer_md
                existing.provider = "opencode"
                existing.model = MODEL
                existing.prompt_version = "authored-v1"
                existing.quality_status = "ai_generated"
                existing.review_status = "not_reviewed"
                existing.references = entry.get("references") or []
                existing.generated_at = datetime.now(UTC)
            else:
                db.add(Answer(
                    question_id=question.id,
                    content_md=answer_md,
                    provider="opencode",
                    model=MODEL,
                    prompt_version="authored-v1",
                    quality_status="ai_generated",
                    review_status="not_reviewed",
                    references=entry.get("references") or [],
                ))
            stats["loaded"] += 1
        db.commit()
        stats["reused"] = propagate_identical(db)
    checkpoint = {}
    if CHECKPOINT.exists():
        checkpoint = json.loads(CHECKPOINT.read_text())
    checkpoint.update({
        "last_batch": stats["batch"],
        "last_batch_file": path.name,
        "updated_at": datetime.now(UTC).isoformat(),
        "generated_by": GENERATOR,
    })
    CHECKPOINT.write_text(json.dumps(checkpoint, indent=2))
    return stats


def main() -> None:
    paths = sorted(BATCH_DIR.glob("batch-*.json"))
    if len(sys.argv) > 1:
        wanted = {f"batch-{int(n):04d}.json" for n in sys.argv[1:]}
        paths = [p for p in paths if p.name in wanted]
    for path in paths:
        print(path.name, json.dumps(load_batch(path)))


if __name__ == "__main__":
    main()
