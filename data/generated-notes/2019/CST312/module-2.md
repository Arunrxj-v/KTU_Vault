# F O U N D A T I O N S O F Machine Learning (CST312) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module equips vectors with geometry - inner products, norms, angles and projections - and then turns to matrix decompositions, especially the eigendecomposition. These tools explain orthonormal bases, least-squares projections and the diagonalisation that underlies methods such as PCA.

## Inner Products and Norms
An inner product on a vector space is a map ⟨·,·⟩ that is symmetric, linear in each argument, and positive definite: ⟨x,x⟩ ≥ 0 with equality only for x = 0.

- The Euclidean dot product ⟨x,y⟩ = xᵀy is the standard example on R^n.
- It induces the norm ‖x‖ = √⟨x,x⟩.
- Common norms: Euclidean (ℓ2), Manhattan (ℓ1) and the max norm (ℓ∞).

## Lengths, Distances, Angles and Orthogonality
- The length of x is ‖x‖; the distance between x and y is ‖x − y‖.
- The Cauchy–Schwarz inequality |⟨x,y⟩| ≤ ‖x‖‖y‖ guarantees the angle is well defined.
- cos θ = ⟨x,y⟩ / (‖x‖‖y‖).
- x and y are orthogonal when ⟨x,y⟩ = 0, i.e. θ = 90°.

**Exam tip:** orthogonal means zero inner product; orthonormal additionally requires unit length.

## Orthonormal Basis
A basis {b1, ..., bn} is orthonormal if ⟨bi, bj⟩ = δij - one when i = j and zero otherwise.

- Coordinates are trivial: x = Σ ⟨x, bi⟩ bi.
- The Gram–Schmidt procedure converts any basis into an orthonormal one.
- Orthonormal bases preserve lengths and angles under change of coordinates.

## Orthogonal Complement and Orthogonal Projections
For a subspace U ⊆ V, the orthogonal complement is U⊥ = {v : ⟨v,u⟩ = 0 for all u ∈ U}, and V = U ⊕ U⊥.

With an orthonormal basis {b1, ..., bk} of U, the projection of x onto U is πU(x) = Σ ⟨x, bi⟩ bi.

- The projection is the closest point of U to x: it minimises ‖x − u‖ over u ∈ U.
- The residual x − πU(x) lies in U⊥.
- This geometry is exactly what a least-squares solution computes.

## Eigenvalues and Eigenvectors
For a square matrix A, a non-zero vector x is an eigenvector with eigenvalue λ when Ax = λx.

- Eigenvalues solve the characteristic equation det(A − λI) = 0.
- Eigenvectors belonging to distinct eigenvalues are linearly independent.
- Geometric multiplicity (dimension of the eigenspace) never exceeds algebraic multiplicity (root multiplicity).

## Eigendecomposition and Diagonalization
If A has n linearly independent eigenvectors, then A = PDP⁻¹, with D diagonal of eigenvalues and P whose columns are eigenvectors; hence A^k = PD^kP⁻¹.

- Symmetric matrices are diagonalisable by an orthonormal basis: A = QΛQᵀ.
- Not every matrix is diagonalisable - for example [[1,1],[0,1]] is defective.
- Diagonalisation makes powers and matrix functions cheap to compute.

**Exam tip:** for a symmetric matrix, eigenvectors from different eigenvalues are automatically orthogonal.

## Quick self-check
1. What is the projection of (3,4) onto the x-axis? - (3,0), since the x-axis has orthonormal basis (1,0).
2. When is a square matrix diagonalisable? - When it has n linearly independent eigenvectors.
3. Compute the eigenvalues of diag(2,5). - 2 and 5, the diagonal entries.
