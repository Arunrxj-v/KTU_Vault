"""Catalog domain: schemes, branches, subjects, syllabi, modules, topics."""

from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base, utcnow


class Scheme(Base):
    __tablename__ = "schemes"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(16), unique=True)  # "2019"
    name: Mapped[str] = mapped_column(String(120))
    description: Mapped[str | None] = mapped_column(Text)
    official_name: Mapped[str | None] = mapped_column(String(200))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    source_url: Mapped[str | None] = mapped_column(Text)
    verification_status: Mapped[str] = mapped_column(String(32), default="verified")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    branches: Mapped[list["Branch"]] = relationship(
        secondary="scheme_branches", back_populates="schemes", lazy="selectin"
    )


class Branch(Base):
    __tablename__ = "branches"

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(16), unique=True)  # CS
    name: Mapped[str] = mapped_column(String(200))
    short_name: Mapped[str | None] = mapped_column(String(32))
    source_url: Mapped[str | None] = mapped_column(Text)
    verification_status: Mapped[str] = mapped_column(String(32), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    schemes: Mapped[list[Scheme]] = relationship(
        secondary="scheme_branches", back_populates="branches", lazy="selectin"
    )


class SchemeBranch(Base):
    __tablename__ = "scheme_branches"
    __table_args__ = (UniqueConstraint("scheme_id", "branch_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    scheme_id: Mapped[int] = mapped_column(ForeignKey("schemes.id", ondelete="CASCADE"))
    branch_id: Mapped[int] = mapped_column(ForeignKey("branches.id", ondelete="CASCADE"))


class Semester(Base):
    __tablename__ = "semesters"

    id: Mapped[int] = mapped_column(primary_key=True)
    number: Mapped[int] = mapped_column(Integer, unique=True)


class Subject(Base):
    """Scheme-aware subject identity. Same code under two schemes = two rows."""

    __tablename__ = "subjects"
    __table_args__ = (
        UniqueConstraint("scheme_id", "code", name="uq_subject_scheme_code"),
        Index("ix_subjects_name", "name"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    scheme_id: Mapped[int] = mapped_column(ForeignKey("schemes.id", ondelete="CASCADE"))
    code: Mapped[str] = mapped_column(String(24))
    name: Mapped[str] = mapped_column(String(250))
    credits: Mapped[int | None] = mapped_column(Integer)
    category: Mapped[str | None] = mapped_column(String(32))  # PCC, PEC, MNC ...
    subject_type: Mapped[str | None] = mapped_column(String(32))  # theory / lab / project
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    scheme: Mapped[Scheme] = relationship(lazy="joined")
    curriculum_mappings: Mapped[list["CurriculumMapping"]] = relationship(
        back_populates="subject", cascade="all, delete-orphan"
    )
    syllabi: Mapped[list["Syllabus"]] = relationship(
        back_populates="subject", cascade="all, delete-orphan"
    )


class CurriculumMapping(Base):
    __tablename__ = "curriculum_mappings"
    __table_args__ = (
        UniqueConstraint("subject_id", "branch_id", "semester_id"),
        Index("ix_curriculum_branch_sem", "branch_id", "semester_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    branch_id: Mapped[int] = mapped_column(ForeignKey("branches.id", ondelete="CASCADE"))
    semester_id: Mapped[int] = mapped_column(ForeignKey("semesters.id", ondelete="CASCADE"))
    slot: Mapped[str | None] = mapped_column(String(8))

    subject: Mapped[Subject] = relationship(back_populates="curriculum_mappings")


class Syllabus(Base):
    __tablename__ = "syllabi"

    id: Mapped[int] = mapped_column(primary_key=True)
    subject_id: Mapped[int] = mapped_column(ForeignKey("subjects.id", ondelete="CASCADE"))
    source_document_id: Mapped[int | None] = mapped_column(
        ForeignKey("source_documents.id", ondelete="SET NULL")
    )
    official_url: Mapped[str | None] = mapped_column(Text)
    credits: Mapped[int | None] = mapped_column(Integer)
    course_objectives: Mapped[str | None] = mapped_column(Text)
    course_outcomes: Mapped[str | None] = mapped_column(Text)
    prerequisites: Mapped[str | None] = mapped_column(Text)
    assessment_pattern: Mapped[str | None] = mapped_column(Text)
    exam_pattern: Mapped[str | None] = mapped_column(Text)
    textbooks: Mapped[str | None] = mapped_column(Text)
    reference_books: Mapped[str | None] = mapped_column(Text)
    version: Mapped[str] = mapped_column(String(32), default="official-1")
    verification_status: Mapped[str] = mapped_column(String(32), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utcnow)

    subject: Mapped[Subject] = relationship(back_populates="syllabi")
    modules: Mapped[list["Module"]] = relationship(
        back_populates="syllabus", cascade="all, delete-orphan", order_by="Module.number"
    )


class Module(Base):
    __tablename__ = "modules"
    __table_args__ = (UniqueConstraint("syllabus_id", "number"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    syllabus_id: Mapped[int] = mapped_column(ForeignKey("syllabi.id", ondelete="CASCADE"))
    number: Mapped[int] = mapped_column(Integer)
    title: Mapped[str | None] = mapped_column(String(300))
    content: Mapped[str] = mapped_column(Text)
    hours: Mapped[int | None] = mapped_column(Integer)

    syllabus: Mapped[Syllabus] = relationship(back_populates="modules")
    topics: Mapped[list["Topic"]] = relationship(
        back_populates="module", cascade="all, delete-orphan"
    )


class Topic(Base):
    __tablename__ = "topics"
    __table_args__ = (UniqueConstraint("module_id", "slug"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    module_id: Mapped[int] = mapped_column(ForeignKey("modules.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(300))
    slug: Mapped[str] = mapped_column(String(300))

    module: Mapped[Module] = relationship(back_populates="topics")
