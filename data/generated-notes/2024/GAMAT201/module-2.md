# MATHEMATICS FOR INFORMATION SCIENCE (GAMAT201) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module abstracts vectors into general vector spaces, studies subspaces and spanning, defines linear independence, basis and dimension, and introduces coordinates and change of basis. These ideas give a common language for Rn, matrices, polynomials and signal spaces.

## Vector spaces
A **vector space** V over R is a set with two operations, addition and scalar multiplication, satisfying closure and the eight axioms: commutativity, associativity of addition, zero vector, additive inverse, and for scalars a, b: 1·u = u, (a+b)u = au + bu, a(u+v) = au + av, a(bu) = (ab)u.

**Examples:** Rn (n-tuples of reals under component-wise operations) and Mm×n (m×n matrices under matrix addition and scalar multiplication). Also polynomial spaces and function spaces.

## Subspaces
A subset W of V is a subspace if it is nonempty and closed under addition and scalar multiplication (equivalently contains 0 and is a vector space under the inherited operations).
**Examples in Rn:** the origin alone {0}; lines through the origin; planes through the origin; all of Rn. A line not through the origin is not a subspace because it does not contain 0.
**Examples in Mm×n:** symmetric matrices, diagonal matrices, trace-zero matrices.

## Linear combinations, span and independence
- A **linear combination** of v1,...,vk is c1v1 + ... + ckvk.
- The **span** is the set of all such combinations - the smallest subspace containing the vectors.
- Vectors are **linearly dependent** if some nontrivial combination gives 0: c1v1 + ... + ckvk = 0 with not all ci = 0. They are **independent** if this forces all ci = 0.

**Test:** form the matrix with the vectors as columns and find its rank (or solve the homogeneous system). If rank = number of vectors, they are independent.
**Example:** (1, 2, 3), (0, 1, 4), (1, 3, 7) are dependent because the third equals the first plus the second.

## Basis and dimension
A **basis** is a linearly independent spanning set. Every vector has a unique representation in a basis. The **dimension** is the number of vectors in any basis (all bases have the same size). For Rn, dim = n; for Mm×n, dim = mn; for real symmetric 2×2 matrices, dim = 3.
Facts: a spanning set of n vectors in an n-dimensional space is a basis; any independent set can be extended to a basis; dim of a subspace ≤ dim of the space.

## Coordinate representation in Rn
For basis B = {b1,...,bn}, the coordinate vector [x]B = (c1,...,cn) satisfies x = c1b1 + ... + cnbn. To find it, solve the linear system B·c = x, where B has the basis vectors as columns.

**Example:** x = (5, 3) in B = {(1, 1), (1, -1)}: c1 + c2 = 5, c1 - c2 = 3 → c1 = 4, c2 = 1, so [x]B = (4, 1).

## Change of basis: transition matrix
If B and B' are two bases, the **transition matrix** P from B to B' satisfies [x]B' = P [x]B. Its columns are the coordinate vectors of the B vectors expressed in B' : P = [[ [b1]B' , ... , [bn]B' ]]. Equivalently, if B and B' are written as column matrices, then P = (B')⁻¹B. P is invertible, and the transition from B' to B is P⁻¹.
**Example:** in R2, from B = {(1,0), (0,1)} to B' = {(1,1), (1,-1)}, P = (B')⁻¹·I = ½[[1, 1], [1, -1]].

**Exam tip:** Distinguish "coordinates of a vector" from "transition matrix"; to go from one to the other, solve Bc = x or invert the basis matrix.

## Quick self-check
1. **Is a line not through the origin a subspace?** No, it does not contain the zero vector.
2. **How do you test linear independence of vectors in Rn?** Put them as columns and check that the rank equals the number of vectors (only the trivial solution c = 0).
3. **What is the dimension of the space of 2×2 symmetric matrices?** 3 - basis {[[1,0],[0,0]], [[0,1],[1,0]], [[0,0],[0,1]]}.
