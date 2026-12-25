# MATHEMATICS FOR INFORMATION SCIENCE (GAMAT201) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module studies linear transformations - functions between vector spaces that preserve addition and scalar multiplication - and their matrix representations, geometry (rotation, projection), kernel, range and rank-nullity theorem. It ties the abstract vector-space ideas back to matrices.

## Linear transformations and properties
T: V → W is linear if for all u, v and scalars c:
- T(u + v) = T(u) + T(v)
- T(cu) = cT(u)
(equivalently T(0) = 0 and T(cu + dv) = cT(u) + dT(v)).

**Properties:** T preserves linear combinations, maps subspaces to subspaces, and is completely determined by its values on a basis. Examples: T(x, y) = (2x, x + y) is linear; T(x) = x + 1 is not (it does not fix 0).

## Linear transformation given by a matrix
T(x) = Ax, where A is m×n. The columns of A are the images of the standard basis vectors: A = [T(e1) ... T(en)].

**Rotation in R2** by angle θ:
```text
A = [ cos θ  -sin θ ]
    [ sin θ   cos θ ]
```
It is an orthogonal matrix (AᵀA = I), preserves lengths and angles, and det A = 1.

**Projection in R3** onto the xy-plane: T(x, y, z) = (x, y, 0), with matrix diag(1, 1, 0). It is idempotent (T² = T) and not invertible.

## Kernel and range
- **Kernel (null space):** ker T = {v : T(v) = 0} ⊂ V. Its basis is found by solving Ax = 0.
- **Range (image):** range T = {T(v)} ⊂ W; the column space of A, found by row reduction of A.

**Example:** T(x, y, z) = (x + y, y + z). The matrix A = [[1,1,0],[0,1,1]]. Solve Ax = 0: z = t, y = -t, x = t → kernel basis {(1, -1, 1)}. The columns are independent (rank 2), so the range is R2 with basis {(1,0), (0,1)} (or the two columns).

## Rank and nullity
rank(T) = dim(range T) = rank(A); nullity(T) = dim(ker T) = n - rank(A).

**Sum of rank and nullity (without proof):**
  rank(T) + nullity(T) = dim(V).
For the example: 2 + 1 = 3 = dim R3. This theorem confirms that a transformation from a larger space must "lose" dimensions either in its kernel or in its image, and it explains why a matrix with dependent columns has a nontrivial kernel.

## Matrices for linear transformations
If T: V → W, and B = {b1,...,bn} is a basis of V, B' a basis of W, the matrix of T relative to these bases has columns [T(bj)]B' :
  [T(v)]B' = M [v]B.
Changing basis changes the matrix by similarity: M' = P⁻¹MP (P a transition matrix), which preserves eigenvalues and rank. For T(x) = Ax in standard bases, the matrix is simply A.

**Exam tip:** For "find the matrix of T relative to bases B and B'", compute each T(bj), express it in B', and place the coordinates as a column. Verify with a basis vector.

## Quick self-check
1. **Is T(x) = x² linear?** No - T(x + y) = (x + y)² ≠ x² + y² and T(0) = 0 but scaling fails.
2. **State the rank-nullity theorem.** rank(T) + nullity(T) = dim of the domain.
3. **What is the kernel of the projection onto the xy-plane in R3?** The z-axis {(0, 0, z)}.
