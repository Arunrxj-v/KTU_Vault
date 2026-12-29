"""Regression tests for the layout-aware question parser."""

from pathlib import Path

import pytest

from ingestion.layout_question_parser import parse_layout_paper

MAY_PDF = Path("data/raw/archive-regular/cse/s8/cst402/2024-may-1176.pdf")
SEPT_PDF = Path("data/raw/2019/cse/s8/cst402/2026-september-4489.pdf")


@pytest.fixture(scope="module")
def may_paper():
    assert MAY_PDF.exists()
    return parse_layout_paper(MAY_PDF)


@pytest.fixture(scope="module")
def sept_paper():
    assert SEPT_PDF.exists()
    return parse_layout_paper(SEPT_PDF)


def test_may_part_a_numbers(may_paper):
    part_a = [q for q in may_paper.questions if q.section == "Part A"]
    numbers = [q.question_number for q in part_a]
    assert numbers == [str(n) for n in range(1, 11)]
    # no duplicate (section, question_number) within Part A
    keys = [(q.section, q.question_number) for q in part_a]
    assert len(keys) == len(set(keys))


def test_may_part_b_numbers(may_paper):
    part_b = [q for q in may_paper.questions if q.section == "Part B"]
    numbers = {q.question_number for q in part_b}
    assert set(str(n) for n in range(11, 20)).issubset(numbers)


def test_may_marks_present(may_paper):
    part_a = [q for q in may_paper.questions if q.section == "Part A"]
    assert all(q.marks == 3 for q in part_a)
    assert all(q.marks_source in ("extracted", "inferred") for q in part_a)
    part_b = [q for q in may_paper.questions if q.section == "Part B"]
    assert all(q.marks is not None for q in part_b)
    assert all(q.marks_source == "extracted" for q in part_b)


def test_may_provenance_fields(may_paper):
    for q in may_paper.questions:
        assert q.extraction_version == "layout-v1"
        assert q.bbox is not None
        assert isinstance(q.bbox, (list, tuple))
        assert q.ocr_confidence is not None
        assert 0.0 <= q.ocr_confidence <= 1.0


def test_sept_independent_questions(sept_paper):
    # Part A should have 10 independent questions, not merged
    part_a = [q for q in sept_paper.questions if q.section == "Part A"]
    assert len(part_a) == 10
    assert [q.question_number for q in part_a] == [str(n) for n in range(1, 11)]


def test_sept_no_duplicate_16(sept_paper):
    rows_16 = [(q.question_number, q.subquestion) for q in sept_paper.questions if q.question_number == "16"]
    assert len(rows_16) == len(set(rows_16))


def test_sept_no_merged_multi_question_cards(sept_paper):
    # A merged card would contain multiple numbered questions in one text blob.
    for q in sept_paper.questions:
        # count question-like numbered markers inside text
        import re
        markers = re.findall(r"\b\d{1,2}\s*[.)]\s+[A-Z]", q.text or "")
        assert len(markers) <= 1, (q.question_number, q.text[:80])


def test_sept_uncertain_rows_flagged(sept_paper):
    uncertain = [q for q in sept_paper.questions if q.needs_review]
    assert len(uncertain) > 0
    # marks-less rows (e.g. 19, 20 with unreadable marks) must be flagged
    for q in sept_paper.questions:
        if q.marks is None:
            assert q.needs_review is True
            assert "marks_missing" in (q.review_flags or [])


def test_sept_provenance_fields(sept_paper):
    for q in sept_paper.questions:
        assert q.extraction_version == "layout-v1"
        assert q.bbox is not None
        assert q.ocr_confidence is not None