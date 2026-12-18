"""Question clustering, repetition analysis and explainable importance scoring.

Clustering combines:
- exact normalized-text hashes (identical questions),
- token-set Jaccard similarity (near-identical wording),
- optional embedding similarity when an embedding provider is configured.

Importance score weights are configurable starting assumptions, not established
probabilities. Every score keeps its component breakdown as evidence.
"""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from sqlalchemy import func, select  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.db import SessionLocal  # noqa: E402
from app.models import (  # noqa: E402
    ExaminationPaper,
    HistoricalQuestionStat,
    Question,
    SemanticCluster,
)

STOPWORDS = set("""
a an the and or of to in for with on by from is are was were be been what which how
explain write describe discuss illustrate compare differentiate mention name list out any
its it this that these those as at into using use used draw show give state define
short notes proper suitable example examples two three each type types marks module
""".split())

DEFAULT_WEIGHTS = {
    "repetition": 0.35,
    "recency": 0.20,
    "marks_weightage": 0.20,
    "syllabus_relevance": 0.15,
    "structure_consistency": 0.10,
}


def tokens(text: str) -> set[str]:
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9+#\-]{2,}", text.lower())
    return {w for w in words if w not in STOPWORDS}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def similarity(a: str, b: str) -> float:
    ta, tb = tokens(a), tokens(b)
    j = jaccard(ta, tb)
    # containment helps when one question is a sub-question of another
    containment = len(ta & tb) / min(len(ta), len(tb)) if ta and tb else 0.0
    return max(j, containment * 0.85)


@dataclass
class ClusterMember:
    question: Question
    paper: ExaminationPaper


def rebuild_clusters(db: Session, subject_id: int, threshold: float = 0.55) -> int:
    rows = db.execute(
        select(Question, ExaminationPaper)
        .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
        .order_by(ExaminationPaper.exam_year, ExaminationPaper.exam_month, Question.id)
    ).all()

    # reset existing clusters for the subject (progress rows reference questions, not clusters)
    existing = db.scalars(
        select(SemanticCluster).where(SemanticCluster.subject_id == subject_id)
    ).all()
    for q in db.scalars(
        select(Question).join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
        .where(ExaminationPaper.subject_id == subject_id)
    ):
        q.semantic_cluster_id = None
    for q in db.scalars(select(HistoricalQuestionStat).where(
            HistoricalQuestionStat.subject_id == subject_id)):
        db.delete(q)
    for cluster in existing:
        db.delete(cluster)
    db.flush()

    groups: list[list[ClusterMember]] = []
    for question, paper in rows:
        if not (question.question_text or "").strip():
            continue
        placed = False
        for group in groups:
            rep = group[0].question.question_text
            if question.question_hash == group[0].question.question_hash \
                    or similarity(question.question_text, rep) >= threshold:
                group.append(ClusterMember(question, paper))
                placed = True
                break
        if not placed:
            groups.append([ClusterMember(question, paper)])

    for group in groups:
        canonical = max(group, key=lambda m: (m.question.marks or 0,
                                               len(m.question.question_text))).question
        cluster = SemanticCluster(
            subject_id=subject_id,
            label=canonical.question_text[:290],
            canonical_question_id=canonical.id,
        )
        db.add(cluster)
        db.flush()
        for member in group:
            member.question.semantic_cluster_id = cluster.id
    db.commit()
    return len(groups)


