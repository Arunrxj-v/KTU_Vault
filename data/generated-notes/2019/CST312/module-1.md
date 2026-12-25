# F O U N D A T I O N S O F Machine Learning (CST312) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module revises the linear-algebra foundations on which machine learning is built: representing data as matrices, solving linear systems, and describing vector spaces through independence, basis and rank. It closes with linear mappings, the structure behind feature transformations and projections used later in the course.

## Matrices and Systems of Linear Equations
A matrix A ∈ R^(m×n) is a rectangular array of numbers; the system Ax = b collects m linear equations in n unknowns.

- Each row of A is one equation; each column holds the coefficients of one variable.
- The augmented matrix [A | b] encodes the whole system compactly.
- A system is homogeneous when b = 0; it is always consistent because x = 0 solves it.

**Exam tip:** the solution set of Ax = b is one particular solution plus the null space of A.

## Solving Systems of Linear Equations
Gaussian elimination reduces [A | b] to row-echelon form with elementary row operations; back-substitution then recovers x.

- Elementary operations: swap two rows, scale a row, add a multiple of one row to another.
- A pivot is the first non-zero entry of a row after elimination.
- No solution when a row [0 ... 0 | c] with c ≠ 0 appears; infinitely many solutions when a free variable exists.

Tiny example: x + y = 3, x − y = 1. Adding gives 2x = 4, so x = 2 and y = 1.

## Vector Spaces
A vector space V over a field is a set closed under vector addition and scalar multiplication, satisfying axioms such as associativity, commutativity, a zero vector and additive inverses.

- R^n is the standard example; the solution set of a homogeneous system is a subspace.
- A subspace must contain 0 and be closed under addition and scalar multiplication.

## Linear Independence
Vectors v1, ..., vk are linearly independent if λ1v1 + ... + λk vk = 0 forces every λi = 0; otherwise they are dependent.

- Dependence means at least one vector is a linear combination of the others.
- In R^n, any set of more than n vectors is automatically dependent.

## Basis and Rank
A basis is a linearly independent set that spans the space; every basis of V has the same number of elements, the dimension of V.

- The rank of A is the dimension of its column space, equal to the number of pivots.
- The nullity is dim ker A, the number of free variables.
- Rank–nullity theorem: rank A + nullity A = n, the number of columns.

**Exam tip:** elementary row operations preserve rank - count pivots to compute it.

## Linear Mappings
A map T: V → W is linear if T(x + y) = T(x) + T(y) and T(αx) = αT(x) for all x, y and scalars α.

- Every matrix A defines a linear map x ↦ Ax; conversely every linear map between finite-dimensional spaces has a matrix representation once bases are chosen.
- The kernel (null space) and image (column space) describe how much the map collapses and covers.
- T is injective iff ker T = {0}, and surjective iff im T is all of W.

## Quick self-check
1. When does Ax = b have infinitely many solutions? - When it is consistent and A has at least one free variable (nullity > 0).
2. What is the nullity of a 2×3 matrix with two pivots? - 3 − 2 = 1.
3. Are (1,2) and (2,4) linearly independent? - No: (2,4) = 2·(1,2).
