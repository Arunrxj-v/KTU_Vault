# Advanced Computational Techniques and Optimization (CE473) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Numerical methods give approximate solutions to engineering problems that cannot be solved exactly. This module covers the sources of numerical error and the direct and iterative solution of linear systems, including the eigenvalue problem central to structural and vibration analysis.

## Errors in numerical methods
- **Absolute error:** |true value - approximate value|.
- **Relative error:** absolute error / true value.
- **Truncation error:** from cutting an infinite series (e.g., Taylor series) after a finite number of terms.
- **Round-off error:** from representing real numbers with limited digits; grows with repeated arithmetic.
- **Significant digits and chopping/rounding:** loss of significance occurs when subtracting nearly equal numbers.
- Errors propagate through a computation; an algorithm is stable when small input errors cause small output errors.

**Past KTU question:** Explain the errors in numerical methods.

**Exam tip:** always mention both truncation and round-off error, and illustrate each with a formula or example.

## Gauss elimination
Direct solution by forward elimination followed by back-substitution, with partial pivoting for stability.

Example system:
3x1 + x2 + x3 = 4
x1 + 4x2 - x3 = -5
x1 + x2 - 6x3 = -12

Eliminate x1 from rows 2 and 3, then eliminate x2 from row 3, then back-substitute. The solution is x1 = 1, x2 = -1, x3 = 2 (verify by substitution).

**Past KTU question:** Solve the equation by Gauss elimination method.

Key points: partial pivoting swaps rows to put the largest element in the pivot position; computational cost is about n³/3 operations.

## Gauss-Seidel iterative method
An iterative method for diagonally dominant systems, using the latest available values as soon as they are computed.

Example:
8x - 3y + 2z = 20
4x + 11y - z = 33
6x + 3y + 12z = 35

Iteration formulas:
x = (20 + 3y - 2z)/8
y = (33 - 4x + z)/11
z = (35 - 6x - 3y)/12

Start with x = y = z = 0 and iterate until the change is small (the solution is x = 2, y = 3, z = 1).

**Past KTU question:** Solve the following system of equations using Gauss-Seidel method.

Key points: convergence is guaranteed for strictly diagonally dominant systems; it usually converges faster than Jacobi iteration.

**Exam tip:** show a table of iterations with x, y, z per iteration; 3-4 iterations usually earn full method marks.

## Eigenvalue problems
For a matrix A, eigenvalues satisfy det(A - λI) = 0 and eigenvectors satisfy (A - λI)x = 0.

- The **power method** finds the dominant eigenvalue: iterate y = A x, normalise, and the ratio of successive norms converges to λmax.
- Characteristic polynomial methods suit small matrices.
- Eigenvalues are important for buckling and vibration analysis of structures.

**Past KTU question:** Find the largest eigenvalue and corresponding eigenvector of the given matrix.

## Quick self-check
1. Distinguish truncation and round-off error.
   - Truncation comes from approximating an infinite process by a finite one; round-off comes from finite-precision arithmetic.
2. When does Gauss-Seidel converge?
   - For strictly diagonally dominant matrices (and many others in practice).
3. What does the power method compute?
   - The dominant eigenvalue and its eigenvector of a matrix.
