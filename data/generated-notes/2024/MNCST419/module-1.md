# Mathematics for Machine Learning (MNCST419) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the linear-algebra toolkit for machine learning: solving linear systems, vector spaces and orthogonality, then matrix decompositions - eigenvalues, Cholesky, diagonalization, SVD and low-rank approximation.

## Systems of linear equations
- Matrix form Ax = b; the system is consistent iff rank(A) = rank([A|b]).
- Gaussian elimination reduces to row-echelon form; back-substitution gives the solution.
- Unique solution when A has full column rank; infinitely many with free variables; none when inconsistent.
- The homogeneous system Ax = 0 always has x = 0, and non-trivial solutions when rank(A) < n.
**Exam tip:** Always compare ranks before claiming a solution exists.

## Vector spaces: independence, basis and rank
- A vector space is closed under addition and scalar multiplication and contains a zero vector and inverses.
- Vectors are linearly independent if only the trivial combination gives zero.
- A basis is an independent spanning set; its size is the dimension.
- Rank = dimension of the column space = dimension of the row space; rank + nullity = number of columns.

## Linear mappings
- L is linear if L(αu + βv) = αL(u) + βL(v).
- Kernel and image describe what L collapses and what it reaches; rank-nullity connects their dimensions.
- Matrices represent linear maps; a change of basis gives similar matrices B = P⁻¹AP.

## Norms
- p-norms: ||x||_p = (Σ|xi|^p)^(1/p); Euclidean (p = 2), Manhattan (p = 1) and max (p = ∞) are the common cases.
- Properties: non-negativity, positive definiteness, homogeneity and the triangle inequality.
- An inner product induces a norm: ||x|| = √⟨x, x⟩.

## Inner products, lengths, distances, angles and orthogonality
- ⟨x, y⟩ = xᵀy is symmetric, bilinear and positive definite.
- Length ||x|| = √⟨x,x⟩; distance d(x, y) = ||x - y||.
- Angle: cos θ = ⟨x, y⟩/(||x|| ||y||); x and y are orthogonal when ⟨x, y⟩ = 0.

## Orthonormal basis, orthogonal complement and projection
- Orthonormal basis: ⟨b_i, b_j⟩ = δ_ij; coordinates are x = Σ⟨x, b_i⟩ b_i.
- Orthogonal complement U^⊥: every vector orthogonal to every vector of U.
- Orthogonal projection onto U: π_U(x) = Σ⟨x, b_i⟩ b_i for an orthonormal basis; matrix P = BBᵀ with orthonormal columns B.
- Gram-Schmidt turns any basis into an orthonormal one.

## Determinant and trace
- det(A) = product of eigenvalues; det(AB) = det(A)det(B); det(A) = 0 iff A is singular.
- tr(A) = sum of eigenvalues = sum of diagonal entries; tr(AB) = tr(BA).

## Eigenvalues and eigenvectors
- Av = λv; roots of the characteristic polynomial det(A - λI) = 0.
- Real symmetric matrices have real eigenvalues and orthogonal eigenvectors.
- A matrix is diagonalizable iff it has a full set of independent eigenvectors.

## Cholesky decomposition
- For symmetric positive definite A: A = LLᵀ with L lower triangular.
- Algorithm: l_ii = √(a_ii - Σ l_ik²); l_ji = (a_ji - Σ l_jk l_ik)/l_ii.
- Roughly half the cost of LU; used for efficient solving and in Gaussian-process models.

## Eigen decomposition, diagonalization and SVD
- A = PDP⁻¹ with eigenvector columns P and diagonal eigenvalues D; symmetric A gives A = QΛQᵀ.
- SVD: A = UΣVᵀ with singular values σ_i = √λ_i(AᵀA) ≥ 0 and orthogonal U, V.
- Rank equals the number of nonzero singular values; the condition number is σmax/σmin.
- SVD underpins least squares, the pseudoinverse, compression and PCA.

## Matrix approximation
- Eckart-Young theorem: the best rank-k approximation in Frobenius norm is A_k = Σ_{i≤k} σ_i u_i v_iᵀ.
- Low-rank approximation underlies image compression and latent semantic analysis.

## Quick self-check
1. When is Ax = b consistent? → When rank(A) = rank([A|b]).
2. What is the Eckart-Young result? → The truncated SVD gives the best rank-k approximation in Frobenius norm.
3. What does a Cholesky factor require of A? → Symmetric positive definiteness.
