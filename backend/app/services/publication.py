"""Read-only publication projection over the academic catalog."""

import re
import unicodedata
from collections import Counter, defaultdict
from urllib.parse import urlsplit

from sqlalchemy import and_, exists, func, or_, select
from sqlalchemy.orm import selectinload

from app.models.catalog import Branch, CurriculumMapping, Module, Scheme, Semester, Subject, Syllabus
from app.models.content import Answer, ExaminationPaper, Question, QuestionTopic, SourceDocument

UNIVERSITY = "APJ Abdul Kalam Technological University"
PUBLIC_APPROVAL = "public_approved"
VERIFIED_SOURCES = ("verified", "verified_mirror")
MONTHS = "january february march april may june july august september october november december".split()


def slug(value):
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")[:100].rstrip("-") or "resource"


def subject_path(subject):
    return f"/ktu/{slug(subject.scheme.code)}/{slug(subject.code + ' ' + subject.name)}-{subject.id}"


def link(title, path, description=None):
    return dict(title=title, path=path, description=description)


def page(title, path, description, parents=(), **content):
    return {**link(title, path, description), "breadcrumbs": [*parents, link(title, path)], **content}


def public_url(value):
    """Only explicitly reviewed, external HTTPS source URLs are linked."""
    try:
        url = urlsplit(value)
        if url.scheme == "https" and url.hostname and not url.username and not url.password and not url.query:
            if re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", url.hostname) and not url.hostname[-1].isdigit():
                return value
    except (TypeError, ValueError):
        pass
    return None


def approved(document_type):
    return and_(
        SourceDocument.document_type == document_type,
        SourceDocument.verification_status.in_(VERIFIED_SOURCES),
        SourceDocument.usage_status == PUBLIC_APPROVAL,
        func.length(func.trim(SourceDocument.source_organization)) > 0,
        func.length(SourceDocument.checksum_sha256) == 64,
    )


def invalid_question():
    return or_(
        Question.verification_status != "verified",
        Question.marks.is_(None), Question.marks <= 0,
        Question.source_page.is_(None), Question.source_page < 1,
        Question.has_figure.is_(True),  # Until figures have their own public review and delivery.
        func.length(func.trim(Question.question_text)) < 8,
        func.length(func.trim(Question.question_number)) == 0,
        and_(Question.review_flags.is_not(None), func.cast(Question.review_flags, SourceDocument.url.type).notin_(("[]", "null"))),
    )


def eligible_papers():
    duplicate_numbers = (
        select(Question.paper_id).where(Question.paper_id == ExaminationPaper.id)
        .group_by(Question.paper_id, Question.question_number, func.coalesce(Question.subquestion, ""))
        .having(func.count() > 1).correlate(ExaminationPaper)
    )
    return (
        select(ExaminationPaper.id).join(SourceDocument, ExaminationPaper.source_document_id == SourceDocument.id)
        .where(
            approved("question_paper"),
            SourceDocument.subject_id == ExaminationPaper.subject_id,
            ExaminationPaper.verification_status == "verified",
            ExaminationPaper.exam_year.between(1950, 2100),
            func.lower(func.trim(ExaminationPaper.exam_month)).in_(MONTHS + [m[:3] for m in MONTHS]),
            exists(select(Question.id).where(Question.paper_id == ExaminationPaper.id)),
            ~exists(select(Question.id).where(Question.paper_id == ExaminationPaper.id, invalid_question())),
            ~exists(duplicate_numbers),
        )
    )


def eligible_syllabi():
    return select(Syllabus.id).join(SourceDocument, Syllabus.source_document_id == SourceDocument.id).where(
        approved("syllabus"), SourceDocument.subject_id == Syllabus.subject_id,
        Syllabus.verification_status == "verified",
        exists(select(Module.id).where(Module.syllabus_id == Syllabus.id, func.length(func.trim(Module.content)) > 0)),
    )


def eligible_notes():
    return select(SourceDocument.id).where(
        approved("module_notes"), SourceDocument.redistribution_status == "approved",
        SourceDocument.url.like("https://%"), ~SourceDocument.url.contains("?"),
        ~SourceDocument.url.contains("@"),
    )


