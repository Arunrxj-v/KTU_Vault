"""Batch 206: re-crop the page_fallback snippet for Q24074 (MAT204 paper 1521 p3).

Printed 18 a) (7 m) and 18 b) (7 m) are both stored in row 24074, so the
snippet must cover both parts. Old fallback band showed only 18 a).
Overwrites the snippet PNG in place; the version query string in
question_figures.file_path is bumped to the new file mtime.
Before-state: qa-fix-backups/2026-12-23-batch206-figures-before.txt
"""
import os
import pymupdf

PDF = "data/raw/archive/cse-cyber-security/s4/mat204/2026-january-1600.pdf"
OUT = "data/extracted-figures/snippets/paper-1521/q24074.png"
CLIP = pymupdf.Rect(15, 261, 585, 334)  # 18 a) through 18 b), before Module -5
PAGE = 2  # page 3, 0-based

doc = pymupdf.open(PDF)
pix = doc[PAGE].get_pixmap(matrix=pymupdf.Matrix(2, 2), clip=CLIP, alpha=False)
tmp = OUT + ".tmp.png"
pix.save(tmp)
os.replace(tmp, OUT)
print(OUT, pix.width, pix.height, int(os.stat(OUT).st_mtime))
