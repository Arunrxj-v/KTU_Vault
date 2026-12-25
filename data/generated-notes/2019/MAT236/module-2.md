# Mathematics For Artificial Intelligence (MAT236) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Matrices store data, define transformations and expose structure. This module covers determinants and rank, matrix inversion and the eigenvalue problem, inner products with projections, and two factorizations that matter in machine learning: SVD and Cholesky.

## Determinants and rank

- det(A) is a scalar encoding volume scaling and invertibility; det(AB) = det A det B, det(A^T) = det A.
- Row operations: swapping rows changes the sign; adding a multiple of a row leaves it unchanged; multiplying a row by c multiplies the determinant by c.
- Expanding along a row or using elimination to triangular form gives an efficient hand computation.
- **Rank** = number of nonzero rows in echelon form = dimension of the column space = number of nonzero singular values. It measures the effective information content of a matrix.

**Past KTU question:** Compute the determinant efficiently.

**Past KTU question:** Find the rank of the matrix A.

## Matrix inverse and the eigenvalue problem

A square matrix is invertible iff det(A) ≠ 0. Compute A^{-1} by Gauss-Jordan reduction of [A|I] to [I|A^{-1}], or via the adjugate: A^{-1} = adj(A)/det(A).

Eigenvalues solve the characteristic equation det(A − λI) = 0; the **spectrum** is the set of eigenvalues. For each λ, eigenvectors satisfy (A − λI)x = 0. Useful checks: trace(A) = Σλi and det(A) = Πλi. Eigen-decomposition A = PDP^{-1} (symmetric: A = QΛQ^T) powers PCA and stability analysis.

**Past KTU question:** Determine the inverse of the matrix A, if possible.

**Past KTU question:** Find the spectrum of A.

## Inner products, angles, distances and projections

For x, y ∈ R^n: ⟨x, y⟩ = x^T y, ||x|| = √⟨x, x⟩.

- Angle: cos θ = ⟨x, y⟩ / (||x|| ||y||).
- Distance: d(x, y) = ||x − y|| = √⟨x−y, x−y⟩.
- Orthogonal projection of y onto the subspace spanned by the columns of U (linearly independent):

  proj = U(U^T U)^{-1}U^T y.

The residual y − proj is orthogonal to the subspace, which is exactly the least-squares principle.

**Past KTU question:** Find the angle between x = (−2, −3, 4, −1) and y = (1, 2, 3, −5) in R4.

**Past KTU question:** Find the distance between vectors using the inner product ⟨x, y⟩ = x^T y.

**Past KTU question:** Find the orthogonal projection of y = (1, 2, 3) into the subspace spanned by u1 = (2, 5, −1) and u2 = (−2, 1, 1).

## SVD and Cholesky factorization

**Singular value decomposition:** any m×n matrix satisfies A = UΣV^T, where U and V are orthogonal and Σ is diagonal with singular values σ1 ≥ σ2 ≥ ... ≥ 0 = √(eigenvalues of A^T A). Uses: low-rank approximation (keep top k), PCA, pseudoinverse, recommender systems.

**Cholesky factorization:** for symmetric positive definite A, A = LL^T with L lower triangular:

l_jj = √(a_jj − Σ_{k<j} l_jk²),  l_ij = (a_ij − Σ_{k<j} l_ik l_jk)/l_jj.

It is roughly half the work of LU and is used to solve normal equations and to sample multivariate Gaussians.

**Past KTU question:** Find the singular value decomposition of A.

**Past KTU question:** Construct a Cholesky decomposition of a symmetric positive definite 3×3 matrix.

## Quick self-check

1. How are rank and invertibility related for a square matrix? - A is invertible iff rank(A) = n iff det(A) ≠ 0.
2. What does the spectrum of a matrix mean? - The set of its eigenvalues.
3. What is the projection formula onto a subspace? - U(U^TU)^{-1}U^Ty for a basis U.