def eligible_subjects():
    return select(Subject).join(Scheme).where(
        Subject.is_active.is_(True), Scheme.is_active.is_(True),
        or_(
            exists(select(ExaminationPaper.id).where(
                ExaminationPaper.subject_id == Subject.id, ExaminationPaper.id.in_(eligible_papers()))),
            exists(select(Syllabus.id).where(Syllabus.subject_id == Subject.id, Syllabus.id.in_(eligible_syllabi()))),
            exists(select(SourceDocument.id).where(
                SourceDocument.subject_id == Subject.id, SourceDocument.id.in_(eligible_notes()))),
        ),
    )


def mappings(db, subject_ids):
    if not subject_ids:
        return []
    return db.execute(
        select(CurriculumMapping.subject_id, Branch.id, Branch.code, Branch.name, Semester.number)
        .join(Branch, CurriculumMapping.branch_id == Branch.id)
        .join(Semester, CurriculumMapping.semester_id == Semester.id)
        .where(CurriculumMapping.subject_id.in_(subject_ids))
        .order_by(Branch.code, Semester.number)
    ).all()


def subject_link(subject):
    return link(f"{subject.code} · {subject.name}", subject_path(subject))


def catalog(db):
    subjects = db.scalars(eligible_subjects().order_by(Scheme.code, Subject.code)).all()
    root = link("KTU", "/ktu")
    pages = {}
    sections = defaultdict(dict)
    parents = {"/ktu": ()}
    titles = {"/ktu": UNIVERSITY}
    locations = defaultdict(list)
    for subject_id, branch_id, code, name, semester in mappings(db, [s.id for s in subjects]):
        locations[subject_id].append((branch_id, code, name, semester))
    for subject in subjects:
        scheme = subject.scheme
        path = f"/ktu/{slug(scheme.code)}"
        scheme_link = link(f"{scheme.code} Scheme", path)
        sections["/ktu"][path] = scheme_link
        parents[path], titles[path] = (root,), scheme_link["title"]
        resource = subject_link(subject)
        sections[path][resource["path"]] = resource
        for branch_id, code, name, semester in locations[subject.id]:
            branch_path = f"{path}/{slug(code)}-{branch_id}"
            semester_path = f"{branch_path}/s{semester}"
            branch = link(name, branch_path)
            term = link(f"Semester {semester} · {name}", semester_path)
            sections[path][branch_path] = branch
            sections[branch_path][semester_path] = term
            sections[semester_path][resource["path"]] = resource
            parents[branch_path], titles[branch_path] = (root, scheme_link), name
            parents[semester_path], titles[semester_path] = (root, scheme_link, branch), term["title"]
    for path, entries in sections.items():
        if entries:
            pages[path] = page(titles[path], path, f"Browse approved KTU academic resources for {titles[path]}.",
                               parents[path], links=list(entries.values()))
    return pages, subjects, locations


def published_answers(db, question_ids):
    rows = db.scalars(select(Answer).where(
        Answer.question_id.in_(question_ids), Answer.verification_status == "human_verified",
        Answer.review_status == "approved", Answer.verified_at.is_not(None),
        func.length(func.trim(Answer.content_md)) >= 40,
    ).order_by(Answer.verified_at.desc(), Answer.id.desc()))
    answers = {}
    for answer in rows:
        answers.setdefault(answer.question_id, answer.content_md)
    return answers


