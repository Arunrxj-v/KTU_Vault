# Computational Methods For Engineers (221TME100) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Solving linear systems is the workhorse of engineering computation - it underpins structural analysis, circuits, numerical integration and optimisation. This module covers direct elimination methods, iterative alternatives and the conditioning issues that decide whether a computed answer can be trusted.

## Linear systems and their properties
A linear system is `A x = b` with `A` an `n x n` matrix. It has a unique solution when `A` is nonsingular (`det A != 0`).

- Diagonal, triangular and tridiagonal systems have special cheap solutions.
- Symmetric positive definite systems admit Cholesky factorisation `A = L L^T`.
- Many engineering matrices are sparse and banded, so exploit structure.

**Exam tip:** Count operations: naive Gaussian elimination is `O(n^3)`; exploiting bandwidth can bring it to `O(n)`.

## Gaussian elimination and LU factorisation
Gaussian elimination reduces `A` to upper triangular form by row operations, followed by back substitution.

Pivoting is essential for stability:
- partial pivoting: swap rows using the largest pivot in the column
- full pivoting: also swap columns (rare in practice)

LU decomposition stores the elimination as `A = L U`, so repeated solves with different right-hand sides reuse the factors. For a tridiagonal system, the Thomas algorithm is a fast special case.

Tiny example (`2x2`):
`2x + y = 5`, `x - y = 1` -> eliminate `x` -> `3y = 3` -> `y = 1`, `x = 2`.

**Exam tip:** Why pivot? Without it, a zero or tiny pivot causes division by zero or amplifies round-off.

## Iterative methods
For large sparse systems, iteration can beat elimination.

Jacobi updates each unknown from old values:

`x_i^(k+1) = (b_i - Σ_{j≠i} a_ij x_j^(k)) / a_ii`

Gauss-Seidel uses the newest values immediately, generally converging faster. Successive over-relaxation (SOR) adds an acceleration factor `ω`.

For a diagonally dominant matrix (`|a_ii| > Σ_{j≠i} |a_ij|`), both methods are guaranteed to converge.

**Exam tip:** State convergence conditions: strict diagonal dominance is the standard sufficient condition in exam answers.

## Conditioning and stability
The condition number `cond(A) = ||A|| ||A^-1||` measures sensitivity to perturbation. A large condition number means small input errors can produce large solution errors.

- Relative error in `x` can be amplified by roughly `cond(A)`.
- Ill-conditioned matrices make even stable algorithms return inaccurate answers.
- Residual `r = b - A x` measures how well `x` satisfies the system, not how close it is to the true solution.

**Exam tip:** A small residual with a large error is possible exactly when the system is ill-conditioned - a classic exam distinction.

## Quick self-check
1. Why is partial pivoting used? To avoid small or zero pivots and reduce round-off magnification.
2. When do Jacobi and Gauss-Seidel converge? For diagonally dominant (and certain other) matrices.
3. What does a large condition number imply? High sensitivity of the solution to input and rounding errors.
