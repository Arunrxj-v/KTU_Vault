from pathlib import Path

import pymupdf
import pytest

from ingestion.clean_question_parser import parse_clean_paper
from ingestion.layout_question_parser import parse_layout_paper
from ingestion.non_question_detection import (
    is_non_question_line,
    is_non_question_record,
    normalize_question_numbering,
)
from ingestion.question_parser import parse_paper_pdf


HUT300_PDF = Path("data/raw/archive-regular/mechatronics/s5/hut300/2021-december-3546.pdf")


def _make_pdf(tmp_path: Path, text: str, name: str = "paper.pdf") -> Path:
    path = tmp_path / name
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((40, 40), text, fontsize=9)
    doc.save(path)
    doc.close()
    return path


def test_non_question_detection_basics():
    assert is_non_question_line("Marks")
    assert is_non_question_line("Mark")
    assert is_non_question_line("Max. Marks: 100")
    assert is_non_question_line("Total Marks")
    assert is_non_question_line("PART A")
    assert is_non_question_line("PART B")
    assert is_non_question_line("(Answer all questions; each question carries 3 marks)")
    assert is_non_question_line("Page 1 of 3")
    assert is_non_question_line("Course Code: HUT300")
    assert is_non_question_line("Reg No.:")
    assert is_non_question_line("Duration: 3 Hours")
    assert is_non_question_line("***")
    assert not is_non_question_line("What are the basic economic problems?")
    assert not is_non_question_line("Explain Production Possibility Curve.")

    assert is_non_question_record("Marks")
    assert is_non_question_record("PART A")
    assert not is_non_question_record("What are the basic economic problems?", section="Part A", question_number="1")


def test_normalize_question_numbering_flags_duplicates_and_missing():
    records = [
        {"section": "Part A", "question_number": "1", "subquestion": None, "text": "Q1"},
        {"section": "Part A", "question_number": "2", "subquestion": None, "text": "Q2"},
        {"section": "Part A", "question_number": "2", "subquestion": None, "text": "Q2 dup"},
        {"section": "Part A", "question_number": "4", "subquestion": None, "text": "Q4"},
    ]
    out = normalize_question_numbering(records)
    # duplicates flagged
    dup_flags = [r.get("review_flags") or [] for r in out if r["question_number"] == "2"]
    assert all("duplicate_question_number" in f for f in dup_flags)
    # missing number 3 flagged (summary on first record of section)
    assert any(
        any(flag.startswith("missing_question_numbers:") and "3" in flag for flag in (r.get("review_flags") or []))
        for r in out
    )
    # original numbers preserved (no renumbering)
    assert [r["question_number"] for r in out] == ["1", "2", "2", "4"]


def test_hut300_dec_2021_no_marks_question():
    if not HUT300_PDF.exists():
        pytest.skip("HUT300 PDF not available")
    parsed = parse_paper_pdf(HUT300_PDF, use_ocr=False)
    part_a = [q for q in parsed.questions if q.section == "Part A"]

    assert not any((q.text or "").strip().lower() == "marks" for q in parsed.questions)
    assert part_a, "Part A should be detected"
    assert part_a[0].text.startswith("What are the basic economic problems")
    assert part_a[0].question_number == "1"
    assert [q.question_number for q in part_a] == [str(i) for i in range(1, 11)]
    assert len(part_a) == 10

    # Part B original numbers/subquestions preserved (no blind renumbering).
    part_b = [q for q in parsed.questions if q.section == "Part B"]
    assert part_b
    keys = {(q.question_number, q.subquestion) for q in part_b}
    # original numbered subquestions present
    assert ("12", "a") in keys
    assert ("12", "b") in keys
    assert ("13", "a") in keys
    # no synthetic renumbering to 1..N
    assert not any(q.question_number == "1" for q in part_b)


