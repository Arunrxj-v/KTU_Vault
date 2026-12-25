# Mathematics For Artificial Intelligence (MAT236) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Linear algebra is the language of AI: data points are vectors, features span subspaces, and models are linear maps between representation spaces. This module covers vector spaces and subspaces, basis and dimension, linear transformations with their kernel and image, and the solution of linear systems.

## Vector spaces and subspaces

A vector space V over R is a set closed under vector addition and scalar multiplication, satisfying axioms such as commutativity, associativity, existence of a zero vector and additive inverses, and distributivity.

A subset W is a **subspace** if it is non-empty, closed under addition and closed under scalar multiplication (equivalently, it contains 0 and is closed under linear combinations).

Example: W = {(x1, x2, x3) : 2x1 − 3x2 + x3 = 0}. The zero vector satisfies the equation; if x and y satisfy it, then 2(x1+y1) − 3(x2+y2) + (x3+y3) = 0 + 0 = 0, and scaling preserves it. Hence W is a subspace (a plane through the origin).

**Past KTU question:** Determine whether the subset W = {(x1, x2, x3) ∈ R3 : 2x1 − 3x2 + x3 = 0} is a subspace of R3.

**Past KTU question:** Check whether S = {(x, x, x) : x ∈ R} is a subspace of R3. (It is: S = span{(1,1,1)}.)

## Span, linear independence, basis and dimension

- The span of vectors is the set of all their linear combinations.
- Vectors are linearly independent if c1v1 + ... + cnvn = 0 implies all ci = 0.
- A **basis** is a linearly independent spanning set; the **dimension** is the number of vectors in any basis.
- In R^n, n vectors form a basis iff the matrix with those columns has rank n (nonzero determinant).
- Every vector has unique coordinates in a given basis.

Example: for {(2, −1, 3), (1, 1, −2), (3, −3, 8)}, the determinant of the matrix with these columns is 2(8−6) − 1(−8+9) + 3(2−3) = 4 − 1 − 3 = 0, so the vectors are dependent (rank 2) and do not form a basis of R3.

**Past KTU question:** Does the set of vectors {(2, −1, 3), (1, 1, −2), (3, −3, 8)} form a basis for R3?

## Linear transformations, kernel and image

T : V -> W is linear when T(u + v) = T(u) + T(v) and T(cu) = cT(u). Relative to bases it is represented by a matrix A with T(x) = Ax.

- **Kernel:** ker T = {x : T(x) = 0} - the null space of A.
- **Image (range):** im T = {T(x)} - the column space of A.
- **Rank-nullity theorem:** dim(ker T) + dim(im T) = dim V.

To build the matrix from a mapping, apply T to each basis vector and use the results as columns. Then find the kernel by solving Ax = 0, and the image by taking the pivot columns.

**Past KTU question:** Consider the linear mapping φ : R3 -> R4. Find the transformation matrix Aφ, determine the rank of Aφ, and compute the kernel and image of φ.

**Past KTU question:** Consider the linear transformation T from R3 to R2. Find kernel and range of T, their dimensions, and verify the rank-nullity theorem.

## Solving linear systems

For Ax = b: form the augmented matrix [A|b] and reduce. The system is consistent iff rank(A) = rank([A|b]). With free variables, the general solution is x = x_p + x_h (particular plus null-space part). When the system is inconsistent, the least-squares solution minimizes ||Ax − b|| and solves the normal equations A^T A x = A^T b.

**Past KTU question:** Find the set S of all solutions in x of the linear system Ax = b for given A and b.

## Quick self-check

1. State the subspace test. - Non-empty, closed under addition and scalar multiplication.
2. When do n vectors in R^n form a basis? - When their matrix has nonzero determinant (rank n).
3. State the rank-nullity theorem. - dim(ker T) + dim(im T) = dim V.
