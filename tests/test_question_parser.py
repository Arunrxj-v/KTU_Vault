"""Question-paper parser tests using a synthetic, self-generated PDF."""

import pymupdf
import pytest

from ingestion.question_parser import parse_paper_pdf

PAPER_TEXT = """APJ ABDUL KALAM TECHNOLOGICAL UNIVERSITY
B.Tech Degree S5 Examination May 2025
Course Code: CST303
Course Name: COMPUTER NETWORKS
Max. Marks: 100 Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
1. Define a protocol.
2. Compare TCP and UDP.
3. Explain the OSI reference model.

PART B
(Answer one full question from each module. Each question carries 14 marks)
Module - 1
11 a) Explain CSMA/CD with a diagram. 7
b) Compare IPv4 and IPv6 headers. 7
12 a) Describe the sliding window protocol. 7
b) Differentiate stop-and-wait and selective repeat. 7
Module - 2
13 a) Explain link state routing. 9
b) What is congestion control? 5
14 a) Describe DNS. 7
b) Explain DHCP. 7
"""


@pytest.fixture()
def paper_pdf(tmp_path):
    path = tmp_path / "paper.pdf"
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((40, 40), PAPER_TEXT, fontsize=9)
    doc.save(path)
    return path


def test_header_fields(paper_pdf):
    parsed = parse_paper_pdf(paper_pdf, use_ocr=False)
    assert parsed.subject_code == "CST303"
    assert parsed.exam_month == "May"
    assert parsed.exam_year == 2025
    assert parsed.duration_minutes == 180
    assert parsed.max_marks == 100


def test_part_structure(paper_pdf):
    parsed = parse_paper_pdf(paper_pdf, use_ocr=False)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    part_b = [q for q in parsed.questions if q.section == "Part B"]
    assert len(part_a) == 3
    assert len(part_a) == 3
    assert any(q.question_number == "11" and q.subquestion == "a" for q in part_b)
    assert any(q.question_number == "11" and q.subquestion == "b" for q in part_b)


def test_marks_and_module_assignment(paper_pdf):
    parsed = parse_paper_pdf(paper_pdf, use_ocr=False)
    q11a = next(q for q in parsed.questions if q.question_number == "11" and q.subquestion == "a")
    assert q11a.marks == 7
    assert q11a.module_number == 1
    q13a = next(q for q in parsed.questions if q.question_number == "13" and q.subquestion == "a")
    assert q13a.module_number == 2


def test_internal_choice_grouping(paper_pdf):
    parsed = parse_paper_pdf(paper_pdf, use_ocr=False)
    q12 = next(q for q in parsed.questions if q.question_number == "12" and q.subquestion == "a")
    assert q12.choice_group == "M1-OR"
    q11 = next(q for q in parsed.questions if q.question_number == "11" and q.subquestion == "a")
    assert q11.choice_group is None


def test_missing_marks_are_flagged_not_invented(paper_pdf):
    parsed = parse_paper_pdf(paper_pdf, use_ocr=False)
    for q in parsed.questions:
        if q.marks is None:
            assert "marks_missing" in q.review_flags
