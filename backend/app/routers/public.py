"""Anonymous academic pages and administrator publication diagnostics."""

import re
from collections import Counter

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.config import get_settings
from app.db import get_db
from app.models.catalog import Scheme, Subject, Syllabus, Module, Topic
from app.models.content import ExaminationPaper, Question, SourceDocument
from app.models.users import AdminAuditLog, User
from app.security import require_admin
from app.services import publication as pub

router = APIRouter(tags=["public academic catalog"])


def subject_for(db, ident):
    return db.scalar(pub.eligible_subjects().where(Subject.id == ident))


@router.get("/public/home")
def home(db: Session = Depends(get_db)):
    directories, subjects, _ = pub.catalog(db)
    return {
        "links": directories.get("/ktu", {}).get("links", []),
        "subjects": len(subjects),
        "papers": db.scalar(select(func.count()).select_from(pub.eligible_papers().where(
            ExaminationPaper.subject_id.in_([s.id for s in subjects])).subquery())),
        "branches": len({path for path in directories if path.count("/") == 3}),
        "semesters": len({path.rsplit("/", 1)[-1] for path in directories if path.count("/") == 4}),
    }


@router.get("/public/search")
def search(q: str = Query("", max_length=120), offset: int = Query(0, ge=0, le=10000),
           db: Session = Depends(get_db)):
    _, subjects, locations = pub.catalog(db)
    words = re.findall(r"[\w]+", q.casefold())[:12]
    results = []
    academic = {}
    ids = [s.id for s in subjects]
    if words and ids:
        for subject_id, year, month, kind in db.execute(select(
            ExaminationPaper.subject_id, ExaminationPaper.exam_year, ExaminationPaper.exam_month,
            ExaminationPaper.exam_type).where(ExaminationPaper.subject_id.in_(ids),
                                              ExaminationPaper.id.in_(pub.eligible_papers()))):
            academic.setdefault(subject_id, []).extend((str(year), month, kind))
        for subject_id, topic in db.execute(select(Syllabus.subject_id, Topic.name).join(Module, Topic.module_id == Module.id)
                .join(Syllabus, Module.syllabus_id == Syllabus.id).where(Syllabus.subject_id.in_(ids),
                    Syllabus.id.in_(pub.eligible_syllabi()))):
            academic.setdefault(subject_id, []).append(topic)
    for subject in subjects:
        corpus = [subject.code, subject.name, subject.scheme.code, "KTU", "semester", "scheme"]
        for _, code, name, semester in locations[subject.id]:
            corpus.extend((code, name, str(semester), f"s{semester}"))
        corpus.extend(academic.get(subject.id, []))
        haystack = " ".join(corpus).casefold()
        if all(word in haystack for word in words):
            results.append(pub.subject_link(subject))
    if not results and words:
        settings = get_settings()
        if not (settings.is_production or settings.restrict_legacy_content):
            # During controlled-launch/development the study catalog is still
            # available without publication approval. Keep search useful in
            # that mode by pointing at the existing subject pages.
            for subject_id, code, name, scheme_code in db.execute(
                select(Subject.id, Subject.code, Subject.name, Scheme.code)
                .join(Scheme, Scheme.id == Subject.scheme_id)
                .where(Subject.is_active.is_(True), Scheme.is_active.is_(True))
                .order_by(Scheme.code, Subject.code)
            ):
                haystack = f"{code} {name} {scheme_code} KTU semester scheme".casefold()
                if all(word in haystack for word in words):
                    results.append({
                        "title": f"{code} · {name}",
                        "path": f"/subjects/{subject_id}",
                        "description": f"{scheme_code} scheme subject",
                    })
    return {"items": results[offset:offset + 24], "total": len(results)}


@router.get("/public/page")
def public_page(path: str = Query(..., max_length=450), db: Session = Depends(get_db)):
    parts = path.strip("/").split("/")
    subject_match = re.fullmatch(r"[a-z0-9-]+-(\d{1,9})", parts[2]) if len(parts) >= 3 else None
    if subject_match:
        subject = subject_for(db, int(subject_match[1]))
        if subject is not None:
            base = pub.subject_path(subject)
            pages = pub.subject_pages(db, subject)
            suffix = "/" + "/".join(parts[3:]) if len(parts) > 3 else ""
            actual = base + suffix
            if actual in pages and parts[1] == base.split("/")[2]:
                return pages[actual]
            if len(parts) == 5 and parts[3] in {"papers", "questions", "topics"} and parts[1] == base.split("/")[2]:
                ident = re.search(r"-(\d{1,9})$", parts[4])
                if ident:
                    for page_path, item in pages.items():
                        if page_path.startswith(f"{base}/{parts[3]}/") and page_path.endswith(f"-{ident[1]}"):
                            return item
    directories, _, _ = pub.catalog(db)
    if path in directories:
        return directories[path]
    raise HTTPException(404, "Academic resource not found")


