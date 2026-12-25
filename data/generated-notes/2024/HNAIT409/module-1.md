# Mathematics For Intelligent Computing Systems (HNAIT409) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Linear algebra is the language of intelligent computing: data are vectors, transformations are matrices, and models are often projections or factorisations. This module reviews vector and matrix operations, rank and eigenvalues, the singular value decomposition, and the norms that measure size and distance.

## Vectors, matrices and operations
- A vector `x ∈ R^n` is an ordered list of numbers; a matrix `A ∈ R^{m×n}` maps `R^n` to `R^m`.
- Products: dot product `x^T y = Σ x_i y_i`, matrix product `(AB)_{ij} = Σ_k A_{ik} B_{kj}`.
- Transpose, inverse (`A A^-1 = I`), trace and determinant are the standard operations.
- A matrix is orthogonal if `Q^T Q = I`; it preserves lengths and angles.

**Exam tip:** Matrix multiplication is associative but not commutative - `AB ≠ BA` in general.

## Rank, linear independence and systems
The column rank is the dimension of the column space; `rank(A)` equals the number of linearly independent rows or columns.

- `A x = b` is consistent iff `rank(A) = rank([A b])`.
- If `A` is `n x n` with full rank, the solution is unique: `x = A^-1 b`.
- If `rank(A) < n`, solutions are a particular solution plus the null space.

The four fundamental subspaces - column space, row space, null space and left null space - explain the solvability structure.

**Exam tip:** A square matrix is invertible exactly when its rank is full, equivalently when its columns are independent.

## Eigenvalues and eigenvectors
For `A v = λ v`, solve `det(A - λI) = 0` for the eigenvalues and substitute back for eigenvectors.

- Symmetric matrices have real eigenvalues and orthogonal eigenvectors.
- Positive definite matrices (`x^T A x > 0` for all nonzero `x`) have positive eigenvalues and appear in optimisation as Hessians.
- Diagonalisation: `A = V Λ V^-1` when there are enough independent eigenvectors.

**Exam tip:** Trace equals the sum of eigenvalues; determinant equals their product - quick sanity checks in exams.

## Singular value decomposition
Any real `m x n` matrix factors as:

`A = U Σ V^T`

where `U` and `V` are orthogonal and `Σ` holds nonnegative singular values `σ_1 ≥ σ_2 ≥ ... ≥ 0`. The `σ_i` are the square roots of the eigenvalues of `A^T A`.

Applications: low-rank approximation (keep the largest `k` singular values), pseudoinverse, principal component analysis and compression.

**Exam tip:** SVD works for any matrix, square or not - eigen-decomposition does not. That is its main advantage.

## Norms and distances
A norm measures vector size: `L1 = Σ|x_i|`, `L2 = sqrt(Σ x_i^2)`, `L∞ = max|x_i|`. The `L2` norm induces the Euclidean distance used everywhere in machine learning.

**Exam tip:** Regularisation relates directly to norms - `L1` promotes sparsity, `L2` shrinks weights smoothly.

## Quick self-check
1. When is `A x = b` solvable? When `rank(A) = rank([A b])`.
2. What are the singular values? Square roots of the eigenvalues of `A^T A`.
3. Which norm encourages sparse solutions? The `L1` norm.