def test_question_parser_skips_bare_marks_table_header(tmp_path):
    text = """APJ ABDUL KALAM TECHNOLOGICAL UNIVERSITY
B.Tech Degree S5 Examination May 2025
Course Code: HUT300
Course Name: INDUSTRIAL ECONOMICS
Max. Marks: 100 Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
Marks
1. What are the basic economic problems? 3
2. Explain Production Possibility Curve. 3
3. Define expansion path. 3
4. What is margin of safety? 3
5. What is collusive oligopoly? 3
6. What is price skimming? 3
7. How is GDP calculated? 3
8. Distinguish between Money market and Capital market. 3
9. What is free trade? 3
10. What is Devaluation? 3

PART B
(Answer one full question from each module. Each question carries 14 marks)
Module - 1
11 a) Explain demand. 7
b) Explain supply. 7
12 a) Explain utility. 7
b) Explain cost. 7
"""
    path = _make_pdf(tmp_path, text)
    parsed = parse_paper_pdf(path, use_ocr=False)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    assert not any((q.text or "").strip().lower() == "marks" for q in parsed.questions)
    assert [q.question_number for q in part_a] == [str(i) for i in range(1, 11)]
    assert part_a[0].text.startswith("What are the basic economic problems")


def test_question_parser_skips_pipe_table_header_and_instructions(tmp_path):
    # Pipe table headers should not become questions; instruction/footer lines ignored.
    text = """Course Code: CST303
Course Name: COMPUTER NETWORKS
Max. Marks: 100 Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
| Qn | Question | Marks |
1. Define protocol. 3
2. Explain OSI model. 3
3. Define routing. 3

PART B
(Answer one full question from each module. Each question carries 14 marks)
Module - 1
11 a) Explain TCP. 7
b) Explain UDP. 7
Page 1 of 2
"""
    path = _make_pdf(tmp_path, text)
    parsed = parse_paper_pdf(path, use_ocr=False)
    texts = [(q.text or "").lower() for q in parsed.questions]
    assert not any("qn" == t.strip().strip("|").strip().lower() for t in texts)
    assert not any("page 1 of 2" in t for t in texts)
    assert any("define protocol" in t for t in texts)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    assert part_a[0].question_number == "1"


def test_clean_parser_skips_bare_marks_and_headers(tmp_path):
    text = """Course Code: CST303
Course Name: COMPUTER NETWORKS
Max. Marks: 100 Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
Marks
1. Define protocol. 3
2. Explain OSI model. 3

PART B
(Answer one full question from each module. Each question carries 14 marks)
Module - 1
11 a) Explain TCP. 7
b) Explain UDP. 7
12 a) Explain HTTP. 7
b) Explain FTP. 7
"""
    path = _make_pdf(tmp_path, text)
    parsed = parse_clean_paper(path)
    assert not any((q.text or "").strip().lower() == "marks" for q in parsed.questions)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    assert part_a[0].text.lower().startswith("define protocol")
    assert part_a[0].question_number == "1"


def test_layout_parser_skips_bare_marks_header(tmp_path):
    # Layout parser uses geometry; a simple text PDF still exercises line filtering.
    text = """Course Code: CST303
Course Name: COMPUTER NETWORKS
Max. Marks: 100 Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
Marks
1. Define protocol. (3)
2. Explain OSI model. (3)
3. Define routing. (3)

PART B
(Answer one full question from each module. Each question carries 14 marks)
Module - 1
11 a) Explain TCP. (7)
11 b) Explain UDP. (7)
"""
    path = _make_pdf(tmp_path, text)
    parsed = parse_layout_paper(path, use_ocr=False)
    assert not any((q.text or "").strip().lower() == "marks" for q in parsed.questions)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    # should not have a phantom marks question
    assert all("marks" != (q.text or "").strip().lower() for q in part_a)
    if part_a:
        # if numbering is inferred, first real question should be protocol.
        assert any("define protocol" in (q.text or "").lower() for q in part_a)


