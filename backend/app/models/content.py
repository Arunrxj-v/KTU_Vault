"""Content domain: documents, papers, questions, answers, analysis, predictions."""

from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    JSON,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base, utcnow


class SourceDocument(Base):
    __tablename__ = "source_documents"
    __table_args__ = (
        Index("ix_source_documents_checksum", "checksum_sha256"),
        Index("ix_source_documents_subject_type", "subject_id", "document_type"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    url: Mapped[str] = mapped_column(Text)
    source_organization: Mapped[str] = mapped_column(String(200))
    downloaded_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    file_path: Mapped[str] = mapped_column(Text)
    original_filename: Mapped[str | None] = mapped_column(String(300))
    mime_type: Mapped[str | None] = mapped_column(String(100))
    checksum_sha256: Mapped[str] = mapped_column(String(64), unique=True)
    size_bytes: Mapped[int | None] = mapped_column(Integer)
    page_count: Mapped[int | None] = mapped_column(Integer)

    scheme_id: Mapped[int | None] = mapped_column(ForeignKey("schemes.id", ondelete="SET NULL"))
    subject_id: Mapped[int | None] = mapped_column(ForeignKey("subjects.id", ondelete="SET NULL"))
    document_type: Mapped[str] = mapped_column(String(48))  # question_paper | syllabus | ...
    exam_year: Mapped[int | None] = mapped_column(Integer)
    exam_month: Mapped[str | None] = mapped_column(String(16))
    exam_type: Mapped[str | None] = mapped_column(String(24))  # Regular | Supplementary | Combined
    branch_applicability: Mapped[list | None] = mapped_column(JSON)

    verification_status: Mapped[str] = mapped_column(String(32), default="pending")
    usage_status: Mapped[str] = mapped_column(String(48), default="unknown")
    redistribution_status: Mapped[str] = mapped_column(String(48), default="unknown")
    notes: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class ExaminationPaper(Base):
    __tablename__ = "examination_papers"
    __table_args__ = (
        UniqueConstraint("subject_id", "exam_year", "exam_month", "exam_type"),
        Index("ix_exam_papers_subject_type", "subject_id", "exam_type"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    source_document_id: Mapped[int] = mapped_column(
        ForeignKey("source_documents.id", ondelete="RESTRICT")
    )
    exam_year: Mapped[int] = mapped_column(Integer)
    exam_month: Mapped[str] = mapped_column(String(16))
    exam_type: Mapped[str] = mapped_column(String(24))
    duration_minutes: Mapped[int | None] = mapped_column(Integer)
    max_marks: Mapped[int | None] = mapped_column(Integer)
    structure: Mapped[dict | None] = mapped_column(JSON)
    verification_status: Mapped[str] = mapped_column(String(32), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    questions: Mapped[list["Question"]] = relationship(
        back_populates="paper", cascade="all, delete-orphan"
    )


class Question(Base):
    __tablename__ = "questions"
    __table_args__ = (
        Index("ix_questions_paper", "paper_id"),
        Index("ix_questions_hash", "question_hash"),
        Index("ix_questions_cluster", "semantic_cluster_id"),
        Index("ix_questions_module", "module_number"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    paper_id: Mapped[int] = mapped_column(
        ForeignKey("examination_papers.id", ondelete="CASCADE")
    )
    section: Mapped[str | None] = mapped_column(String(64))  # Part A / Part B / Module 1
    question_number: Mapped[str] = mapped_column(String(16))
    subquestion: Mapped[str | None] = mapped_column(String(8))
    choice_group: Mapped[str | None] = mapped_column(String(16))  # e.g. "OR-14"
    question_text: Mapped[str] = mapped_column(Text)
    marks: Mapped[int | None] = mapped_column(Integer)
    module_number: Mapped[int | None] = mapped_column(Integer)
    topic: Mapped[str | None] = mapped_column(String(300))
    question_type: Mapped[str | None] = mapped_column(String(48))  # theory/numerical/diagram/program
    has_figure: Mapped[bool] = mapped_column(Boolean, default=False)
    source_page: Mapped[int | None] = mapped_column(Integer)
    verification_status: Mapped[str] = mapped_column(String(32), default="pending")
    review_flags: Mapped[list | None] = mapped_column(JSON)
    question_hash: Mapped[str] = mapped_column(String(64))
    semantic_cluster_id: Mapped[int | None] = mapped_column(
        ForeignKey("semantic_clusters.id", ondelete="SET NULL")
    )
    bbox: Mapped[dict | list | None] = mapped_column(JSON, nullable=True)
    ocr_confidence: Mapped[float | None] = mapped_column(Float, nullable=True)
    marks_source: Mapped[str | None] = mapped_column(String(24), nullable=True, default=None)
    extraction_version: Mapped[str | None] = mapped_column(String(32), nullable=True, default=None)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    paper: Mapped[ExaminationPaper] = relationship(back_populates="questions")
    figures: Mapped[list["QuestionFigure"]] = relationship(
        back_populates="question", cascade="all, delete-orphan"
    )
    answers: Mapped[list["Answer"]] = relationship(
        back_populates="question", cascade="all, delete-orphan"
    )
    topic_mappings: Mapped[list["QuestionTopic"]] = relationship(
        back_populates="question", cascade="all, delete-orphan"
    )


class QuestionFigure(Base):
    __tablename__ = "question_figures"

    id: Mapped[int] = mapped_column(primary_key=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"))
    file_path: Mapped[str] = mapped_column(Text)
    caption: Mapped[str | None] = mapped_column(Text)
    kind: Mapped[str] = mapped_column(String(32), default="image")  # image | svg | mermaid
    source_page: Mapped[int | None] = mapped_column(Integer)
    verification_status: Mapped[str] = mapped_column(String(32), default="pending")

    question: Mapped[Question] = relationship(back_populates="figures")


class QuestionTopic(Base):
    __tablename__ = "question_topics"
    __table_args__ = (UniqueConstraint("question_id", "topic_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"))
    topic_id: Mapped[int] = mapped_column(ForeignKey("topics.id", ondelete="CASCADE"))
    confidence: Mapped[float] = mapped_column(Float, default=1.0)

    question: Mapped[Question] = relationship(back_populates="topic_mappings")


class SemanticCluster(Base):
    __tablename__ = "semantic_clusters"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    label: Mapped[str] = mapped_column(String(300))
    canonical_question_id: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)


class Answer(Base):
    __tablename__ = "answers"
    __table_args__ = (Index("ix_answers_question", "question_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"))
    content_md: Mapped[str] = mapped_column(Text)
    provider: Mapped[str] = mapped_column(String(48))
    model: Mapped[str | None] = mapped_column(String(100))
    prompt_version: Mapped[str | None] = mapped_column(String(32))
    quality_status: Mapped[str] = mapped_column(String(48), default="ai_generated")
    review_status: Mapped[str] = mapped_column(String(32), default="not_reviewed")
    reviewed_by: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    verification_status: Mapped[str] = mapped_column(
        String(32), default="ai_generated_unverified",
        server_default="ai_generated_unverified",
    )
    verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    references: Mapped[list | None] = mapped_column(JSON)
    generation_ms: Mapped[int | None] = mapped_column(Integer)
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    question: Mapped[Question] = relationship(back_populates="answers")
    versions: Mapped[list["AnswerVersion"]] = relationship(
        back_populates="answer", cascade="all, delete-orphan"
    )


class AnswerVersion(Base):
    __tablename__ = "answer_versions"
    __table_args__ = (UniqueConstraint("answer_id", "version"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    answer_id: Mapped[int] = mapped_column(ForeignKey("answers.id", ondelete="CASCADE"))
    version: Mapped[int] = mapped_column(Integer)
    content_md: Mapped[str] = mapped_column(Text)
    change_note: Mapped[str | None] = mapped_column(String(300))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    answer: Mapped[Answer] = relationship(back_populates="versions")


class AnswerReference(Base):
    __tablename__ = "answer_references"

    id: Mapped[int] = mapped_column(primary_key=True)
    answer_id: Mapped[int] = mapped_column(ForeignKey("answers.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(300))
    url: Mapped[str | None] = mapped_column(Text)
    kind: Mapped[str] = mapped_column(String(32), default="syllabus")  # syllabus | textbook | key


class HistoricalQuestionStat(Base):
    __tablename__ = "historical_question_stats"
    __table_args__ = (UniqueConstraint("subject_id", "semantic_cluster_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    semantic_cluster_id: Mapped[int] = mapped_column(
        ForeignKey("semantic_clusters.id", ondelete="CASCADE")
    )
    appearances: Mapped[int] = mapped_column(Integer, default=0)
    years: Mapped[list | None] = mapped_column(JSON)
    exam_sessions: Mapped[list | None] = mapped_column(JSON)
    marks_values: Mapped[list | None] = mapped_column(JSON)
    module_distribution: Mapped[dict | None] = mapped_column(JSON)
    importance_score: Mapped[float] = mapped_column(Float, default=0.0)
    evidence: Mapped[dict | None] = mapped_column(JSON)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=utcnow, onupdate=utcnow
    )


class PredictedPaper(Base):
    __tablename__ = "predicted_papers"
    __table_args__ = (UniqueConstraint("subject_id", "set_label", "generation"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    set_label: Mapped[str] = mapped_column(String(16))  # A / B / C
    generation: Mapped[int] = mapped_column(Integer, default=1)
    model: Mapped[str | None] = mapped_column(String(100))
    generated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)
    disclaimer: Mapped[str] = mapped_column(Text)
    structure: Mapped[dict | None] = mapped_column(JSON)
    based_on_papers: Mapped[list | None] = mapped_column(JSON)

    questions: Mapped[list["PredictedQuestion"]] = relationship(
        back_populates="paper", cascade="all, delete-orphan"
    )


class PredictedQuestion(Base):
    __tablename__ = "predicted_questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    predicted_paper_id: Mapped[int] = mapped_column(
        ForeignKey("predicted_papers.id", ondelete="CASCADE")
    )
    question_text: Mapped[str] = mapped_column(Text)
    marks: Mapped[int | None] = mapped_column(Integer)
    module_number: Mapped[int | None] = mapped_column(Integer)
    topic: Mapped[str | None] = mapped_column(String(300))
    section: Mapped[str | None] = mapped_column(String(64))
    question_number: Mapped[str | None] = mapped_column(String(16))
    importance_score: Mapped[float | None] = mapped_column(Float)
    evidence: Mapped[dict | None] = mapped_column(JSON)
    reason: Mapped[str | None] = mapped_column(Text)
    related_question_ids: Mapped[list | None] = mapped_column(JSON)
    answer_id: Mapped[int | None] = mapped_column(ForeignKey("answers.id", ondelete="SET NULL"))

    paper: Mapped[PredictedPaper] = relationship(back_populates="questions")
