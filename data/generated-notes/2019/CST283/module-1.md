# Python For Machine Learning (CST283) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Machine learning in Python rests on three tools: the language itself, NumPy for numerical arrays, and Pandas for tabular data. This module covers the essentials of each and the notebook workflow used for experiments.

## Python Essentials

- Python is dynamically typed and uses indentation to define blocks.
- Core types: int, float, str, bool, list, tuple, dict and set; operators include arithmetic, comparison and logical.
- Control flow: `if`/`elif`/`else`, `for` and `while`; functions are defined with `def` and may return values.
- List comprehensions `[f(x) for x in xs if cond]` give concise transformations; modules are imported with `import numpy as np`.

**Exam tip:** Show a short function and a comprehension - they demonstrate idiomatic Python in very little space.

## NumPy

**Definition:** NumPy provides the n-dimensional array (`ndarray`) and fast vectorized numerical operations.

- An array has a shape, dtype and elements accessed by indexing and slicing; `np.array([[1,2],[3,4]])` has shape (2, 2).
- Vectorization applies operations element-wise without Python loops; broadcasting stretches compatible shapes, e.g. a (3,4) array plus a (4,) vector.
- Useful functions: `np.mean`, `np.std`, `np.dot`, `np.linspace`, `np.reshape`, and boolean masking `a[a > 0]`.
- Performance matters: a vectorized operation is typically far faster than an equivalent Python loop.

**Exam tip:** Explain broadcasting with a small example and give the memory/speed reason to prefer arrays over lists.

## Pandas

**Definition:** Pandas provides labelled data structures - `Series` (1-D) and `DataFrame` (2-D) - for data manipulation.

- Reading data: `pd.read_csv`, `pd.read_excel`; inspection with `.head()`, `.info()`, `.describe()`.
- Selection: `df['col']`, `.loc` (label-based) and `.iloc` (position-based); filtering with boolean conditions.
- Grouping and aggregation: `df.groupby('key')['value'].mean()`.
- Missing data: `isna()`, `dropna()`, `fillna()`; merging with `pd.merge`.

**Exam tip:** Distinguish `.loc` from `.iloc` - a favourite short-answer question.

## Notebook Workflow

- Jupyter notebooks mix code, output and explanation in cells, ideal for exploratory ML work.
- Best practice: keep cells small, restart-and-run-all before sharing, and move reusable code into modules.

**Exam tip:** Mention reproducibility - fixed random seeds and clean sessions.

## Quick self-check

1. What is broadcasting? (Extending shapes so element-wise operations work between arrays of different but compatible shapes.)
2. Difference between `.loc` and `.iloc`? (`.loc` selects by label; `.iloc` by integer position.)
3. Why prefer NumPy arrays to Python lists for numerics? (Vectorized operations are faster and use less memory.)
