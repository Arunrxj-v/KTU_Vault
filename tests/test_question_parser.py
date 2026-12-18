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


def test_mirrored_text_layer_detected_as_unusable():
    """Upside-down OCR output has letters but no English function words."""
    from ingestion.question_parser import _looks_unusable

    mirrored = (
        "Zjo| est2d (4) (4) Sxpt3IN H0 sost2o esn.s|! u|!iM urt|}!JO8|t2 N|DG u!t2|dxH"
        " •out3uoos jo ed4 S!u} ul St2 t2pep Je}|Ij o| pot||eur eA!}oe]je euo ¢!|uep| .}"
        " u}!ih peJe|s!8eJ seult2ulesn jo suo![[!un 8u!uonees {q eun2uresnjo 4!|!ap|!t2^t3"
    )
    readable = (
        "Course Code: CST303 Course Name: Computer Networks Max. Marks: 100 Duration:"
        " 3 Hours PART A Answer all questions. Each question carries 3 marks. Explain"
        " the layers of the OSI reference model with a diagram."
    )
    assert _looks_unusable(mirrored) is True
    assert _looks_unusable(readable) is False


def test_part_heading_variants_resolved():
    """Part headings may be split ('PART' alone), OCR'd as '8', or be C/D/E."""
    import sys
    from pathlib import Path

    import pytest

    audit = Path("/home/arun/.local/share/ktu-supplyprep/audit")
    if not (audit / "clean_question_parser.py").exists():
        pytest.skip("audit parser not present in this environment")
    sys.path.insert(0, str(audit))
    from clean_question_parser import resolve_part

    assert resolve_part("A", "") == "Part A"
    assert resolve_part("8", "") == "Part B"
    assert resolve_part("C", "") == "Part C"
    assert resolve_part("", "Answer all questions, each carries 3 marks") == "Part A"
    assert resolve_part("", "Answer any one full question from each module") == "Part B"
