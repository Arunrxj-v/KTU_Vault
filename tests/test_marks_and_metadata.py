"""Phase 1.5 + 1.6 tests: marks validation and metadata normalization.

Synthetic / isolated inputs drive behaviour assertions; live-DB checks are
strictly read-only (SELECT only) and assert that known production anomalies are
detected without modifying any rows.
"""

import sys
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for p in (PROJECT_ROOT, PROJECT_ROOT / "backend"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from app.config import get_settings  # noqa: E402
from app.models import ContentReviewJob  # noqa: E402
from ingestion.marks_validation import (  # noqa: E402
    extract_mark_tokens,
    parse_section_instructions,
    validate_paper_marks,
    validate_parsed_paper,
    validate_question_marks,
    validate_subquestion_group,
)
from ingestion.metadata_normalization import (  # noqa: E402
    detect_duplicate_papers,
    extract_year_hint,
    normalize_exam_month,
    normalize_exam_year,
    is_valid_subject_code,
    normalize_subject_code,
    normalize_subject_name,
    paper_key,
    review_reasons_for_paper,
    validate_paper_scheme_year,
    validate_semester_scheme_associations,
)


@pytest.fixture(scope="module")
def live_conn():
    """Read-only connection to the production DB; skip if unavailable."""
    try:
        engine = create_engine(get_settings().database_url)
        conn = engine.connect()
        conn.execute(text("SELECT 1")).scalar()
    except Exception:
        pytest.skip("production database unavailable")
    yield conn
    conn.close()
    engine.dispose()


def _cst402_like_paper(*, part_b_instruction=14, include_alternatives=True):
    """Synthetic KTU 2019 100-mark paper equivalent to CST402 May 2024."""
    questions = []
    for n in range(1, 11):
        questions.append({
            "id": f"A{n}", "section": "Part A", "question_number": str(n),
            "subquestion": None, "text": f"Part A question {n} (3)", "marks": 3,
        })
    # Modules I..V: each has an OR pair of full questions with two subquestions.
    for module in range(1, 6):
        q_a = 10 + 2 * module - 1
        q_b = q_a + 1
        questions.extend([
            {"id": f"B{q_a}a", "section": "Part B", "question_number": str(q_a),
             "subquestion": "a", "module_number": module, "text": "Explain (7)", "marks": 7},
            {"id": f"B{q_a}b", "section": "Part B", "question_number": str(q_a),
             "subquestion": "b", "module_number": module, "text": "Discuss (7)", "marks": 7},
        ])
        if include_alternatives:
            questions.extend([
                {"id": f"B{q_b}a", "section": "Part B", "question_number": str(q_b),
                 "subquestion": "a", "module_number": module, "text": "Compare (8)", "marks": 8},
                {"id": f"B{q_b}b", "section": "Part B", "question_number": str(q_b),
                 "subquestion": "b", "module_number": module, "text": "Describe (6)", "marks": 6},
            ])
    return questions, {
        "max_marks": 100,
        "part_a_declared_marks": 3,
        "part_b_declared_marks": part_b_instruction,
    }


# ---------------------------------------------------------------------------
# Phase 1.5 — marks validation
# ---------------------------------------------------------------------------

def test_extract_mark_tokens_and_section_instructions():
    assert extract_mark_tokens("Explain (7) and (3) marks") == [7, 3]
    assert extract_mark_tokens("Exam May 2024 (a) (b)") == []
    header = (
        "Course Code: CST402\nMax. Marks: 100\nPART A\n"
        "Answer all questions, each carries 3 marks.\n"
        "PART B\nAnswer any one full question from each module, each carries 11 marks."
    )
    parsed = parse_section_instructions(header)
    assert parsed["part_instructions"] == {"Part A": 3, "Part B": 11}
    assert parsed["max_marks"] == 100


def test_extracted_token_sets_marks_source():
    q = {"id": 1, "section": "Part B", "question_number": "14", "subquestion": "a",
         "text": "Explain logical clocks (8)", "marks": None, "marks_source": None}
    res = validate_question_marks(q)
    assert res.marks == 8
    assert res.marks_source == "extracted"
    assert res.needs_review is False
    assert res.review_reasons == []


def test_section_instruction_inference_is_flagged():
    q = {"id": 2, "section": "Part A", "question_number": "1",
         "text": "Define vector time.", "marks": None}
    res = validate_question_marks(q, section_instruction=3)
    assert res.marks == 3
    assert res.marks_source == "inferred"
    assert any(i.code == "marks_inferred_from_instructions" for i in res.issues)
    assert res.needs_review is True


def test_conflicting_or_ambiguous_tokens_never_fabricate_marks():
    conflict = {"id": 3, "section": "Part A", "question_number": "1",
                "text": "Define protocol (7)", "marks": 3, "marks_source": "inferred"}
    res = validate_question_marks(conflict, section_instruction=3)
    assert res.marks is None
    assert res.marks_source is None
    assert any(i.code == "marks_token_conflict" for i in res.issues)
    assert "marks_token_conflict" in res.review_reasons[0]

    ambiguous = {"id": 4, "section": "Part B", "question_number": "11",
                 "text": "Explain (7) and compare (8)", "marks": None}
    res2 = validate_question_marks(ambiguous)
    assert res2.marks is None
    assert res2.marks_source is None
    assert any(i.code == "marks_ambiguous_tokens" for i in res2.issues)


def test_subquestion_marks_inference_and_instruction_conflict():
    a = {"section": "Part B", "question_number": "11", "subquestion": "a",
         "text": "Explain (7)", "marks": 7}
    b_missing = {"section": "Part B", "question_number": "11", "subquestion": "b",
                 "text": "Discuss", "marks": None}
    res = validate_subquestion_group([a, b_missing], expected_total=14)
    assert res[0].marks == 7 and res[0].marks_source == "extracted"
    assert res[1].marks == 7 and res[1].marks_source == "inferred"
    assert any(i.code == "marks_inferred_from_subquestion_total" for i in res[1].issues)

    b_seven = {"section": "Part B", "question_number": "11", "subquestion": "b",
               "text": "Discuss (7)", "marks": 7}
    conflict = validate_subquestion_group([a, b_seven], expected_total=11)
    assert all(r.marks == 7 for r in conflict)  # extracted values preserved
    assert any(i.code == "subquestion_total_conflicts_instruction" for i in conflict[0].issues)
    assert conflict[0].review_reasons

    both_missing = validate_subquestion_group(
        [{"section": "Part B", "question_number": "12", "subquestion": "a", "text": "A", "marks": None},
         {"section": "Part B", "question_number": "12", "subquestion": "b", "text": "B", "marks": None}],
        expected_total=14,
    )
    assert all(r.marks is None and r.marks_source is None for r in both_missing)
    assert all(any(i.code == "marks_missing" for i in r.issues) for r in both_missing)


def test_subquestion_token_evidence_informs_sibling_inference():
    questions = [
        {"section": "Part B", "question_number": "11", "subquestion": "a",
         "text": "Explain (8)", "marks": None},
        {"section": "Part B", "question_number": "11", "subquestion": "b",
         "text": "Discuss", "marks": None},
    ]
    result = validate_paper_marks(
        questions,
        max_marks=100,
        structure={"part_a_declared_marks": 3, "part_b_declared_marks": 14},
    )
    assert result.questions[0].marks == 8
    assert result.questions[0].marks_source == "extracted"
    assert result.questions[1].marks == 6
    assert result.questions[1].marks_source == "inferred"


def test_scheme_aware_total_validation_clean_paper():
    questions, structure = _cst402_like_paper(part_b_instruction=14)
    result = validate_paper_marks(questions, max_marks=100, structure=structure, scheme_code="2019")
    assert result.totals["computed_total"] == 100
    assert result.totals["part_a_total"] == 30
    assert result.totals["part_b_total"] == 70
    assert result.needs_review is False
    assert result.review_reasons == []
    assert all(q.marks_source == "extracted" for q in result.questions)


def test_part_b_11_marks_instruction_conflicts_with_scheme_total():
    """'each carries 11 marks' OCR corruption against a 100-mark paper must not be guessed."""
    questions, structure = _cst402_like_paper(part_b_instruction=11)
    result = validate_paper_marks(questions, max_marks=100, structure=structure, scheme_code="2019")
    codes = {i.code for i in result.issues}
    assert "section_instruction_total_mismatch" in codes
    assert "subquestion_total_conflicts_instruction" in codes
    # Direct extracted marks survive; no fabricated 11-mark rows.
    assert result.totals["computed_total"] == 100
    assert all(q.marks == 7 for q in result.questions if q.entity_id in ("B11a", "B11b"))
    assert result.needs_review is True


def test_total_marks_missing_and_exceeding_max():
    questions, structure = _cst402_like_paper(part_b_instruction=14)
    # Remove all marks evidence for module 1 (both OR alternatives): no inference.
    for idx in (10, 11, 12, 13):
        questions[idx]["marks"] = None
        questions[idx]["text"] = "Explain"
    partial = validate_paper_marks(questions, max_marks=100, structure=structure, scheme_code="2019")
    assert partial.totals["computed_total"] is None
    assert "total_marks_incomplete" in {i.code for i in partial.issues}

    no_max = validate_paper_marks(questions, max_marks=None, structure={"part_a_declared_marks": 3})
    assert "max_marks_missing" in {i.code for i in no_max.issues}

    questions, structure = _cst402_like_paper(part_b_instruction=14)
    questions[0]["marks"] = 15
    questions[0]["text"] = "Part A question 1 (15)"
    over = validate_paper_marks(questions, max_marks=100, structure=structure, scheme_code="2019")
    assert "total_marks_exceeds_max" in {i.code for i in over.issues}


def test_validate_question_marks_on_isolated_orm_question(db_session, seed):
    from app.models import Question

    q = db_session.query(Question).filter_by(section="Part A").first()
    res = validate_question_marks(q, section_instruction=3)
    assert res.marks == 3
    assert res.review_reasons == []


def test_validate_parsed_paper_adapter():
    from ingestion.question_parser import ParsedPaper, ParsedQuestion

    questions, structure = _cst402_like_paper(part_b_instruction=14)
    parsed = ParsedPaper(
        subject_code="CST402", subject_name="Distributed Computing",
        exam_month="May", exam_year=2024, duration_minutes=180,
        max_marks=structure["max_marks"],
        part_a_declared_marks=structure["part_a_declared_marks"],
        part_b_declared_marks=structure["part_b_declared_marks"],
        questions=[
            ParsedQuestion(
                section=q["section"], question_number=q["question_number"],
                subquestion=q["subquestion"], choice_group=None, text=q["text"],
                marks=q["marks"], module_number=q.get("module_number"),
                question_type="theory", source_page=1, marks_source="extracted",
            )
            for q in questions
        ],
        review_flags=[], page_count=2, text_quality="native", source_checksum="x" * 64,
    )
    result = validate_parsed_paper(parsed, scheme_code="2019")
    assert result.totals["computed_total"] == 100
    assert result.needs_review is False


# ---------------------------------------------------------------------------
# Phase 1.6 — metadata normalization
# ---------------------------------------------------------------------------

def test_normalize_exam_year_rejects_impossible_values():
    url = "https://files.prepktu.in/papers/.../ect312/2025-december-2681.pdf"
    assert extract_year_hint(url) == 2025
    for bad in (1202, 1000, "1202", "abc", None, True):
        res = normalize_exam_year(bad, reference_year=2026, source_hint=url)
        assert res.valid is False
        assert res.value is None
        assert "invalid_exam_year" in res.review_reason
        assert res.details["source_year_hint_for_reviewer"] == 2025
    assert normalize_exam_year(2024, reference_year=2026).value == 2024
    assert normalize_exam_year("2025", reference_year=2026).value == 2025
    assert normalize_exam_year(2028, reference_year=2026).valid is False


def test_normalize_exam_month_only_when_unambiguous():
    res = normalize_exam_month("Decembe")
    assert res.value == "December" and res.changed is True and res.valid is True
    assert res.review_reason is None
    assert normalize_exam_month("decembe").value == "December"
    for bad in ("Lune", "Jvne", "Dec", "Sept"):
        out = normalize_exam_month(bad)
        assert out.value is None and out.valid is False
        assert "unrecognized_exam_month" in out.review_reason
    assert normalize_exam_month("Sept", allow_abbreviations=True).value == "September"
    assert normalize_exam_month(None).valid is False


def test_normalize_subject_name_only_spacing_artifacts():
    res = normalize_subject_name("Digital  Systems\x07 Design\u00ad")
    assert res.value == "Digital Systems Design"
    assert res.changed is True
    assert set(res.details["changes"]) == {"control_chars_stripped", "whitespace_collapsed"}
    for clean in ("CST402", "ECT312", "Computer Science & Engineering",
                  "Distributed Computing", "VLSI Design"):
        out = normalize_subject_name(clean)
        assert out.value == clean and out.changed is False and out.review_reason is None
    assert is_valid_subject_code("CST402") is True
    assert is_valid_subject_code("CST 402") is False
    assert normalize_subject_code(" CST402\x07 ").value == "CST402"


def test_detect_duplicate_papers_and_paper_key():
    papers = [
        {"id": 1, "subject_id": 68, "exam_year": 2024, "exam_month": "May", "exam_type": "Regular"},
        {"id": 2, "subject_id": 68, "exam_year": 2024, "exam_month": "May", "exam_type": "Regular"},
        {"id": 3, "subject_id": 68, "exam_year": 1202, "exam_month": "Decembe", "exam_type": "Supplementary"},
        {"id": 4, "subject_id": 68, "exam_year": 2024, "exam_month": "December", "exam_type": "Regular"},
    ]
    assert paper_key(papers[0]) == (68, 2024, "May", "Regular")
    dupes = detect_duplicate_papers(papers)
    assert len(dupes) == 1
    assert dupes[0].paper_ids == (1, 2)
    assert "duplicate_examination_paper" in dupes[0].reason


def test_semester_scheme_association_validation():
    mappings = [
        {"subject_id": 10, "branch_id": 1, "semester_id": 5, "scheme_id": 2},
        {"subject_id": 11, "branch_id": 1, "semester_id": 9, "scheme_id": 2},
        {"subject_id": 12, "branch_id": 2, "semester_id": 6, "scheme_id": 2},
        {"subject_id": 10, "branch_id": 1, "semester_id": 5, "scheme_id": 2},
    ]
    issues = validate_semester_scheme_associations(
        mappings,
        valid_semesters=range(1, 9),
        scheme_branch_pairs={(2, 1)},
        subject_scheme_map={10: 2, 11: 2, 12: 3},
    )
    codes = {i.code for i in issues}
    assert {"invalid_semester", "scheme_branch_not_associated",
            "subject_scheme_mismatch", "duplicate_curriculum_mapping"}.issubset(codes)
    assert all(i.review_reason() for i in issues)
    clean = validate_semester_scheme_associations(
        [mappings[0]], valid_semesters=range(1, 9),
        scheme_branch_pairs={(2, 1)}, subject_scheme_map={10: 2},
    )
    assert clean == []


def test_paper_scheme_year_and_review_reason_mapping():
    assert validate_paper_scheme_year(2017, "2019").valid is False
    assert "paper_year_precedes_scheme" in validate_paper_scheme_year(2017, "2019").review_reason
    assert validate_paper_scheme_year(2024, "2019").valid is True
    paper = {"id": 800, "exam_year": 1202, "exam_month": "Decembe"}
    reasons = review_reasons_for_paper(
        paper,
        source_url="https://files.prepktu.in/.../ect312/2025-december-2681.pdf",
        scheme_code="2019",
    )
    assert len(reasons) == 1
    assert "invalid_exam_year" in reasons[0]
    assert normalize_exam_month(paper["exam_month"]).value == "December"


def test_review_reason_fits_content_review_job(db_session):
    job = ContentReviewJob(
        entity_type="examination_paper", entity_id=800,
        reason=review_reasons_for_paper({"exam_year": 1202, "exam_month": "Decembe"})[0],
        status="open",
    )
    db_session.add(job)
    db_session.commit()
    stored = db_session.query(ContentReviewJob).filter_by(entity_id=800).one()
    assert "invalid_exam_year" in stored.reason


# ---------------------------------------------------------------------------
# Read-only live-DB anomaly checks
# ---------------------------------------------------------------------------

def test_live_paper_800_anomaly_detected_without_guessing(live_conn):
    row = live_conn.execute(text(
        "SELECT p.id, p.exam_year, p.exam_month, p.subject_id, d.url, sc.code AS scheme_code "
        "FROM examination_papers p "
        "LEFT JOIN source_documents d ON d.id = p.source_document_id "
        "JOIN subjects s ON s.id = p.subject_id "
        "JOIN schemes sc ON sc.id = s.scheme_id "
        "WHERE p.id = 800"
    )).mappings().first()
    if row is None:
        pytest.skip("paper 800 not present")
    assert row["exam_year"] == 1202
    assert row["exam_month"] == "Decembe"

    year = normalize_exam_year(row["exam_year"], source_hint=row["url"])
    assert year.valid is False and year.value is None
    assert "invalid_exam_year" in year.review_reason
    assert year.details["source_year_hint_for_reviewer"] == 2025  # reviewer evidence only
    assert normalize_exam_month(row["exam_month"]).value == "December"
    reasons = review_reasons_for_paper(dict(row), source_url=row["url"], scheme_code=row["scheme_code"])
    assert any("invalid_exam_year" in r for r in reasons)
    assert not any("2025" in r.split("source_year_hint_for_reviewer")[0] for r in reasons)


def test_live_cst402_may_2024_marks_anomaly(live_conn):
    rows = live_conn.execute(text(
        "SELECT id, section, question_number, subquestion, marks, question_text "
        "FROM questions WHERE paper_id = 1960"
    )).mappings().all()
    if not rows:
        pytest.skip("paper 1960 not present")
    part_b = [dict(r) for r in rows if (r["section"] or "").strip().lower() == "part b"]
    assert part_b
    assert all(r["marks"] is None for r in part_b)  # known live anomaly

    result = validate_paper_marks(
        [dict(r) for r in rows],
        max_marks=100,
        structure={"part_a_declared_marks": 3, "part_b_declared_marks": 14},
        scheme_code="2019",
    )
    assert result.totals["computed_total"] is None
    assert "total_marks_incomplete" in {i.code for i in result.issues}
    part_b_ids = {r["id"] for r in part_b}
    recovered = [q for q in result.questions if q.entity_id in part_b_ids and q.marks is not None]
    # Recovered values must be backed by an (N) token or deterministic
    # single-unknown subquestion inference; no guessing for ambiguous rows.
    by_id = {r["id"]: r for r in rows}
    for q in recovered:
        if q.marks_source == "extracted":
            assert f"({q.marks})" in by_id[q.entity_id]["question_text"]
        else:
            assert q.marks_source == "inferred"
            assert any(i.code == "marks_inferred_from_subquestion_total" for i in q.issues)
    assert any(q.marks is None and q.marks_source is None
               for q in result.questions if q.entity_id in part_b_ids)
    assert any("marks_missing" in r for r in result.review_reasons)


def test_live_metadata_read_only_consistency(live_conn):
    papers = [dict(r) for r in live_conn.execute(text(
        "SELECT id, subject_id, exam_year, exam_month, exam_type FROM examination_papers"
    )).mappings().all()]
    if not papers:
        pytest.skip("no papers")
    # Duplicate keys are already prevented by the DB unique constraint.
    assert detect_duplicate_papers(papers) == []
    assert all(normalize_exam_year(p["exam_year"]).value is not None for p in papers if 2014 <= p["exam_year"] <= 2027)
    invalid_years = [p for p in papers if not normalize_exam_year(p["exam_year"]).valid]
    assert {p["exam_year"] for p in invalid_years} >= {1000, 1202}

    subjects = live_conn.execute(text("SELECT id, code, name FROM subjects")).mappings().all()
    for s in subjects:
        # No proven spacing artifacts requiring changes in live subject names.
        assert normalize_subject_name(s["name"]).changed is False
        assert normalize_subject_code(s["code"]).valid is True
