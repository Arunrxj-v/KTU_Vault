"""Batch 211: re-crop page_fallback snippets for EC363 paper 1599 (Q25760, Q25762, Q25765).

Run from the project root with .venv/bin/python. Overwrites the snippet PNGs in
place; question_figures.file_path is updated by 2026-12-24-batch211-figure-db.sql.
Before-state: 2026-12-24-batch211-figures-before.txt.
"""
import os
import pymupdf

PDF = "data/raw/archive/ece/s5/ec363/2024-june-2617.pdf"
JOBS = [
    # Q25760: p2 printed Q4 a) (7 m) "Find an IBFS ... by LC method" with the full 5x5 table
    # Stops before 4 b) (starts y 419).
    (1, pymupdf.Rect(82, 252, 568, 417),
     "data/extracted-figures/snippets/paper-1599/q25760.png"),
    # Q25762: p2 printed Q4 b) (8 m) "Solve ... using MODI Method" with the full 3x4 table
    # Stops before 5 a) (starts y 560).
    (1, pymupdf.Rect(82, 415, 568, 555),
     "data/extracted-figures/snippets/paper-1599/q25762.png"),
    # Q25765: p3 printed Q6 a) (7 m) "Find the IBFS ... (i) NWC (ii) LC" with the full 3x3 table
    (2, pymupdf.Rect(100, 388, 460, 518),
     "data/extracted-figures/snippets/paper-1599/q25765.png"),
]

for pidx, clip, out in JOBS:
    doc = pymupdf.open(PDF)
    pix = doc[pidx].get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=clip, alpha=False)
    tmp = out + ".tmp.png"
    pix.save(tmp)
    os.replace(tmp, out)
    print(out, pix.width, pix.height, int(os.stat(out).st_mtime))
