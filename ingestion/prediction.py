"""Predicted supplementary question paper generation.

Predictions are assembled from historical, verified questions grouped into semantic
clusters. Each slot carries its evidence. The structure (parts, marks, module count)
is derived from the collected papers of the subject, never assumed globally.
"""

import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import select  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    Answer,
    ExaminationPaper,
    HistoricalQuestionStat,
    PredictedPaper,
    PredictedQuestion,
    Question,
    SemanticCluster,
    Subject,
)

DISCLAIMER = (
    "These predicted question papers are AI-generated practice papers based on historical "
    "examination patterns and syllabus analysis. They are not official KTU question papers "
    "and do not guarantee the contents of future examinations."
)


def derive_structure(db: Session, subject_id: int) -> dict:
    papers = db.scalars(
        select(ExaminationPaper).where(ExaminationPaper.subject_id == subject_id)
    ).all()
    part_a_counts, part_b_counts, durations, max_marks = [], [], [], []
    part_a_marks: Counter = Counter()
    part_b_marks: Counter = Counter()
    modules: set[int] = set()
    for paper in papers:
        qs = db.scalars(select(Question).where(Question.paper_id == paper.id)).all()
        a = [q for q in qs if q.section == "Part A"]
        b = [q for q in qs if q.section == "Part B"]
        if a:
            part_a_counts.append(len(a))
            part_a_marks.update(q.marks for q in a if q.marks)
        if b:
            part_b_counts.append(len(b))
            part_b_marks.update(q.marks for q in b if q.marks)
            modules.update(q.module_number for q in b if q.module_number)
        if paper.duration_minutes:
            durations.append(paper.duration_minutes)
        if paper.max_marks:
            max_marks.append(paper.max_marks)
    return {
        "part_a_count": Counter(part_a_counts).most_common(1)[0][0] if part_a_counts else 10,
        "part_a_marks": (part_a_marks.most_common(1)[0][0] if part_a_marks else 3),
        "part_b_full_marks": 14,
        "part_b_questions_per_module": 2,
        "modules": sorted(modules) or [1, 2, 3, 4, 5],
        "duration_minutes": Counter(durations).most_common(1)[0][0] if durations else 180,
        "max_marks": Counter(max_marks).most_common(1)[0][0] if max_marks else 100,
        "derived_from_papers": len(papers),
    }


def _ranked_clusters(db: Session, subject_id: int) -> list[tuple[SemanticCluster, HistoricalQuestionStat]]:
    rows = db.execute(
        select(SemanticCluster, HistoricalQuestionStat)
        .join(HistoricalQuestionStat,
              HistoricalQuestionStat.semantic_cluster_id == SemanticCluster.id)
        .where(SemanticCluster.subject_id == subject_id)
        .order_by(HistoricalQuestionStat.importance_score.desc())
    ).all()
    return rows


def _representative(db: Session, cluster_id: int) -> Question | None:
    return db.scalar(
        select(Question).where(Question.semantic_cluster_id == cluster_id)
        .order_by(Question.marks.desc().nullslast(), Question.id)
        .limit(1)
    )


def _cluster_questions(db: Session, cluster_id: int) -> list[int]:
    return list(db.scalars(
        select(Question.id).where(Question.semantic_cluster_id == cluster_id)
    ).all())


def _answer_id_for(db: Session, question_id: int) -> int | None:
    return db.scalar(
        select(Answer.id).where(Answer.question_id == question_id)
        .order_by(Answer.id.desc()).limit(1)
    )


