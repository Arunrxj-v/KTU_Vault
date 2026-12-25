# MATHEMATICS FOR INFORMATION SCIENCE (GAMAT201) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module solves systems of linear equations by Gaussian elimination, measures how much independent information a matrix carries through its rank, and introduces eigenvalues with diagonalisation. These tools underpin everything later in linear algebra and much of data science.

## Linear systems and Gauss elimination
A linear system is written in matrix form Ax = b, where A is m×n, x is n×1 and b is m×1.
```text
x + 2y + z = 4
2x + 5y - z = 1
x +  y + 2z = 3
```
Gaussian elimination applies elementary row operations - swap rows, multiply a row by a nonzero scalar, add a multiple of one row to another - to reduce the augmented matrix [A|b] to a triangular or row echelon form, then back-substitutes.

**Worked reduction (first step):** R2 - 2R1 and R3 - R1 give
```text
[1  2  1 | 4]
[0  1 -3 | -7]
[0 -1  1 | -1]
```
Then R3 + R2: [0 0 -2 | -8], so z = 4, y = -7 + 12 = 5, x = 4 - 10 - 4 = -10.

## Row echelon form and rank
A matrix is in **row echelon form** if each leading nonzero entry is to the right of the one above it and all-zero rows are at the bottom. **Rank** is the number of nonzero rows (or of leading 1s) in the echelon form - equivalently the number of linearly independent rows/columns.

**Fundamental theorem for linear systems (without proof):**
- Ax = b is **consistent** iff rank(A) = rank([A|b]).
- If consistent, it has a **unique solution** iff rank(A) = n (number of unknowns).
- It has **infinitely many solutions** iff rank(A) = rank([A|b]) < n, with n - rank free parameters.
- **Homogeneous** Ax = 0 is always consistent (x = 0) and has nontrivial solutions iff rank(A) < n.

**Example:** if A is 3×3 with rank 2 and rank([A|b]) = 2, the system has infinitely many solutions with one free variable; if rank([A|b]) = 3, it is inconsistent.

## Eigenvalues and eigenvectors
For a square matrix A, λ is an eigenvalue and v ≠ 0 an eigenvector if
  Av = λv, i.e. (A - λI)v = 0.
The characteristic equation is det(A - λI) = 0.

**Example:** A = [[4, 1], [2, 3]]. det(A - λI) = (4-λ)(3-λ) - 2 = λ² - 7λ + 10 = 0, so λ = 5, 2. For λ = 5: (A - 5I)v = 0 gives -x + y = 0 → v = (1, 1). For λ = 2: 2x + y = 0 → v = (1, -2).
Properties: Σλ = trace(A), Πλ = det(A); eigenvectors for distinct eigenvalues are independent.

## Diagonalization
A is diagonalisable if A = PDP⁻¹, where D is diagonal of eigenvalues and P has the corresponding eigenvectors as columns. An n×n matrix with n linearly independent eigenvectors is diagonalisable; symmetric matrices with real eigenvalues are always diagonalisable (orthogonally). Powers become easy: A^k = PD^kP⁻¹, which is why diagonalisation is used in Markov chains, differential equations and PCA.

**Exam tip:** Always show the characteristic polynomial, the eigenvalues, then the eigenvectors; for diagonalisation verify P⁻¹ exists (det P ≠ 0).

## Quick self-check
1. **When is Ax = b inconsistent?** When rank(A) ≠ rank([A|b]).
2. **How do rank and the number of solutions relate for a homogeneous system?** Nontrivial solutions exist iff rank(A) < n, with n - rank free variables.
3. **What two eigenvalue identities help check your answers?** Sum of eigenvalues equals trace, and product equals determinant.
