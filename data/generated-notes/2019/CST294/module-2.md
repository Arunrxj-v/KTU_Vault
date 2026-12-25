# Computational Fundamentals for Machine Learning (CST294) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the geometry of vectors (norms, inner products, angles, orthogonality, projections, Gram-Schmidt) and the core matrix decompositions used throughout machine learning: determinant and trace, eigenvalues and eigenvectors, Cholesky, eigendecomposition, SVD and matrix approximation.

## Norms, inner products and distances
- An **inner product** ⟨x, y⟩ on R^n is symmetric, linear in each argument and positive definite; the dot product xᵀy is the standard one.
- **Norms:** ||x|| measures length - Euclidean (L2) ||x||_2 = √(xᵀx), Manhattan (L1) Σ|x_i|, max (L∞), and the general Lp norm (Σ|x_i|^p)^(1/p); the Mahalanobis norm uses a positive definite matrix.
- **Length and distance:** ||x|| = √⟨x, x⟩, d(x, y) = ||x - y||.
- **Angles:** cos θ = ⟨x, y⟩/(||x||·||y||); x and y are **orthogonal** if ⟨x, y⟩ = 0.

## Orthonormal bases and projections
- A set is orthonormal if each vector has unit length and pairs are orthogonal (u_iᵀu_j = δ_ij); an orthonormal basis (ONB) makes coordinates easy: x = Σ ⟨x, u_i⟩u_i.
- The **orthogonal complement** U⊥ = {v | ⟨v, u⟩ = 0 for all u ∈ U}, with dim U + dim U⊥ = n.
- **Projection onto a line** spanned by b: π(x) = (xᵀb / bᵀb)·b.
- **Projection onto a general subspace** with basis matrix B (columns): π_U(x) = B(BᵀB)^{-1}Bᵀx; if B has orthonormal columns this simplifies to BBᵀx.
- **Gram-Schmidt:** convert independent vectors b1, ..., bk into an ONB: u1 = b1/||b1||; u_j = (b_j - Σ_{i<j} ⟨b_j, u_i⟩u_i)/||...||. In matrix form A = QR with Q orthonormal and R upper triangular.

## Determinant and trace
- det(A) is the signed volume scaling factor: det(AB) = det(A)det(B), det(Aᵀ) = det(A), det(A^{-1}) = 1/det(A); A is invertible iff det(A) ≠ 0.
- For triangular matrices, det = product of diagonal entries.
- tr(A) = Σ a_ii, linear: tr(A + B) = tr(A) + tr(B), and tr(AB) = tr(BA) (cyclic property).
- Both appear in eigenvalue relations: det(A) = Π λ_i, tr(A) = Σ λ_i.

## Eigenvalues and eigenvectors
- A v = λ v with v ≠ 0; λ is an eigenvalue, v an eigenvector. λ solves det(A - λI) = 0 (characteristic polynomial).
- Symmetric matrices have real eigenvalues and an orthonormal eigenbasis (spectral theorem); positive definite iff all λ_i > 0.

## Matrix decompositions
- **Cholesky:** for symmetric positive definite A, A = L Lᵀ with L lower triangular (or LL* in general); cheap solves and used for Gaussian sampling.
- **Eigendecomposition:** A = P D P^{-1}; for symmetric A, A = Q Λ Qᵀ with Q orthogonal.
- **Singular value decomposition (SVD):** any A (m×n) = U Σ Vᵀ, with U, V orthogonal and Σ diagonal non-negative singular values sorted decreasingly; columns are left/right singular vectors.
- **Matrix approximation:** keeping the top k singular values gives the best rank-k approximation in Frobenius and spectral norm (Eckart-Young), the basis of PCA and compression: A_k = Σ_{i≤k} σ_i u_i v_iᵀ.

**Exam tip:** For SVD questions, compute AᵀA to get V and singular values, then u_i = A v_i / σ_i - state the shapes of U, Σ, V explicitly.

## Quick self-check
1. When is Gram-Schmidt valid? On any linearly independent set of vectors.
2. What do eigenvalues of a symmetric positive definite matrix satisfy? They are all real and positive.
3. What is the best rank-1 approximation of A? σ1u1v1ᵀ from the SVD.
