"""Batch 210: re-crop page_fallback snippets for 8 questions across papers 1578, 1581, 1588.

Run from the project root with .venv/bin/python. Overwrites the snippet PNGs in
place; question_figures.file_path is updated with a new version query string by
2026-12-24-batch210-figure-db.sql. Before-state: 2026-12-24-batch210-figures-before.txt.
"""
import os
import pymupdf

JOBS = [
    # Q25342: CET204 p3 printed 19 a) (10 m) + stress-element diagram; stops before 19 b) (y 727)
    ("data/raw/archive/ce/s4/cet204/2026-january-644.pdf", 2,
     pymupdf.Rect(15, 504, 585, 714),
     "data/extracted-figures/snippets/paper-1578/q25342.png"),
    # Q25391: ECT203 p1 printed 11.a (8 m) + 11.b (6 m); stops before 12.a (y 582)
    ("data/raw/archive/ece/s3/ect203/2026-june-4581.pdf", 0,
     pymupdf.Rect(15, 517, 585, 576),
     "data/extracted-figures/snippets/paper-1581/q25391.png"),
    # Q25394: ECT203 p2 printed 15.a (8 m) + 15.b (6 m)
    ("data/raw/archive/ece/s3/ect203/2026-june-4581.pdf", 1,
     pymupdf.Rect(15, 162, 585, 221),
     "data/extracted-figures/snippets/paper-1581/q25394.png"),
    # Q25395: ECT203 p2 printed 17 (14 m)
    ("data/raw/archive/ece/s3/ect203/2026-june-4581.pdf", 1,
     pymupdf.Rect(15, 283, 585, 319),
     "data/extracted-figures/snippets/paper-1581/q25395.png"),
    # Q25396: ECT203 p2 printed 19.a (10 m) with 7400 NAND totem-pole circuit
    ("data/raw/archive/ece/s3/ect203/2026-june-4581.pdf", 1,
     pymupdf.Rect(15, 396, 585, 662),
     "data/extracted-figures/snippets/paper-1581/q25396.png"),
    # Q25519: CET402 p2 printed 4 a) text continuation (bar bending schedule data)
    ("data/raw/archive/ce/s8/cet402/2026-september-4444.pdf", 1,
     pymupdf.Rect(15, 190, 585, 278),
     "data/extracted-figures/snippets/paper-1588/q25519.png"),
    # Q25520: CET402 p2 SECTION A-A cross-section sketch of the beam
    ("data/raw/archive/ce/s8/cet402/2026-september-4444.pdf", 1,
     pymupdf.Rect(15, 270, 585, 400),
     "data/extracted-figures/snippets/paper-1588/q25520.png"),
    # Q25526: CET402 p3 Q6 b) road earthwork question with full station table and "of 1 in 200" note
    ("data/raw/archive/ce/s8/cet402/2026-september-4444.pdf", 2,
     pymupdf.Rect(90, 444, 560, 752),
     "data/extracted-figures/snippets/paper-1588/q25526.png"),
]

for pdf, pidx, clip, out in JOBS:
    doc = pymupdf.open(pdf)
    pix = doc[pidx].get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=clip, alpha=False)
    tmp = out + ".tmp.png"
    pix.save(tmp)
    os.replace(tmp, out)
    print(out, pix.width, pix.height, int(os.stat(out).st_mtime))
