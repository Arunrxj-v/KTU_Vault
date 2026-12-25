# Linear Algebra And Calculus (MAT101) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the linear-algebra core of the course: solving systems of linear equations by Gauss elimination and rank, then the eigenvalue problem for matrices, diagonalisation by similarity and orthogonal transformations, and the reduction of quadratic forms to canonical form.

## Systems of Linear Equations and Gauss Elimination
A linear system is written as **AX = B** (or **AX = 0** when homogeneous). Gauss elimination reduces the augmented matrix [A | B] to row echelon form by elementary row operations:
1. Swap rows, 2. multiply a row by a nonzero scalar, 3. add a multiple of one row to another.
**Back substitution** then recovers the unknowns. If a pivot row becomes [0 … 0 | c] with c ≠ 0, the system is inconsistent.

**Exam tip:** Always state the conclusion from the echelon form: unique, infinite or no solution.

## Row Echelon Form and Rank of a Matrix
A matrix is in **row echelon form** when nonzero rows lie above zero rows, the leading (first nonzero) entry of each row is to the right of the one above, and each leading entry is a pivot. **Rank** = number of nonzero rows in the row echelon form = number of linearly independent rows/columns = size of the largest nonzero minor.

## Fundamental Theorem for Linear Systems
For m equations in n unknowns with rank(A) = r and rank([A | B]) = r′:
- If r′ > r: the system is **inconsistent** (no solution).
- If r′ = r = n: **unique** solution.
- If r′ = r < n: **infinitely many** solutions, depending on n − r free parameters.

For the homogeneous system AX = 0, solutions always exist: the trivial solution, plus a nontrivial solution iff r < n; the solution space has dimension n − r.

## Eigenvalues and Eigenvectors
**AX = λX, X ≠ 0.** Solve the characteristic equation det(A − λI) = 0.
- The sum of eigenvalues equals the trace and the product equals the determinant.
- Eigenvectors for a repeated eigenvalue come from the null space of (A − λI).
- Symmetric real matrices have real eigenvalues and orthogonal eigenvectors.

## Diagonalisation of Matrices
A is diagonalisable iff it has n linearly independent eigenvectors: A = PDP⁻¹ with D = diag(λ₁, …, λₙ). Distinct eigenvalues guarantee diagonalisability; a repeated eigenvalue needs a full set of independent eigenvectors. Powers become easy: Aᵏ = P Dᵏ P⁻¹.

## Orthogonal Transformation and Quadratic Forms
A real quadratic form is Q(X) = XᵀAX with A symmetric. Because A is symmetric, an **orthogonal** matrix P (P⁻¹ = Pᵀ) diagonalises it: PᵀAP = D. The transformation X = PY gives the **canonical form** Q = λ₁y₁² + λ₂y₂² + … + λₙyₙ².
- The nature of Q follows the signs of the eigenvalues: positive definite (all λ > 0), negative definite, indefinite, etc.
- Example: Q = 3x₁² + 22x₁x₂ + 3x₂² has matrix [[3, 11], [11, 3]] with λ = 14, −8 - a hyperbola in canonical form.

**Exam tip:** For conics, name the curve from the signs of the eigenvalues after orthogonally diagonalising.

## Quick self-check
1. *When does AX = B have infinitely many solutions?* - When rank(A) = rank([A|B]) < number of unknowns.
2. *What is the rank of a matrix?* - The number of independent rows (or columns), equal to the nonzero rows in echelon form.
3. *Which matrices are always diagonalisable by an orthogonal transformation?* - Real symmetric matrices.