@router.get("/public/sitemap")
def sitemap(response: Response, subject_id: int | None = Query(None, ge=1), db: Session = Depends(get_db)):
    response.headers["Cache-Control"] = "public, max-age=60"
    if subject_id is not None:
        subject = subject_for(db, subject_id)
        if subject is None:
            raise HTTPException(404)
        return {"paths": sorted(pub.subject_pages(db, subject))}
    directories, subjects, _ = pub.catalog(db)
    return {"paths": sorted(directories), "subjects": [s.id for s in subjects]}


@router.get("/admin/seo", dependencies=[Depends(require_admin)])
def seo_admin(subject_id: int | None = Query(None, ge=1), db: Session = Depends(get_db)):
    directories, subjects, locations = pub.catalog(db)
    eligible = set(db.scalars(pub.eligible_papers()))
    paper_counts = Counter()
    for paper_id, paper_state, doc_state, usage in db.execute(
        select(ExaminationPaper.id, ExaminationPaper.verification_status,
               SourceDocument.verification_status, SourceDocument.usage_status)
        .join(SourceDocument, ExaminationPaper.source_document_id == SourceDocument.id)
    ):
        reason = ("eligible" if paper_id in eligible else
                  "distribution approval missing" if usage != pub.PUBLIC_APPROVAL else
                  "paper or source verification pending" if paper_state != "verified" or doc_state not in pub.VERIFIED_SOURCES else
                  "provenance, exam metadata, or question integrity")
        paper_counts[reason] += 1
    latest = db.scalars(select(AdminAuditLog).where(AdminAuditLog.action == "publication.rights")
                       .order_by(AdminAuditLog.id.desc()).limit(20))
    history = [{"document_id": row.entity_id, "at": row.created_at,
                "decision": (row.details or {}).get("decision")} for row in latest]
    subject_report = None
    if subject_id:
        subject = subject_for(db, subject_id)
        if subject:
            pages = pub.subject_pages(db, subject)
            references = {item["path"] for directory in directories.values()
                          for item in directory.get("links", [])}
            broken = []
            for url, page in pages.items():
                links = page.get("links", []) + [link for block in page.get("blocks", [])
                                               for link in block.get("links", [])]
                references.update(link["path"] for link in links)
                broken.extend(link["path"] for link in links if link["path"] not in pages and link["path"] not in directories)
            subject_report = {
                "pages": len(pages), "canonical_urls": len(set(pages)),
                "missing_metadata": sum(not (p["title"] and p["description"]) for p in pages.values()),
                "duplicate_titles": len(pages) - len({p["title"] for p in pages.values()}),
                "orphaned_paths": sorted(pages.keys() - references),
                "broken_links": sorted(set(broken)),
            }
    return {"history": history, "subject_report": subject_report, "directory_pages": len(directories), "eligible_subjects": len(subjects),
            "paper_states": paper_counts,
            "schemes": Counter(s.scheme.code for s in subjects),
            "branches": Counter(name for rows in locations.values() for name in {row[2] for row in rows})}


class RightsDecision(BaseModel):
    publish: bool
    redistribution: bool = False
    evidence: str = Field(min_length=12, max_length=1200)


@router.put("/admin/seo/documents/{document_id}/rights")
def set_rights(document_id: int, decision: RightsDecision, admin: User = Depends(require_admin),
               db: Session = Depends(get_db)):
    document = db.scalar(select(SourceDocument).where(SourceDocument.id == document_id).with_for_update())
    if document is None or document.document_type not in {"question_paper", "syllabus", "module_notes"}:
        raise HTTPException(404, "Academic source not found")
    if decision.publish and document.verification_status not in pub.VERIFIED_SOURCES:
        raise HTTPException(409, "Source verification is required before distribution approval")
    if len(decision.evidence.strip()) < 12:
        raise HTTPException(422, "Record the evidence for the rights decision")
    states = (pub.PUBLIC_APPROVAL if decision.publish else "public_withdrawn",
              "approved" if decision.publish and decision.redistribution else "unknown")
    if (document.usage_status, document.redistribution_status) != states:
        document.usage_status, document.redistribution_status = states
        db.add(AdminAuditLog(admin_user_id=admin.id, action="publication.rights",
                             entity_type="source_document", entity_id=document.id,
                             details={"decision": states[0], "redistribution": states[1],
                                      "evidence": decision.evidence.strip()}))
        db.commit()
    return {"document_id": document.id, "distribution": states[0], "redistribution": states[1]}