def subject_pages(db, subject):
    base = subject_link(subject)
    path = base["path"]
    parents = (link("KTU", "/ktu"), link(f"{subject.scheme.code} Scheme", path.rsplit("/", 1)[0]))
    pages = {}
    children = []
    lineage = (*parents, base)

    def add(title, key, description, breadcrumbs=lineage, **content):
        url = f"{path}/{key}"
        pages[url] = page(title, url, description, breadcrumbs, **content)
        return link(title, url)

    papers = db.scalars(select(ExaminationPaper).where(
        ExaminationPaper.subject_id == subject.id, ExaminationPaper.id.in_(eligible_papers()),
    ).options(selectinload(ExaminationPaper.questions)).order_by(
        ExaminationPaper.exam_year.desc(), ExaminationPaper.id.desc(),
    )).all()
    docs = {d.id: d for d in db.scalars(select(SourceDocument).where(
        SourceDocument.id.in_([p.source_document_id for p in papers] if papers else [])))}
    questions = [q for paper in papers for q in paper.questions]
    answers = published_answers(db, [q.id for q in questions]) if questions else {}
    groups = defaultdict(list)
    for paper in papers:
        for question in paper.questions:
            key = re.sub(r"\s+", " ", question.question_text.strip())
            groups[key].append((paper, question))
    paper_links = {}
    for paper in papers:
        month = next(m for m in MONTHS if m.startswith(paper.exam_month.strip().lower()))
        title = f"{subject.code} {month.title()} {paper.exam_year} · {paper.exam_type}"
        key = f"papers/{month}-{paper.exam_year}-{slug(paper.exam_type)}-{paper.id}"
        paper_links[paper.id] = link(title, f"{path}/{key}")
    concept_links = {}
    repeats = []
    verified_videos = {}
    if questions:
        from app.routers.notes import VERIFIED_VIDEOS, _video_store
        store = _video_store(VERIFIED_VIDEOS)
        for question in questions:
            entry = store.get(str(question.id))
            if not isinstance(entry, dict) or entry.get("status") != "verified":
                continue
            video = entry.get("video")
            if not isinstance(video, dict):
                continue
            url, title = video.get("url"), video.get("title")
            if isinstance(url, str) and isinstance(title, str) and re.fullmatch(
                r"https://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)[A-Za-z0-9_-]{11}", url
            ):
                verified_videos[question.id] = dict(title=title[:180], url=url)
    for text, entries in groups.items():
        solved = [(p, q) for p, q in entries if q.id in answers]
        occurrences = list({p.id: paper_links[p.id] for p, _ in entries}.values())
        concept = None
        if solved:
            paper, question = min(solved, key=lambda pair: pair[1].id)
            title = f"{text[:105]}{'…' if len(text) > 105 else ''}"
            concept = add(title, f"questions/{slug(text[:85])}-{min(q.id for _, q in entries)}",
                          f"Verified {subject.code} exam answer and paper occurrences.",
                          blocks=[dict(title="Question", text=text, marks=question.marks),
                                  dict(title="Verified answer", markdown=answers[question.id])],
                          links=occurrences, videos=[verified_videos[q.id] for _, q in entries if q.id in verified_videos][:3])
            for _, occurrence in entries:
                concept_links[occurrence.id] = concept
        if len(occurrences) > 1:
            repeats.append(dict(title=f"{len(occurrences)} papers", text=text,
                                links=[concept] if concept else occurrences))
    if verified_videos:
        videos = list({video["url"]: video for video in verified_videos.values()}.values())
        children.append(add(f"{subject.code} video lectures", "video-lectures",
                            "Verified educational videos matched to approved exam questions.",
                            videos=videos[:100]))
    if repeats:
        children.append(add(f"{subject.code} repeated questions", "repeated-questions",
                            "Exact question wording found in multiple approved exam papers.",
                            blocks=repeats))
    if papers:
        children.append(add(f"{subject.code} previous-year question papers", "question-papers",
                            f"Browse approved {subject.name} examination papers.", links=list(paper_links.values())))
        for paper in papers:
            doc = docs[paper.source_document_id]
            info = paper_links[paper.id]
            blocks = []
            for q in sorted(paper.questions, key=lambda q: (q.source_page, q.id)):
                title = " · ".join(filter(None, [q.section, f"Question {q.question_number}{q.subquestion or ''}"]))
                blocks.append(dict(title=title, text=q.question_text, marks=q.marks,
                                   markdown=answers.get(q.id), videos=[verified_videos[q.id]] if q.id in verified_videos else [], links=[concept_links[q.id]] if q.id in concept_links else []))
            source = public_url(doc.url) if doc.redistribution_status == "approved" else None
            pages[info["path"]] = page(
                info["title"], info["path"], f"{len(blocks)} verified questions for {subject.name}.",
                (*lineage, children[-1]), blocks=blocks, source=doc.source_organization, source_url=source)
        year_counts = Counter(str(p.exam_year) for p in papers)
        module_marks = Counter()
        for q in questions:
            if q.module_number:
                module_marks[q.module_number] += q.marks
        children.append(add(f"{subject.code} exam preparation", "exam-preparation",
                            "Historical coverage from approved examination papers.",
                            blocks=[dict(title="Papers by year", text=" · ".join(f"{y}: {n}" for y, n in sorted(year_counts.items()))),
                                    *([dict(title="Marks by module", text=" · ".join(f"Module {m}: {n}" for m, n in sorted(module_marks.items())))] if module_marks else []),
                                    dict(title="How to use this history", text="Compare paper structure, practise by marks, and check the official syllabus. Historical frequency cannot predict future questions.")],
                            links=list(paper_links.values())))
    syllabus = db.scalar(select(Syllabus).where(
        Syllabus.subject_id == subject.id, Syllabus.id.in_(eligible_syllabi()),
    ).options(selectinload(Syllabus.modules).selectinload(Module.topics)).order_by(Syllabus.id.desc()).limit(1))
    if syllabus:
        syllabus_source = db.get(SourceDocument, syllabus.source_document_id)
        by_topic = defaultdict(dict)
        if questions:
            for topic_id, question_id in db.execute(select(QuestionTopic.topic_id, QuestionTopic.question_id)
                    .where(QuestionTopic.question_id.in_([q.id for q in questions]), QuestionTopic.confidence == 1.0)):
                if question_id in concept_links:
                    concept = concept_links[question_id]
                    by_topic[topic_id][concept["path"]] = concept
        module_links = []
        for module in syllabus.modules:
            if not module.content.strip():
                continue
            title = f"{subject.code} Module {module.number}" + (f" · {module.title}" if module.title else "")
            related = {concept_links[q.id]["path"]: concept_links[q.id] for q in questions
                       if q.module_number == module.number and q.id in concept_links}
            module_link = add(title, f"module-{module.number}", f"Approved syllabus for {subject.name}, Module {module.number}.",
                              blocks=[dict(title="Syllabus", text=module.content)],
                              links=list(related.values()), source=syllabus_source.source_organization)
            module_links.append(module_link)
            children.append(module_link)
            for topic in module.topics:
                concepts = list(by_topic[topic.id].values())
                if not concepts:
                    continue
                linked_paths = {concept["path"] for concept in concepts}
                history = Counter(p.exam_year for p in papers if any(
                    concept_links.get(q.id, {}).get("path") in linked_paths for q in p.questions))
                topic_link = add(f"{topic.name} · {subject.code}", f"topics/{slug(topic.name)}-{topic.id}",
                                 f"Verified KTU questions on {topic.name} in {subject.name}.",
                                 breadcrumbs=(*lineage, module_link), links=concepts,
                                 blocks=[dict(title="Published paper occurrences by year",
                                              text=" · ".join(f"{year}: {count}" for year, count in sorted(history.items())))])
                for concept in concepts:
                    pages[concept["path"]].setdefault("links", []).append(topic_link)
                pages[module_link["path"]]["links"].append(topic_link)
        for module_link in module_links:
            pages[module_link["path"]]["links"].extend(other for other in module_links if other != module_link)
    notes = []
    for document in db.scalars(select(SourceDocument).where(
        SourceDocument.subject_id == subject.id, SourceDocument.id.in_(eligible_notes()),
    ).order_by(SourceDocument.id)):
        url = public_url(document.url)
        if not url:
            continue
        notes.append(add(document.original_filename or f"{subject.code} notes", f"notes/{document.id}",
                         f"Approved notes for {subject.name} from {document.source_organization}.",
                         source=document.source_organization, source_url=url))
    if notes:
        children.append(add(f"{subject.code} notes", "notes", f"Approved notes for {subject.name}.", links=notes))
    if children:
        related = []
        scheme_url = base["path"].rsplit("/", 1)[0]
        for _, branch_id, code, name, semester in mappings(db, [subject.id]):
            related.append(link(f"{name} · Semester {semester}",
                                f"{scheme_url}/{slug(code)}-{branch_id}/s{semester}"))
        pages[path] = page(base["title"], path, f"Approved {subject.name} resources for the KTU {subject.scheme.code} scheme.",
                           parents, links=[*children, *related], facts=[f"{len(papers)} approved papers",
                                                          f"{len(answers)} verified answers"])
    return pages
