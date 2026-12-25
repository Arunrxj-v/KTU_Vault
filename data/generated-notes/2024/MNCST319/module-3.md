# Python for Artificial Intelligence (MNCST319) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module equips you with the numerical and visual computing stack: NumPy for arrays, matrices, random numbers and linear algebra, Matplotlib for plots with ticks, labels and legends, and Seaborn for statistical visualisation.

## NumPy basics: creating arrays
```python
import numpy as np
a = np.array([1, 2, 3])
m = np.zeros((2, 3)); o = np.ones(4); r = np.arange(0, 10, 2)
l = np.linspace(0, 1, 5); e = np.eye(3)
```
- ndarrays are homogeneous, fixed-type and support vectorised operations.
- Key attributes: shape, dtype, ndim, size.
- Arrays are created from lists, ranges, zeros/ones, random generators or files.

## Arithmetic and broadcasting
- Element-wise operations: a + 1, a * 2, np.sqrt(a), a ** 2.
- **Broadcasting** stretches compatible shapes: (2,3) + (3,) adds the row vector to each row; rules compare shapes from the right, dimensions must be equal or 1.
- Aggregations: a.sum(), a.mean(), a.std(), with axis=0 (columns) or axis=1 (rows).
- Comparisons return boolean arrays used for masking: a[a > 2].

## Slicing and indexing
- `a[1:4]`, `a[::2]`, negative indices.
- 2-D: `m[0, 1]`, `m[:, 0]` (first column), `m[0:2, 1:]` (submatrix).
- Slices are views sharing memory - modifying a slice changes the original; use `.copy()` to avoid that.
- Fancy indexing with arrays: `a[[0, 2]]`; boolean masks: `m[m > 0]`.

## Matrix operations
- Element-wise vs matrix product: `m * n` is the Hadamard product; `m @ n` or np.dot is the matrix product.
- Transpose `m.T`, reshape `m.reshape(3, 2)`, concatenate with np.vstack/np.hstack.
- Determinant `np.linalg.det`, inverse `np.linalg.inv`, identity `np.eye`.
```python
A = np.array([[2, 1], [1, 3]]); B = np.array([[1], [2]])
print(A @ B)
```

## Random numbers and linear algebra: solving systems
```python
rng = np.random.default_rng(42)
r = rng.random((2, 3)); n = rng.normal(0, 1, 100); ints = rng.integers(1, 10, 5)
x = np.linalg.solve(A, b)                  # solves A x = b
x2 = np.linalg.lstsq(A, b, rcond=None)[0]  # least squares
```
- Seeding makes results reproducible.
- `np.linalg.solve` is exact for square non-singular systems and far better than `inv(A) @ b`.
- For a system such as x₁ - 2x₂ + 9x₃ + 13x₄ = 1, ..., build A and b as arrays and call solve.

## Matplotlib basics: plots, ticks, labels, legends
```python
import matplotlib.pyplot as plt
x = np.linspace(0, 2*np.pi, 100)
plt.plot(x, np.sin(x), label="sin")
plt.xlabel("x"); plt.ylabel("y"); plt.title("Sine")
plt.xticks([0, np.pi, 2*np.pi], ["0", "π", "2π"])
plt.legend(); plt.grid(True); plt.show()
```
- `plot` draws lines; `figure` controls size; `savefig` writes output files.
- Ticks set positions and labels; axis labels and titles explain the plot; the legend identifies series from their labels.
- Subplots: `fig, ax = plt.subplots()`.

## Plot types: line, scatter, bar, pie, sine and sigmoid
```python
plt.scatter(x, y)
plt.bar(categories, values)
plt.pie(values, labels=categories, autopct="%1.1f%%")
s = 1 / (1 + np.exp(-x))   # sigmoid
plt.plot(x, s)
```
- Line: trends; scatter: relation between two variables; bar: categorical comparison; pie: parts of a whole; sine and sigmoid show periodic and S-shaped patterns.

## Seaborn basics
```python
import seaborn as sns
sns.histplot(data, kde=True)
sns.scatterplot(data=df, x="a", y="b", hue="class")
sns.heatmap(corr, annot=True, cmap="coolwarm")
```
- Seaborn works directly with DataFrames and adds statistical defaults (hue grouping, KDE, regression lines via lmplot/regplot).

## Quick self-check
1. What is broadcasting? - Element-wise operations on arrays of compatible, stretched shapes.
2. How do you solve A x = b numerically? - `np.linalg.solve(A, b)`.
3. What does `plt.legend()` show? - Labels of the plotted series, taken from their `label=` arguments.
