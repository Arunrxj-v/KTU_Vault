# Advanced Mathematics For Computer Science (HNCST409) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module revisits the core matrix techniques that computer science builds on: solving linear systems, analysing eigenvalues and decomposing matrices. These ideas drive computer graphics, machine learning, optimisation and numerical simulation.

## Matrices, Rank and Linear Systems
A matrix is a rectangular array of numbers that represents a linear map between vector spaces; its rank is the dimension of its column space.
- A system Ax = b is consistent exactly when rank(A) = rank([A | b]).
- Gaussian elimination with partial pivoting converts A into row-echelon form without amplifying rounding error unnecessarily.
- The null space contains every direction in which solutions are non-unique; a unique solution exists when the null space is {0}.
- For an n x n matrix, invertibility is equivalent to full rank and a nonzero determinant.
**Algorithm:** forward elimination to echelon form, then back substitution.
**Exam tip:** Always state the consistency condition through ranks before solving a system.

## Eigenvalues and Eigenvectors
An eigenvector v of a square matrix A satisfies Av = lambda v for a scalar eigenvalue lambda, found from det(A - lambda I) = 0.
- The sum of the eigenvalues equals the trace and their product equals the determinant.
- A is diagonalisable when it has n linearly independent eigenvectors: A = P D P^-1.
- Symmetric (Hermitian) matrices have real eigenvalues and orthogonal eigenvectors.
- The power iteration x_{k+1} = A x_k / ||A x_k|| converges to the dominant eigenvector.
**Example:** for A = [[2, 1], [1, 2]], the eigenvalues are 3 and 1 with eigenvectors (1, 1) and (1, -1).
**Exam tip:** For a 2 x 2 matrix use lambda = (tr +/- sqrt(tr^2 - 4 det)) / 2 instead of expanding the determinant.

## Singular Value Decomposition
Any m x n matrix factors as A = U Sigma V^T, with orthogonal U and V and a diagonal matrix of non-negative singular values.
- Singular values are sigma_i = sqrt(lambda_i(A^T A)), and the rank equals the number of nonzero singular values.
- The condition number is sigma_max / sigma_min.
- Truncating the smallest singular values gives the best low-rank approximation (Eckart-Young theorem).
- Applications include principal component analysis, image compression and recommender systems.
**Exam tip:** Remember the link between the SVD of A and the eigendecomposition of A^T A and A A^T.

## Norms, Conditioning and Iterative Methods
Norms measure the size of vectors and matrices, and the condition number measures how much a problem amplifies error.
- Common vector norms are the 1-norm, the Euclidean 2-norm and the max norm; induced matrix norms follow from them.
- The condition number is kappa(A) = ||A|| ||A^-1||; kappa close to 1 is well conditioned, large kappa is ill conditioned.
- Jacobi and Gauss-Seidel iterations solve Ax = b and converge for diagonally dominant matrices.
- The relative error satisfies ||dx|| / ||x|| <= kappa(A) ||db|| / ||b||.
**Exam tip:** Use the condition number to explain lost digits in floating point (about log10(kappa) digits).

## Quick self-check
1. **When is Ax = b consistent?** Exactly when rank(A) = rank([A | b]).
2. **How do trace and determinant relate to eigenvalues?** Trace is their sum and determinant their product.
3. **What does a large condition number imply?** Small input errors can cause large output errors.