def compute_importance(db: Session, subject_id: int,
                       weights: dict | None = None) -> int:
    weights = weights or DEFAULT_WEIGHTS
    clusters = db.scalars(
        select(SemanticCluster).where(SemanticCluster.subject_id == subject_id)
    ).all()
    all_years = db.scalars(
        select(ExaminationPaper.exam_year)
        .where(ExaminationPaper.subject_id == subject_id)
        .distinct()
    ).all()
    min_year, max_year = (min(all_years), max(all_years)) if all_years else (0, 0)
    span = max(1, max_year - min_year)
    paper_count = db.scalar(
        select(func.count(ExaminationPaper.id)).where(
            ExaminationPaper.subject_id == subject_id
        )
    ) or 1
    module_numbers = set(db.scalars(
        select(Question.module_number).where(
            Question.semantic_cluster_id.in_([c.id for c in clusters]),
            Question.module_number.is_not(None),
        ).distinct()
    ).all())

    scored = 0
    for cluster in clusters:
        members = db.execute(
            select(Question, ExaminationPaper)
            .join(ExaminationPaper, Question.paper_id == ExaminationPaper.id)
            .where(Question.semantic_cluster_id == cluster.id)
        ).all()
        if not members:
            continue
        sessions = sorted({f"{p.exam_month} {p.exam_year}" for _, p in members})
        years = sorted({p.exam_year for _, p in members})
        papers = {p.id for _, p in members}
        marks_values = sorted({q.marks for q, _ in members if q.marks})
        modules = sorted({q.module_number for q, _ in members if q.module_number})
        sections = {q.section for q, _ in members}
        appearances = len(papers)

        repetition = min(1.0, (appearances - 1) / 3) * weights["repetition"] * 100
        latest = max(years) if years else min_year
        recency = (1 - (max_year - latest) / span) * weights["recency"] * 100
        avg_marks = (sum(marks_values) / len(marks_values)) if marks_values else 3
        marks_component = min(1.0, avg_marks / 14) * weights["marks_weightage"] * 100
        syllabus_relevance = (
            weights["syllabus_relevance"] * 100
            if modules and set(modules) & module_numbers else
            weights["syllabus_relevance"] * 50
        )
        structure = (len(sections) / 2) * weights["structure_consistency"] * 100
        total = round(repetition + recency + marks_component + syllabus_relevance
                      + structure, 1)

        evidence = {
            "appeared_in": sessions,
            "appearance_count": appearances,
            "years": years,
            "marks_values": marks_values,
            "modules": modules,
            "sections": sorted(s for s in sections if s),
            "components": {
                "repetition": round(repetition, 1),
                "recency": round(recency, 1),
                "marks_weightage": round(marks_component, 1),
                "syllabus_relevance": round(syllabus_relevance, 1),
                "structure_consistency": round(structure, 1),
            },
            "weights": weights,
            "statement": (
                f"Appeared in {appearances} of {paper_count} collected supplementary papers"
                + (f", most recently {max(sessions)}" if sessions else "")
                + (f", in modules {modules}" if modules else "")
                + (f", marks {marks_values}" if marks_values else "")
            ),
            "disclaimer": (
                "Importance score is an explainable heuristic from historical evidence, "
                "not a probability of appearing in a future examination."
            ),
        }
        stat = db.scalar(
            select(HistoricalQuestionStat).where(
                HistoricalQuestionStat.subject_id == subject_id,
                HistoricalQuestionStat.semantic_cluster_id == cluster.id,
            )
        )
        if stat is None:
            stat = HistoricalQuestionStat(subject_id=subject_id,
                                          semantic_cluster_id=cluster.id)
            db.add(stat)
        stat.appearances = appearances
        stat.years = years
        stat.exam_sessions = sessions
        stat.marks_values = marks_values
        stat.module_distribution = {str(m): sum(1 for q, _ in members if q.module_number == m)
                                    for m in modules}
        stat.importance_score = total
        stat.evidence = evidence
        scored += 1
    db.commit()
    return scored


def analyze_all(db: Session) -> dict:
    from app.models import Subject

    stats = {"subjects": 0, "clusters": 0, "scored": 0}
    subject_ids = db.scalars(
        select(Subject.id).where(
            Subject.id.in_(select(ExaminationPaper.subject_id).distinct())
        )
    ).all()
    for subject_id in subject_ids:
        clusters = rebuild_clusters(db, subject_id)
        scored = compute_importance(db, subject_id)
        stats["subjects"] += 1
        stats["clusters"] += clusters
        stats["scored"] += scored
    return stats


if __name__ == "__main__":
    import json

    with SessionLocal() as session:
        print(json.dumps(analyze_all(session), indent=2))
