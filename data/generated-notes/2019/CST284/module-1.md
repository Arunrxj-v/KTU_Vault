# MATHEMATICS FOR MACHINE LEARNING (CST284) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the linear algebra foundations of machine learning: solving linear systems, the geometry of vector spaces, and matrix decompositions. These tools underpin regression, dimensionality reduction, PCA and numerical optimisation.

## Systems of linear equations
A system of m equations in n unknowns is written **Ax = b**, with A an m x n matrix and x the unknown vector.
- **Solution behaviour:** unique solution when rank(A) = rank([A|b]) = n; infinitely many solutions when rank(A) = rank([A|b]) < n; inconsistent when rank(A) < rank([A|b]).
- **Gaussian elimination:** row-reduce the augmented matrix to row echelon form, then back-substitute.
- The inverse approach x = A^-1 b only works for square, non-singular A, and is numerically expensive.
Example: x + y = 3, 2x - y = 0 gives y = 2, x = 1 by substitution after elimination.
**Exam tip:** Always compare rank(A) with rank([A|b]) before claiming inconsistency.

## Vector spaces
A vector space is a set closed under vector addition and scalar multiplication, satisfying the usual axioms.
- **Linear independence:** vectors v1..vk are independent if sum(ai vi) = 0 implies all ai = 0.
- **Basis and dimension:** a basis is a maximal independent set that spans the space; the number of basis vectors is the dimension.
- **Rank:** dimension of the column space (equivalently, the row space); nullity = n - rank (rank-nullity theorem).
- **Linear mappings:** T: V to W with T(u + v) = T(u) + T(v) and T(cv) = cT(v); represented by matrices once bases are chosen.
**Exam tip:** To test independence, form the matrix with the vectors as columns and check its rank.

## Norms, inner products and orthogonality
- **Norm:** a function with positivity, homogeneity and the triangle inequality; examples: Euclidean (L2), Manhattan (L1), max (Linf).
- **Inner product:** a symmetric, positive-definite bilinear form - the dot product <x,y> = x^T y.
- **Length and distance:** ||x|| = sqrt(<x,x>), d(x,y) = ||x - y||.
- **Angle:** cos(theta) = <x,y>/(||x|| ||y||); x and y are orthogonal when <x,y> = 0.
- **Orthonormal basis:** basis vectors mutually orthogonal and of unit length; coordinates are then just projections.
- **Orthogonal complement** of a subspace U: all vectors orthogonal to every u in U.
- **Orthogonal projection** of x onto U with orthonormal basis u1..uk: proj(x) = sum(<x,ui> ui); it is the closest point of U to x.
**Exam tip:** Gram-Schmidt is the standard way to build an orthonormal basis - practise it on a 3-vector set.

## Matrix decompositions
- **Determinant and trace:** det(AB) = det(A)det(B); trace is the sum of diagonal entries, equal to the sum of eigenvalues, while det equals their product.
- **Eigenvalues and eigenvectors:** Av = lambda v; find from det(A - lambda I) = 0.
- **Cholesky decomposition:** a symmetric positive-definite matrix factors as A = L L^T with L lower triangular - half the cost of LU, used in Gaussian processes and sampling.
- **Eigendecomposition and diagonalisation:** A = P D P^-1 when A has n independent eigenvectors; for symmetric A, A = Q D Q^T with Q orthogonal.
- **Singular value decomposition:** A = U Sigma V^T for any matrix; singular values are the square roots of eigenvalues of A^T A.
- **Matrix approximation (Eckart-Young):** truncating the SVD to the k largest singular values gives the best rank-k approximation in the Frobenius norm - the basis of PCA and latent-semantic models.
Example: for A = [[3,0],[0,1]], SVD gives U = I, Sigma = diag(3,1), V = I.
**Exam tip:** Link SVD to PCA: principal components are right singular vectors of the centred data matrix.

## Quick self-check
1. When is Ax = b consistent? - When rank(A) = rank([A|b]).
2. What does an orthonormal basis simplify? - Computing coordinates and projections: coefficient = inner product.
3. Which decomposition gives the best low-rank approximation? - Truncated SVD (Eckart-Young theorem).
