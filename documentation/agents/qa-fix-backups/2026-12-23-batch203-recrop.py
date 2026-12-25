"""Batch 203: re-crop page_fallback snippets for Q22576, Q23168, Q23494.

Run from the project root with .venv/bin/python. Overwrites the snippet PNGs
in place; the version query string in question_figures.file_path is bumped to
the new file mtime. Rows before the change are in
2026-12-23-batch203-figures-before.txt.
"""
import os
import pymupdf

JOBS = [
    # paper, pdf, page index (0-based), clip rect in PDF points, output
    (1448, "data/raw/archive/mechatronics/s6/mr308/2022-may-3789.pdf", 0,
     pymupdf.Rect(90, 402, 585, 472),
     "data/extracted-figures/snippets/paper-1448/q22576.png"),
    (1480, "data/raw/archive/ai-ds/s5/adt301/2026-june-4393.pdf", 2,
     pymupdf.Rect(40, 270, 560, 742),
     "data/extracted-figures/snippets/paper-1480/q23168.png"),
    (1495, "data/raw/archive/cse-cyber-security/s4/mat256/2026-january-1602.pdf", 3,
     pymupdf.Rect(40, 95, 565, 222),
     "data/extracted-figures/snippets/paper-1495/q23494.png"),
]

for pid, pdf, pidx, clip, out in JOBS:
    doc = pymupdf.open(pdf)
    pix = doc[pidx].get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=clip, alpha=False)
    tmp = out + ".tmp.png"
    pix.save(tmp)
    os.replace(tmp, out)
    print(pid, out, pix.width, pix.height, int(os.stat(out).st_mtime))
