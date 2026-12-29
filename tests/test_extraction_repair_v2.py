"""Regression tests for the PDF-driven extraction repair engine (v2).

Covers the two known paper regressions (CST402 Sep 2026 and HUT300 Dec 2021)
plus synthetic PDFs for the main extraction failure classes: compound rows,
blank/header junk, missing/duplicate numbering, marks, multipage, multipart,
OR choices, clipping/table preservation and diagram preservation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pymupdf
import pytest
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
for _p in (PROJECT_ROOT, PROJECT_ROOT / "backend", PROJECT_ROOT / "audit"):
    if str(_p) not in sys.path:
        sys.path.insert(0, str(_p))

from extraction_engine_v2 import (  # noqa: E402
    QuestionSpec,
    _match_module_heading,
    _parse_declared_marks,
    parse_and_validate,
    parse_paper,
    render_snippet,
    validate_extraction,
)
from repair_extraction_v2 import (  # noqa: E402
    analyze_paper,
    map_blocks_to_targets,
    match_rows_to_specs,
    split_answer_blocks,
)

SEPT_PDF = PROJECT_ROOT / "data/raw/2019/cse/s8/cst402/2026-september-4489.pdf"
HUT_PDF = PROJECT_ROOT / "data/raw/archive-regular/mechatronics/s5/hut300/2021-december-3546.pdf"


def _spec(section: str, number: str, sub: str | None, text: str, marks: int,
          module: int | None = None, choice: str | None = None) -> QuestionSpec:
    return QuestionSpec(
        section=section, question_number=number, subquestion=sub, text=text,
        marks=marks, module_number=module, choice_group=choice,
        source_page=1, bbox={"segments": [{"page": 1, "bbox": [0, 0, 100, 20]}]},
        marks_source="extracted", question_type="theory",
    )


def _make_pdf(path: Path, pages: list[list[tuple[float, float, str]]],
              images: list[tuple[int, tuple[float, float, float, float]]] | None = None) -> Path:
    """Create a native-text synthetic KTU-style paper.

    Each line tuple is (x, baseline_y, text). Pages are 595x841 points.
    """
    doc = pymupdf.open()
    for pi, lines in enumerate(pages):
        page = doc.new_page(width=595, height=841)
        for x, y, text in lines:
            page.insert_text((x, y), text, fontsize=10)
        if images:
            for page_idx, rect in images:
                if page_idx != pi:
                    continue
                # 60x40 dark-ish image so it is detected as a figure.
                im = Image.new("RGB", (120, 80), (245, 245, 245))
                for xx in range(10, 110, 10):
                    for yy in range(10, 70, 10):
                        im.putpixel((xx, yy), (30, 30, 30))
                import io
                buf = io.BytesIO()
                im.save(buf, format="PNG")
                page.insert_image(pymupdf.Rect(*rect), stream=buf.getvalue())
    doc.save(path)
    doc.close()
    return path


def _paper_lines(page_no: int = 1, total_pages: int = 1) -> list[tuple[float, float, str]]:
    lines: list[tuple[float, float, str]] = []
    if page_no == 1:
        lines += [
            (60, 35, "1100CST402092601"),
            (60, 60, "Page 1 of 2"),
            (150, 90, "APJ ABDUL KALAM TECHNOLOGICAL UNIVERSITY"),
            (200, 115, "Course Code: CST402"),
            (60, 140, "Max. Marks: 100"),
            (280, 175, "PART A"),
            (160, 195, "(Answer all questions; each question carries 3 marks)"),
            (505, 190, "Marks"),
        ]
    return lines


# ---------------------------------------------------------------------------
# Known papers
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not SEPT_PDF.exists(), reason="CST402 PDF not available")
def test_cst402_sep2026_structure():
    parsed, validation = parse_and_validate(str(SEPT_PDF))
    assert validation["valid"], validation
    specs = parsed["specs"]
    assert len(specs) == 30

    part_a = [s for s in specs if s.section == "Part A"]
    assert [s.question_number for s in part_a] == [str(i) for i in range(1, 11)]
    assert all(s.subquestion is None for s in part_a)
    assert all(s.marks == 3 for s in part_a)
    assert all(s.module_number is None for s in part_a)
    assert "distributed system" in part_a[0].text.lower()
    assert "chandy-lamport" in part_a[3].text.lower()

    part_b = [s for s in specs if s.section == "Part B"]
    assert len(part_b) == 20
    keys = [(s.question_number, s.subquestion) for s in part_b]
    assert keys == [(str(q), sub) for q in range(11, 21) for sub in ("a", "b")]
    assert all(s.marks is not None for s in part_b)
    # module assignments I-V => 1..5, two questions per module
    modules = {}
    for s in part_b:
        modules.setdefault(int(s.question_number), set()).add(s.module_number)
    assert modules == {q: {m} for q, m in zip(range(11, 21), [1, 1, 2, 2, 3, 3, 4, 4, 5, 5])}
    # marks per printed paper: (6,8) (6,8) (8,6) (4,10) (7,7)
    marks_by_q = {}
    for s in part_b:
        marks_by_q.setdefault(int(s.question_number), {})[s.subquestion] = s.marks
    assert marks_by_q[11] == {"a": 6, "b": 8}
    assert marks_by_q[14] == {"a": 6, "b": 8}
    assert marks_by_q[15] == {"a": 8, "b": 6}
    assert marks_by_q[17] == {"a": 4, "b": 10}
    assert marks_by_q[19] == {"a": 7, "b": 7}
    # OR alternatives are marked on the second question of each module
    for q in (12, 14, 16, 18, 20):
        rows = [s for s in part_b if int(s.question_number) == q]
        assert all(s.choice_group for s in rows)
    for q in (11, 13, 15, 17, 19):
        rows = [s for s in part_b if int(s.question_number) == q]
        assert all(s.choice_group is None for s in rows)
    # no compound markers / junk questions
    for s in specs:
        assert "Marks" != s.text.strip()
        assert len(s.text) > 15
    assert all("Suzuki-Kasami" in s.text for s in part_b if (s.question_number, s.subquestion) == ("16", "a"))


@pytest.mark.skipif(not HUT_PDF.exists(), reason="HUT300 PDF not available")
def test_hut300_dec2021_structure():
    parsed, validation = parse_and_validate(str(HUT_PDF))
    assert validation["valid"], validation
    specs = parsed["specs"]
    assert len(specs) == 30
    assert not any(s.text.strip().lower() in {"marks", "mark"} for s in specs)

    part_a = [s for s in specs if s.section == "Part A"]
    assert [s.question_number for s in part_a] == [str(i) for i in range(1, 11)]
    assert all(s.marks == 3 for s in part_a)
    assert part_a[0].text.startswith("What are the basic economic problems?")
    assert part_a[1].text.startswith("Explain Production Possibility Curve")

    part_b = [s for s in specs if s.section == "Part B"]
    assert len(part_b) == 20
    assert sorted({s.question_number for s in part_b}, key=int) == [str(i) for i in range(11, 21)]
    for q in range(11, 21):
        rows = [s for s in part_b if s.question_number == str(q)]
        assert [s.subquestion for s in rows] == ["a", "b"], (q, [(r.subquestion, r.text[:40]) for r in rows])
        assert all(s.marks == 7 for s in rows)
    # printed modules: Q11/12 -> 1, Q13/14 -> 2, Q15/16 -> 3, Q17/18 -> 4, Q19/20 -> 5
    expected_modules = {11: 1, 12: 1, 13: 2, 14: 2, 15: 3, 16: 3, 17: 4, 18: 4, 19: 5, 20: 5}
    for s in part_b:
        assert s.module_number == expected_modules[int(s.question_number)], (s.question_number, s.module_number)
    # printed OR alternatives are the second question in each module
    for q in (12, 14, 16, 18, 20):
        assert all(s.choice_group == f"M{expected_modules[q]}-OR"
                   for s in part_b if int(s.question_number) == q)
    # Table content preserved (not truncated)
    q17b = next(s for s in part_b if s.question_number == "17" and s.subquestion == "b")
    assert "Consumption expenditure 3000" in q17b.text
    assert "Profit 1000" in q17b.text
    q18b = next(s for s in part_b if s.question_number == "18" and s.subquestion == "b")
    assert "GDP 5000" in q18b.text
    assert "Subsidies 20" in q18b.text


def test_db_known_papers_if_available():
    """Read-only DB check for the two repaired papers when PostgreSQL is reachable."""
    try:
        from app.db import SessionLocal
        from sqlalchemy import text
    except Exception:  # pragma: no cover
        pytest.skip("DB models unavailable")
    try:
        with SessionLocal() as db:
            counts = {
                pid: int(db.execute(text("SELECT count(*) FROM questions WHERE paper_id=:p"),
                                    {"p": pid}).scalar_one())
                for pid in (19, 2789)
            }
    except Exception as exc:  # pragma: no cover
        pytest.skip(f"DB unavailable: {exc}")
    if counts[19] == 0 and counts[2789] == 0:
        pytest.skip("repaired papers not imported in this database")
    assert counts[19] == 30
    assert counts[2789] == 30
    with SessionLocal() as db:
        for pid in (19, 2789):
            rows = db.execute(text(
                "SELECT section, question_number, subquestion, marks, module_number "
                "FROM questions WHERE paper_id=:p ORDER BY id"
            ), {"p": pid}).all()
            keys = [(r[0], str(r[1]), r[2] or "") for r in rows]
            assert len(keys) == len(set(keys))
            part_a = sorted(int(r[1]) for r in rows if r[0] == "Part A")
            assert part_a == list(range(1, 11))
            assert all(r[3] is not None for r in rows)
            assert not any((r[2] is None and r[0] != "Part A") for r in rows)


# ---------------------------------------------------------------------------
# Synthetic failure classes
# ---------------------------------------------------------------------------


def test_blank_header_junk_and_native_structure(tmp_path):
    lines = _paper_lines()
    # 10 Part A questions with marks column, plus a junk header-like row
    for i in range(1, 11):
        y = 220 + (i - 1) * 22
        lines.append((74, y, str(i)))
        lines.append((115, y, f"Define concept number {i} in distributed systems."))
        lines.append((520, y, "3"))
    lines.append((280, 455, "PART B"))
    lines.append((150, 475, "(Answer any one full question from each module, each carries 14 marks)"))
    lines.append((280, 500, "Module -1"))
    lines += [
        (74, 525, "11"), (95, 525, "a)"),
        (115, 525, "Explain the first concept with a diagram."), (520, 525, "6"),
        (95, 545, "b)"), (115, 545, "Discuss the second concept in detail."), (520, 545, "8"),
        (295, 570, "OR"),
        (74, 595, "12"), (95, 595, "a)"),
        (115, 595, "Describe the alternative approach."), (520, 595, "6"),
        (95, 615, "b)"), (115, 615, "Illustrate the alternative with an example."), (520, 615, "8"),
        (280, 650, "***"),
        (250, 800, "Page 1 of 1"),
    ]
    pdf = _make_pdf(tmp_path / "paper.pdf", [lines])
    parsed, validation = parse_and_validate(str(pdf))
    assert validation["valid"], validation
    specs = parsed["specs"]
    assert len(specs) == 14  # 10 Part A + Q11 a/b + Q12 a/b
    assert all(s.marks == 3 for s in specs if s.section == "Part A")
    assert all(s.text.strip().lower() not in {"marks", "***"} for s in specs)
    assert all("Page 1" not in s.text for s in specs)
    # multipart + OR
    q11 = [s for s in specs if s.question_number == "11"]
    q12 = [s for s in specs if s.question_number == "12"]
    assert [(s.subquestion, s.marks) for s in q11] == [("a", 6), ("b", 8)]
    assert [(s.subquestion, s.marks) for s in q12] == [("a", 6), ("b", 8)]
    assert all(s.choice_group is None for s in q11)
    assert all(s.choice_group == "M1-OR" for s in q12)


def test_missing_and_duplicate_numbers_rejected(tmp_path):
    # Missing Q2 in Part A -> validation must reject for manual review.
    lines = _paper_lines()
    for idx, i in enumerate([1, 3], start=1):
        y = 220 + idx * 22
        lines += [(74, y, str(i)), (115, y, f"Define concept {i}."), (520, y, "3")]
    lines.append((280, 400, "PART B"))
    lines += [(74, 420, "11 a) Explain something."), (520, 420, "14")]
    pdf_missing = _make_pdf(tmp_path / "missing.pdf", [lines])
    parsed, validation = parse_and_validate(str(pdf_missing))
    assert not validation["valid"]
    assert any("part_a_number_sequence" in i for i in validation["issues"])

    # Duplicate Part A question number 1 -> validation must reject.
    lines = _paper_lines()
    for idx, (num, text) in enumerate([(1, "Define alpha."), (1, "Define beta."), (2, "Define gamma.")], start=1):
        y = 220 + idx * 22
        lines += [(74, y, str(num)), (115, y, text), (520, y, "3")]
    lines.append((280, 380, "PART B"))
    lines += [(74, 400, "11 a) Explain something."), (520, 400, "14")]
    pdf_dup = _make_pdf(tmp_path / "dup.pdf", [lines])
    _parsed_dup, val_dup = parse_and_validate(str(pdf_dup))
    assert not val_dup["valid"]
    assert any("duplicate_keys" in i for i in val_dup["issues"])


def test_multipage_and_multipart_continuation(tmp_path):
    # Q3 continues across a page break; Q11 b) also continues across pages.
    page1 = _paper_lines(1, 2)
    for i in range(1, 4):
        y = 220 + (i - 1) * 25
        page1 += [(74, y, str(i)), (115, y, f"Define concept {i}."), (520, y, "3")]
    page1 += [(115, 310, "This sentence continues on the next page and")]
    page2 = [
        (60, 35, "1100CST402092601"),
        (60, 60, "Page 2 of 2"),
        (115, 100, "must be joined across pages."),
    ]
    for i in range(4, 11):
        y = 140 + (i - 4) * 20
        page2 += [(74, y, str(i)), (115, y, f"Define concept {i}."), (520, y, "3")]
    page2 += [
        (280, 300, "PART B"),
        (150, 315, "(Answer any one full question from each module, each carries 14 marks)"),
        (280, 330, "Module -1"),
        (74, 350, "11"), (95, 350, "a)"),
        (115, 350, "Explain multipart question part a."), (520, 350, "7"),
        (95, 375, "b)"),
        (115, 375, "Explain multipart question part b with"), (520, 375, "7"),
        (280, 400, "Module -2"),
        (74, 420, "12"), (95, 420, "a)"),
        (115, 420, "Describe another question."), (520, 420, "7"),
        (95, 445, "b)"),
        (115, 445, "Describe its second part."), (520, 445, "7"),
        (250, 800, "Page 2 of 2"),
    ]
    pdf = _make_pdf(tmp_path / "multi.pdf", [page1, page2])
    parsed, validation = parse_and_validate(str(pdf))
    assert validation["valid"], validation
    specs = parsed["specs"]
    q3 = next(s for s in specs if s.section == "Part A" and s.question_number == "3")
    assert "continues on the next page" in q3.text
    assert "joined across pages" in q3.text
    assert "Page 2 of 2" not in q3.text
    q11b = next(s for s in specs if s.question_number == "11" and s.subquestion == "b")
    assert q11b.text.startswith("Explain multipart question part b")


def test_table_and_diagram_preservation(tmp_path):
    lines = _paper_lines()
    for i in range(1, 11):
        y = 215 + (i - 1) * 20
        lines += [(74, y, str(i)), (115, y, f"Short question {i}."), (520, y, "3")]
    lines += [
        (280, 445, "PART B"),
        (150, 462, "(Answer any one full question from each module, each carries 14 marks)"),
        (280, 485, "Module -1"),
        (74, 505, "11"), (95, 505, "a)"),
        (115, 505, "From the data below estimate the total."), (520, 505, "7"),
        # Table with large horizontal gap between columns
        (125, 530, "Items"), (330, 530, "(Rs. Crores)"),
        (125, 548, "Consumption expenditure"), (330, 548, "3000"),
        (125, 566, "Investment expenditure"), (330, 566, "2000"),
        (95, 590, "b)"),
        (115, 590, "Draw and explain the diagram."), (520, 590, "7"),
        (280, 650, "***"),
    ]
    pdf = _make_pdf(tmp_path / "table_diagram.pdf", [lines],
                    images=[(0, (130, 620, 400, 710))])
    parsed, validation = parse_and_validate(str(pdf))
    assert validation["valid"], validation
    specs = parsed["specs"]
    q11a = next(s for s in specs if s.question_number == "11" and s.subquestion == "a")
    assert "Consumption expenditure" in q11a.text and "3000" in q11a.text
    assert "Investment expenditure" in q11a.text and "2000" in q11a.text
    # Table rows preserved on separate lines (not flattened/truncated)
    assert "\n" in q11a.text
    # Embedded diagram detected and included in tight snippet render
    q11b = next(s for s in specs if s.question_number == "11" and s.subquestion == "b")
    assert q11b.has_figure is True
    out = render_snippet(str(pdf), q11b, 99999, 1, out_root=tmp_path / "snippets")
    assert out["ok"], out
    with Image.open(out["file_path"]) as im:
        assert im.height > 180  # includes the diagram region below the question
        assert out["width"] >= 100


def test_analyze_detects_blank_header_compound_and_wrong_marks():
    specs = [
        _spec("Part A", "1", None, "Define a distributed system.", 3),
        _spec("Part A", "2", None, "Explain logical clocks.", 3),
    ]
    rows = [
        # compound row containing both questions + junk marks header
        {"id": 10, "section": "Part A", "question_number": "1", "subquestion": None,
         "choice_group": None, "question_text": "Marks 1. Define a distributed system. 2. Explain logical clocks.",
         "marks": 5, "module_number": None, "source_page": 1},
        # junk blank row
        {"id": 11, "section": "Part A", "question_number": "2", "subquestion": None,
         "choice_group": None, "question_text": "Marks", "marks": None,
         "module_number": None, "source_page": 1},
    ]
    deps = {10: {"answers": [], "figures": [], "bookmarks": [], "progress": [],
                 "revision": [], "topics": [], "error_reports": []},
            11: {"answers": [], "figures": [], "bookmarks": [], "progress": [],
                 "revision": [], "topics": [], "error_reports": []}}
    analysis = analyze_paper({"paper_id": 1}, rows, specs,
                             {"valid": True, "issues": [], "flags": []}, deps)
    types = {d["type"] for d in analysis["defects"]}
    assert "compound_row" in types
    assert "wrong_marks" in types
    assert "junk_row" in types
    assert "missing_row" in types


def test_answer_split_blocks_maps_compound_answer():
    specs = [
        _spec("Part A", "1", None, "Define logical clocks and list their types.", 3),
        _spec("Part A", "2", None, "What is the Byzantine agreement problem?", 3),
    ]
    content = (
        "## Compound answer\n\n"
        "### (a) Logical clocks\n\nLogical clocks are counters incremented on events and exchanged in messages.\n\n"
        "### (b) Byzantine agreement\n\nProcesses must agree on the same value despite faulty processes.\n"
    )
    blocks = split_answer_blocks(content)
    assigned, ambiguous = map_blocks_to_targets(blocks, list(enumerate(specs)))
    assert not ambiguous
    assert set(assigned.keys()) == {0, 1}


def test_part_a_full_questions_and_multisection_synthetic(tmp_path):
    """Part A may be full questions with subparts (not just 10 short answers),
    with Part C and no module headings; marks validate per section."""
    lines = [
        (60, 35, "1100CE206082101"),
        (60, 60, "Page 1 of 2"),
        (150, 90, "APJ ABDUL KALAM TECHNOLOGICAL UNIVERSITY"),
        (60, 140, "Max. Marks: 100"),
        (280, 175, "PART A"),
        (150, 195, "(Answer any two full questions, each carries 15 marks)"),
        (70, 225, "1"), (95, 225, "a)"), (120, 225, "Define alpha turbine with a sketch."), (520, 225, "3"),
        (95, 250, "b)"), (120, 250, "Explain beta pump characteristics in detail."), (520, 250, "12"),
        (70, 280, "2"), (95, 280, "a)"), (120, 280, "State gamma law."), (520, 280, "3"),
        (95, 305, "b)"), (120, 305, "Derive delta relation."), (520, 305, "3"),
        (95, 330, "c)"), (120, 330, "Solve epsilon numerical problem."), (520, 330, "9"),
        (70, 360, "3"), (95, 360, "a)"), (120, 360, "Define zeta head."), (520, 360, "4"),
        (95, 385, "b)"), (120, 385, "Describe eta efficiency."), (520, 385, "4"),
        (95, 410, "c)"), (120, 410, "Explain theta losses in pipes."), (520, 410, "7"),
        (280, 450, "PART B"),
        (150, 470, "(Answer any two full questions, each carries 15 marks)"),
        (70, 500, "4"), (95, 500, "a)"), (120, 500, "Define conveyance of a channel."), (520, 500, "3"),
        (95, 525, "b)"), (120, 525, "List empirical formulae for Chezy constant."), (520, 525, "3"),
        (95, 550, "c)"), (120, 550, "Estimate discharge in a drainage pipe."), (520, 550, "9"),
        (70, 580, "5"), (95, 580, "a)"), (120, 580, "Find bed slope for critical flow."), (520, 580, "7"),
        (95, 605, "b)"), (120, 605, "Explain hydraulic jump with sketches."), (520, 605, "8"),
        (250, 800, "Page 1 of 2"),
    ]
    page2 = [
        (60, 35, "1100CE206082101"),
        (280, 55, "PART C"),
        (150, 75, "(Answer any two full questions, each carries 20 marks)"),
        (70, 100, "6"), (95, 100, "a)"), (120, 100, "Derive gradually varied flow equation."), (520, 100, "10"),
        (95, 125, "b)"), (120, 125, "Classify channel bottom slopes."), (520, 125, "10"),
        (70, 155, "7"), (95, 155, "a)"), (120, 155, "Explain Froude number similarity."), (520, 155, "8"),
        (95, 180, "b)"), (120, 180, "Solve model study numerical."), (520, 180, "12"),
        (250, 800, "Page 2 of 2"),
    ]
    pdf = _make_pdf(tmp_path / "full_parts.pdf", [lines, page2])
    parsed, validation = parse_and_validate(str(pdf))
    assert validation["valid"], validation
    specs = parsed["specs"]
    assert len(specs) == 17
    keys = [(s.section, s.question_number, s.subquestion) for s in specs]
    assert keys[:8] == [
        ("Part A", "1", "a"), ("Part A", "1", "b"),
        ("Part A", "2", "a"), ("Part A", "2", "b"), ("Part A", "2", "c"),
        ("Part A", "3", "a"), ("Part A", "3", "b"), ("Part A", "3", "c"),
    ]
    assert [s.question_number for s in specs if s.section == "Part B"] == ["4", "4", "4", "5", "5"]
    assert [s.question_number for s in specs if s.section == "Part C"] == ["6", "6", "7", "7"]
    assert all(s.module_number is None for s in specs)
    # per-question totals validate against each section's declared marks
    totals = {}
    for s in specs:
        totals[(s.section, s.question_number)] = totals.get((s.section, s.question_number), 0) + (s.marks or 0)
    assert totals[("Part A", "1")] == 15
    assert totals[("Part B", "5")] == 15
    assert totals[("Part C", "7")] == 20


def test_noisy_module_headings_and_inferred_question_number_synthetic(tmp_path):
    lines = _paper_lines()
    for i in range(1, 11):
        y = 220 + (i - 1) * 20
        lines += [(74, y, str(i)), (115, y, f"Define short concept {i}."), (520, y, "3")]
    lines += [
        (280, 450, "PART B"),
        (150, 468, "(Answer any one full question from each module, each carries 14 marks)"),
        (280, 490, "Module!"),
        (74, 515, "11"), (95, 515, "a)"), (115, 515, "Explain first module part a."), (520, 515, "7"),
        (95, 535, "b)"), (115, 535, "Explain first module part b."), (520, 535, "7"),
        (295, 558, "OR"),
        (74, 580, "12"), (95, 580, "a)"), (115, 580, "Describe second module part a."), (520, 580, "7"),
        (95, 600, "b)"), (115, 600, "Describe second module part b."), (520, 600, "7"),
        (280, 625, "Module2"),
        # printed top-level number 13 missing on the a) row; OCR also joins heading
        (95, 650, "a)"), (115, 650, "Explain second module question a."), (520, 650, "7"),
        (95, 670, "b)"), (115, 670, "Explain second module question b."), (520, 670, "7"),
        (295, 692, "OR"),
        (74, 712, "14"), (95, 712, "a)"), (115, 712, "Describe alternative question a."), (520, 712, "7"),
        (95, 732, "b)"), (115, 732, "Describe alternative question b."), (520, 732, "7"),
        (280, 755, "Module3"),
        (74, 775, "15"), (95, 775, "a)"), (115, 775, "Explain third module part a."), (520, 775, "7"),
        (250, 800, "Page 1 of 1"),
    ]
    # Put the b) part of Q15 and Q16 on page 2 to keep page 1 uncluttered.
    page1 = [ln for ln in lines if not (ln[0] == 250 and ln[1] == 800)]
    page2 = [
        (60, 35, "1100CST402092601"),
        (95, 80, "b)"), (115, 80, "Explain third module part b."), (520, 80, "7"),
        (295, 105, "OR"),
        (74, 130, "16"), (95, 130, "a)"), (115, 130, "Describe fourth module part a."), (520, 130, "7"),
        (95, 152, "b)"), (115, 152, "Describe fourth module part b."), (520, 152, "7"),
        (250, 800, "Page 2 of 2"),
    ]
    pdf = _make_pdf(tmp_path / "noisy_modules.pdf", [page1, page2])
    parsed, validation = parse_and_validate(str(pdf))
    assert validation["valid"], validation
    part_b = [s for s in parsed["specs"] if s.section == "Part B"]
    assert sorted({(s.question_number, s.subquestion) for s in part_b}) == [
        (str(q), sub) for q in range(11, 17) for sub in ("a", "b")
    ]
    modules = {}
    for s in part_b:
        modules.setdefault(int(s.question_number), set()).add(s.module_number)
    assert modules == {11: {1}, 12: {1}, 13: {2}, 14: {2}, 15: {3}, 16: {3}}
    # Q13 number inferred from sequence because printed "13" was absent
    q13 = next(s for s in part_b if s.question_number == "13" and s.subquestion == "a")
    assert "question_number_inferred_from_subpart" in q13.review_flags
    # OR alternatives are inferred for module pairs when OCR missed OR twice
    assert all(s.choice_group == "M1-OR" for s in part_b if s.question_number == "12")
    assert all(s.choice_group == "M3-OR" for s in part_b if s.question_number == "16")


def test_overfull_module_rejected(tmp_path):
    lines = _paper_lines()
    for i in range(1, 11):
        y = 220 + (i - 1) * 20
        lines += [(74, y, str(i)), (115, y, f"Define short concept {i}."), (520, y, "3")]
    lines += [
        (280, 450, "PART B"),
        (150, 468, "(Answer any one full question from each module, each carries 14 marks)"),
        (280, 490, "Module 1"),
    ]
    y = 515
    for q in (11, 12, 13):
        lines += [
            (74, y, str(q)), (95, y, "a)"), (115, y, f"Explain concept {q} a."), (520, y, "7"),
            (95, y + 18, "b)"), (115, y + 18, f"Explain concept {q} b."), (520, y + 18, "7"),
        ]
        y += 44
    pdf = _make_pdf(tmp_path / "overfull_module.pdf", [lines])
    parsed, validation = parse_and_validate(str(pdf))
    assert not validation["valid"]
    assert any(issue.startswith("module_too_many_questions") for issue in validation["issues"])


def test_declared_marks_and_noisy_module_parsing_helpers():
    assert _parse_declared_marks("(Answer all questions; each question carries 3 marks)") == 3
    assert _parse_declared_marks("each carries I4 marks") == 14
    assert _parse_declared_marks("each carries IS marks") == 15
    assert _parse_declared_marks("each carries 2O marks") == 20
    assert _match_module_heading("Module!")["value"] is None
    assert _match_module_heading("Modulelll")["value"] == 3
    assert _match_module_heading("Module3")["value"] == 3
    assert _match_module_heading("Module - I")["value"] == 1
    assert _match_module_heading("Model Based Reflex Agents.") is None


def test_garbled_leading_number_and_parenthesized_subparts(tmp_path):
    """Garbled leading question numbers in the scan text layer must not skew
    the body-column estimate, and '(a)'/'(b)' subparts must still split."""
    lines = _paper_lines()
    for i in range(1, 11):
        y = 220 + (i - 1) * 20
        lines += [(74, y, str(i)), (115, y, f"Define short concept {i}."), (520, y, "3")]
    lines += [
        (280, 450, "PART B"),
        (150, 468, "(Answer any one full question from each module, each carries 14 marks)"),
        (280, 490, "Module I"),
        (74, 515, "t1"), (95, 515, "(a)"), (120, 515, "Explain first question part a."), (520, 515, "6"),
        (95, 538, "(b)"), (120, 538, "Explain first question part b."), (520, 538, "8"),
        (295, 560, "OR"),
        (74, 585, "l2"), (95, 585, "(a)"), (120, 585, "Describe second question part a."), (520, 585, "7"),
        (95, 608, "(b)"), (120, 608, "Describe second question part b."), (520, 608, "7"),
        (250, 800, "Page 1 of 1"),
    ]
    pdf = _make_pdf(tmp_path / "garbled_col.pdf", [lines])
    parsed, validation = parse_and_validate(str(pdf))
    assert validation["valid"], validation
    part_b = [s for s in parsed["specs"] if s.section == "Part B"]
    keys = [(s.question_number, s.subquestion, s.marks) for s in part_b]
    assert keys == [
        ("11", "a", 6), ("11", "b", 8),
        ("12", "a", 7), ("12", "b", 7),
    ]
    assert all(s.choice_group == "M1-OR" for s in part_b if s.question_number == "12")


def test_marks_sum_mismatch_flag_detected():
    parsed = {
        "specs": [
            _spec("Part B", "11", "a", "Explain first concept in detail.", 6, 1),
            _spec("Part B", "11", "b", "Explain second concept in detail.", 5, 1),
        ],
        "declared_section_marks": {"Part B": 14},
        "sections_with_modules": ["Part B"],
        "parse_issues": [],
    }
    val = validate_extraction(parsed)
    assert any(f.startswith("marks_sum_mismatch:Part B:11:11!=14") for f in val["flags"])
