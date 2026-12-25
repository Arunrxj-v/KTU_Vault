# Linear Algebra For Communication (HNECT409) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Matrices are the concrete representation of linear operations on signals: filtering, mixing and sampling. This module connects transformations with their matrix forms and studies rank, range and the solution of linear systems.

## Linear Transformations and Matrix Representation
A linear transformation T satisfies T(alpha x + beta y) = alpha T(x) + beta T(y).
- Once bases are chosen, T is represented by a matrix whose columns are the images of the basis vectors.
- Composition corresponds to matrix multiplication; invertibility corresponds to a bijective transformation.
- A change of basis gives similar matrices B = P^-1 A P for the same transformation in different coordinates.
- Examples: convolution is multiplication by a Toeplitz matrix; mixing in a MIMO channel is a matrix.
**Exam tip:** Fix the basis order before writing the matrix; most errors are indexing mistakes.

## Rank, Null Space and the Fundamental Subspaces
For an m x n matrix A the four fundamental subspaces are the column space, row space, null space and left null space.
- Rank-nullity: rank(A) + nullity(A) = n, the number of columns.
- Column rank equals row rank, so rank is well defined.
- Ax = b is solvable iff b lies in the column space.
- The null space is orthogonal to the row space, and the left null space to the column space.
**Exam tip:** Count the dimensions of the four subspaces; they all follow from the rank alone.

## Solving Linear Systems and Factorisations
Direct methods factor the matrix once and then solve cheaply for many right-hand sides.
- LU decomposition: A = LU, then solve L y = b and U x = y by substitution.
- Permuted LU with partial pivoting handles zero pivots and improves stability.
- Cholesky A = L L^H applies to Hermitian positive definite matrices at half the cost.
- Iterative methods (Jacobi, conjugate gradient) are preferable for sparse or very large systems.
**Exam tip:** State the cost: LU is O(n^3) once, then O(n^2) per additional right-hand side.

## Matrix Norms and Conditioning
Norms quantify the size of vectors and matrices.
- The induced matrix norm maximises ||Ax|| over unit x; the 2-norm equals the largest singular value.
- The condition number kappa(A) = ||A|| ||A^-1|| bounds relative error amplification.
- kappa near 1 is well conditioned; kappa = 10^k loses roughly k digits in double precision.
- Diagonal scaling and careful formulations reduce the condition number.
**Exam tip:** Compute the 2-norm condition number as sigma_max / sigma_min.

## Quick self-check
1. **State the rank-nullity theorem.** rank(A) + nullity(A) equals the number of columns.
2. **When is Ax = b solvable?** Exactly when b is in the column space of A.
3. **What is the cost of an LU factorisation?** O(n^3) for the factorisation, O(n^2) per solve.