def test_compound_question_boundaries_not_merged(tmp_path):
    # When a line contains multiple question starters, parser splits at boundaries.
    text = """Course Code: CST303
Course Name: COMPUTER NETWORKS
Max. Marks: 100 Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
1. Define protocol.
Explain OSI model. Explain routing in networks.
3. What is TCP?
"""
    path = _make_pdf(tmp_path, text)
    parsed = parse_paper_pdf(path, use_ocr=False)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    texts = [q.text.lower() for q in part_a]
    assert any("define protocol" in t for t in texts)
    assert any("explain routing in networks" in t for t in texts)
    # split-out question should not be merged with a different question
    assert not any("explain routing in networks" in t and "what is tcp" in t for t in texts)


def test_paper_loader_filters_non_question_records_and_flags_numbering(tmp_path, monkeypatch):
    # Test loader behavior without DB by calling helper functions directly.
    from ingestion.paper_loader import _filter_and_normalize_questions

    payload = {
        "questions": [
            {"section": "Part A", "question_number": "1", "subquestion": None, "text": "Marks", "review_flags": []},
            {"section": "Part A", "question_number": "1", "subquestion": None, "text": "What is economics?", "review_flags": []},
            {"section": "Part A", "question_number": "2", "subquestion": None, "text": "Define utility.", "review_flags": []},
            {"section": "Part A", "question_number": "2", "subquestion": None, "text": "Define utility duplicate.", "review_flags": []},
            {"section": "Part A", "question_number": "4", "subquestion": None, "text": "Explain demand.", "review_flags": []},
        ]
    }
    out = _filter_and_normalize_questions(payload)
    # Marks record removed
    assert not any((q.get("text") or "").strip().lower() == "marks" for q in out)
    # Original numbers preserved
    assert [q["question_number"] for q in out] == ["1", "2", "2", "4"]
    # Duplicate flagged
    dup = [q for q in out if q["text"] == "Define utility."]
    assert dup and "duplicate_question_number" in (dup[0].get("review_flags") or [])
    # Missing number flagged
    assert any(
        any(f.startswith("missing_question_numbers:") and "3" in f for f in (q.get("review_flags") or []))
        for q in out
    )


def test_part_a_continuation_give_reason_not_split_as_question(tmp_path):
    """HUT300 Dec 2022 layout: 'Give reason.' continues the preceding question."""
    text = """APJ ABDUL KALAM TECHNOLOGICAL UNIVERSITY
Fifth Semester B.Tech Degree Regular and Supplementary Examination
Course Code: HUT 300
Course Name: INDUSTRIAL ECONOMICS & FOREIGN TRADE
Max. Marks: 100
Duration: 3 Hours

PART A
(Answer all questions; each question carries 3 marks)
Marks
1 Why does the problem of choice arise in an economy? 3
2 What is inelastic demand? 3
3 What do you mean by labour augmenting technical progress? 3
4 Suppose AC>Price>AVC. Will a producer produce or shutdown
Give reason. 3
5 Why a firm under perfect competition is called a price taker? 3
6 What ii collusive oligopoly? 3
7 Distinguish between final goods and intermediate goods. in the short run? 3
8 What is a Trading account? 3
9 Point out any three items coming under unilateral transfers account. 3
10 What is balance of payments? 3

PART B
(Answer one full question from each module, each question carries 14 marks)
Module -1
11 a) Draw total utility and marginal utility curves and derive the three relations 7
between marginal utility and total utility.
b) What is cross elasticity of demand? 7
"""
    path = _make_pdf(tmp_path, text)
    parsed = parse_paper_pdf(path, use_ocr=False)
    part_a = [q for q in parsed.questions if q.section == "Part A"]
    assert len(part_a) == 10
    assert not any((q.text or "").strip().lower() == "give reason." for q in part_a)
    assert "give reason" in part_a[3].text.lower()
    assert "shutdown" in part_a[3].text.lower()
    assert "price taker" in part_a[4].text.lower()
    assert [q.question_number for q in part_a] == [str(i) for i in range(1, 11)]
