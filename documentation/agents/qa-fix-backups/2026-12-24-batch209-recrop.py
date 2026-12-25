"""Batch 209: re-crop page_fallback snippets for Q25131, Q25132, Q25134, Q25140, Q25288.

Run from the project root with .venv/bin/python. Overwrites the snippet PNGs
in place; the version query string in question_figures.file_path is bumped to
the new file mtime. Before-state: 2026-12-24-batch209-figures-before.txt.
"""
import os
import pymupdf

JOBS = [
    # paper, pdf, page index (0-based), clip rect in PDF points, output
    (1569, "data/raw/archive/cse-cyber-security/s4/mat202/2026-january-1599.pdf", 1,
     pymupdf.Rect(50, 548, 540, 690),
     "data/extracted-figures/snippets/paper-1569/q25131.png"),
    (1569, "data/raw/archive/cse-cyber-security/s4/mat202/2026-january-1599.pdf", 1,
     pymupdf.Rect(50, 570, 540, 690),
     "data/extracted-figures/snippets/paper-1569/q25132.png"),
    (1569, "data/raw/archive/cse-cyber-security/s4/mat202/2026-january-1599.pdf", 2,
     pymupdf.Rect(45, 70, 540, 248),
     "data/extracted-figures/snippets/paper-1569/q25134.png"),
    (1569, "data/raw/archive/cse-cyber-security/s4/mat202/2026-january-1599.pdf", 2,
     pymupdf.Rect(45, 640, 540, 710),
     "data/extracted-figures/snippets/paper-1569/q25140.png"),
    (1576, "data/raw/archive/ai-ds/s6/ait362/2025-december-164.pdf", 2,
     pymupdf.Rect(70, 242, 545, 302),
     "data/extracted-figures/snippets/paper-1576/q25288.png"),
]

for pid, pdf, pidx, clip, out in JOBS:
    doc = pymupdf.open(pdf)
    pix = doc[pidx].get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=clip, alpha=False)
    tmp = out + ".tmp.png"
    pix.save(tmp)
    os.replace(tmp, out)
    print(pid, out, pix.width, pix.height, int(os.stat(out).st_mtime))