def generate_for_subject(db: Session, subject_id: int, sets: tuple[str, ...] = ("A", "B", "C")) -> dict:
    from ingestion.analysis import similarity

    subject = db.get(Subject, subject_id)
    if subject is None:
        return {"error": "subject not found"}
    structure = derive_structure(db, subject_id)
    ranked = _ranked_clusters(db, subject_id)
    if not ranked:
        return {"subject": subject.code, "generated": 0, "reason": "no clusters"}
    basis = "historical_evidence" if structure["derived_from_papers"] >= 3 else "syllabus_based_practice"
    structure = {
        **structure,
        "basis": basis,
        "basis_note": (
            "Assembled from verified historical supplementary papers; evidence scores are "
            "historical frequencies, not calibrated probabilities."
            if basis == "historical_evidence" else
            "Too few verified historical papers for reliable prediction: treat this as a "
            "syllabus-based practice paper, not a prediction."
        ),
    }

    by_module: dict[int, list] = {}
    for cluster, stat in ranked:
        representative = _representative(db, cluster.id)
        if representative is None:
            continue
        module = representative.module_number or 0
        by_module.setdefault(module, []).append((cluster, stat, representative))

    generated = 0
    paper_ids_based_on = list(db.scalars(
        select(ExaminationPaper.id).where(ExaminationPaper.subject_id == subject_id)
    ).all())

    for set_index, label in enumerate(sets):
        generation = (db.scalar(
            select(PredictedPaper.generation)
            .where(PredictedPaper.subject_id == subject_id,
                   PredictedPaper.set_label == label)
            .order_by(PredictedPaper.generation.desc()).limit(1)
        ) or 0) + 1
        paper = PredictedPaper(
            subject_id=subject_id,
            set_label=label,
            generation=generation,
            model="evidence-ranking-v1",
            disclaimer=DISCLAIMER,
            structure=structure,
            based_on_papers=paper_ids_based_on,
        )
        db.add(paper)
        db.flush()

        used_clusters: set[int] = set()
        selected_texts: list[str] = []
        number = 1

        def add_slot(section: str, marks: int | None, module: int | None,
                     pool: list, qnumber: str, subq: str | None = None,
                     used: set[int] | None = None) -> bool:
            nonlocal number
            used = used if used is not None else used_clusters
            chosen = None
            for offset in range(len(pool)):
                idx = (set_index * 3 + offset) % len(pool)
                cluster, stat, representative = pool[idx]
                if cluster.id in used:
                    continue
                if len(representative.question_text) < 15:
                    continue  # OCR fragment, not a usable practice question
                if any(similarity(representative.question_text, t) >= 0.6
                       for t in selected_texts):
                    continue  # semantic duplicate within this paper
                chosen = (cluster, stat, representative)
                break
            if chosen is None:
                return False
            cluster, stat, representative = chosen
            used.add(cluster.id)
            selected_texts.append(representative.question_text)
            evidence = dict(stat.evidence or {})
            evidence["cluster_id"] = cluster.id
            evidence["historical_question_ids"] = _cluster_questions(db, cluster.id)
            db.add(PredictedQuestion(
                predicted_paper_id=paper.id,
                question_text=representative.question_text,
                marks=marks,
                module_number=module,
                topic=representative.topic,
                section=section,
                question_number=f"{qnumber}{subq or ''}",
                importance_score=stat.importance_score,
                evidence=evidence,
                reason=(evidence.get("statement") or "") +
                " Selected because its concept ranks high in the historical evidence.",
                related_question_ids=evidence["historical_question_ids"],
                answer_id=_answer_id_for(db, representative.id),
            ))
            return True

        # Part B first: each module has two alternative full questions (OR),
        # each with two sub-questions worth half the full marks.
        all_pool = [row for rows in by_module.values() for row in rows]
        number = 11
        for module in structure["modules"]:
            pool = by_module.get(module) or all_pool
            half = structure["part_b_full_marks"] // 2
            for _ in range(structure["part_b_questions_per_module"]):
                add_slot("Part B", half, module, pool, str(number), "a")
                add_slot("Part B", half, module, pool, str(number), "b")
                number += 1

        # Part A: two questions per module. Concepts may repeat across parts
        # (historical archives are small), never within the same part.
        number = 1
        per_module_a = max(1, structure["part_a_count"] // max(1, len(structure["modules"])))
        for module in structure["modules"]:
            pool = by_module.get(module) or all_pool
            for _ in range(per_module_a):
                if number > structure["part_a_count"]:
                    break
                add_slot("Part A", structure["part_a_marks"], module, pool, str(number))
                number += 1
        while number <= structure["part_a_count"]:
            if not add_slot("Part A", structure["part_a_marks"], None, all_pool, str(number)):
                break
            number += 1
        db.commit()
        generated += 1
    return {"subject": subject.code, "generated": generated, "structure": structure}


def reset_predictions(db: Session) -> int:
    """Delete generated predicted papers that no mock exam depends on."""
    from app.models import MockExam

    used = set(db.scalars(select(MockExam.predicted_paper_id)).all())
    removed = 0
    for paper in db.scalars(select(PredictedPaper)).all():
        if paper.id in used:
            continue
        db.delete(paper)
        removed += 1
    db.commit()
    return removed


def generate_all(db: Session) -> dict:
    subject_ids = db.scalars(
        select(SemanticCluster.subject_id).distinct()
    ).all()
    results = []
    for subject_id in subject_ids:
        results.append(generate_for_subject(db, subject_id))
    return {"subjects": len(results), "papers": sum(r.get("generated", 0) for r in results),
            "details": results}


if __name__ == "__main__":
    import json

    with SessionLocal() as session:
        print("removed old:", reset_predictions(session))
        print(json.dumps(generate_all(session), indent=2))
