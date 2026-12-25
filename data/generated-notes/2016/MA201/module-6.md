# Linear Algebra and Complex Analysis (MA201) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module treats the matrix eigenvalue problem: computing eigenvalues and eigenvectors, properties of symmetric, skew-symmetric and orthogonal matrices, diagonalization, and quadratic forms with the principal axis theorem. These ideas are central to vibrations, stability analysis and data methods.

## Determination of eigenvalues and eigenvectors

Eigenvalues \(\lambda\) satisfy

\[ \det(A - \lambda I) = 0, \]

the characteristic equation. For each eigenvalue, eigenvectors solve \((A-\lambda I)x = 0\).

- The characteristic polynomial has degree \(n\), so an \(n\times n\) matrix has \(n\) eigenvalues counted with multiplicity.
- Eigenvalues may be repeated; eigenvectors from distinct eigenvalues are linearly independent.
- Example: \(A = \begin{pmatrix}2&1\\1&2\end{pmatrix}\) gives \((2-\lambda)^2-1=0\), so \(\lambda=3,1\) with eigenvectors \((1,1)^T\) and \((1,-1)^T\).

**Exam tip:** Always check your eigenvector by substituting back into \(Ax=\lambda x\).

## Eigenspace

The eigenspace of \(\lambda\) is the null space of \(A-\lambda I\):

\[ E_\lambda = \{x : (A-\lambda I)x = 0\}. \]

- Its dimension is at least 1 for each eigenvalue, and at most the algebraic multiplicity.
- If dimension equals multiplicity for every eigenvalue, the matrix is diagonalizable.
- Defective matrices (e.g. \(\begin{pmatrix}1&1\\0&1\end{pmatrix}\)) have too few eigenvectors.

## Symmetric, skew-symmetric and orthogonal matrices

- **Symmetric** (\(A^T=A\)): real eigenvalues and orthogonal eigenvectors; always diagonalizable by an orthogonal matrix.
- **Skew-symmetric** (\(A^T=-A\)): eigenvalues are zero or purely imaginary; diagonal entries are zero.
- **Orthogonal** (\(A^TA=I\)): eigenvalues have modulus 1; it preserves lengths and angles, and \(\det A = \pm1\).

These properties are stated without proof in the course, but they are frequently used in exam questions.

## Basis of eigenvectors, similar matrices and diagonalization

- If \(A\) has \(n\) linearly independent eigenvectors, they form a basis of \(\mathbb{R}^n\).
- \(B = P^{-1}AP\) is **similar** to \(A\); similar matrices have the same eigenvalues and characteristic polynomial.
- \(A\) is **diagonalizable** if \(A = PDP^{-1}\) with \(D\) diagonal and \(P\) the eigenvector matrix.

To diagonalize: find all eigenvalues, find a full set of eigenvectors, form \(P\), and compute \(D = P^{-1}AP\).

**Exam tip:** If the number of eigenvectors is less than \(n\), say explicitly that the matrix is not diagonalizable.

## Quadratic forms and the principal axis theorem

A quadratic form is \(Q(x) = x^T A x\) with \(A\) symmetric.

- The eigenvalues of \(A\) classify the form: all positive → positive definite; mixed signs → indefinite; zero eigenvalue → degenerate.
- The **principal axis theorem** (without proof) says a symmetric \(A\) can be orthogonally diagonalized: \(A = QDQ^T\), so \(Q(x) = \sum \lambda_i y_i^2\) in rotated coordinates \(y = Q^T x\).
- This removes cross terms (the "principal axes") and is the basis of conic classification.

## Quick self-check

1. **How are eigenvalues found?** By solving \(\det(A-\lambda I)=0\).
2. **Which matrices are always orthogonally diagonalizable?** Real symmetric matrices.
3. **What does the principal axis theorem state?** A quadratic form can be reduced to a sum of squares by an orthogonal change of variables.
