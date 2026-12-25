# Computational Fluid Dynamics (AO401) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about discretisation - turning derivatives into finite difference approximations. It covers Taylor-series and polynomial-fitting approaches, forward/backward/central differences for first and second derivatives, the error types (discretisation, truncation, round-off), consistency, stability and convergence of iterative schemes, and the role of boundary and initial conditions.

## Discretisation - converting derivatives to finite difference forms
The domain is replaced by a grid of nodes spaced Δx apart, and every derivative is replaced by an algebraic difference quotient. Two systematic routes exist: the Taylor series approach and the polynomial fitting approach (fit a polynomial through neighbouring points and differentiate it).

Key points: the discretisation error is O(Δx^n) where n is the order of the leading neglected term; finer grids reduce it but cost more computation.

## Taylor series approach
Expand φ(x ± Δx) about x: φ(x + Δx) = φ + Δx φ' + (Δx²/2)φ'' + (Δx³/6)φ''' + ...
Combining expansions gives the standard formulas. This approach also gives the truncation error explicitly, which is why it is the default derivation in exams.

## Forward, backward and central differences
First derivative:

- Forward: φ' ≈ (φ_{i+1} − φ_i)/Δx + O(Δx).
- Backward: φ' ≈ (φ_i − φ_{i−1})/Δx + O(Δx).
- Central: φ' ≈ (φ_{i+1} − φ_{i−1})/(2Δx) + O(Δx²).

Second derivative (central): φ'' ≈ (φ_{i+1} − 2φ_i + φ_{i−1})/Δx² + O(Δx²).

Key points: central differences are second-order accurate but can be unbounded (oscillatory) near sharp gradients; one-sided differences are first-order but more stable; forward/backward are used at boundaries where central stencils would leave the domain.

**Exam tip:** derive each formula from Taylor series in the exam rather than memorising - the derivation itself carries marks.

## Solution of partial differential equations using finite difference equations
Replace every derivative in the PDE by a difference approximation on the mesh, giving one algebraic equation per interior node; boundary and initial conditions supply the rest. For steady problems the result is a linear system A φ = b solved directly or iteratively; for transient problems the result is stepped forward in time.

Tiny example: for φ_xx = 0 on 0 ≤ x ≤ 1 with φ(0) = 0, φ(1) = 1 and Δx = 0.25, each interior node satisfies φ_{i+1} − 2φ_i + φ_{i−1} = 0, giving the linear profile φ_i = i/4 exactly because the scheme is exact for linear functions.

## Discretisation, truncation and round-off errors
- **Discretisation error:** difference between the exact solution of the PDE and the exact solution of the discrete equations - caused by truncating the Taylor series.
- **Truncation error:** the leading neglected Taylor term, e.g. (Δx²/12)φ'''' for the central second difference.
- **Round-off error:** from finite-precision arithmetic; grows with the number of operations and can dominate if Δx is made too small.

Key points: total error = discretisation + round-off; refining the grid reduces truncation error but eventually increases round-off and conditioning problems - there is an optimum mesh.

## Consistency and numerical stability
A scheme is **consistent** if the discrete equation tends to the PDE as Δx, Δt → 0 (truncation error → 0). It is **stable** if errors introduced at any step do not grow without bound. **Lax equivalence theorem:** for a well-posed linear initial-value problem, consistency + stability ⇔ convergence.

Von Neumann stability analysis: substitute φ_i^n = V^n e^{jIθ} into the difference equation and require the amplification factor |G(θ)| ≤ 1 for all θ. For the explicit heat scheme with r = αΔt/Δx², stability requires r ≤ 1/2.

**Exam tip:** the von Neumann amplification-factor test with an explicit scheme - showing r ≤ 1/2 - is the classic 9-mark numerical question.

## Iterative convergence, condition and rate
For iterative solvers (Jacobi, Gauss-Seidel, SOR), the iteration φ^(k+1) = Mφ^(k) + c converges iff the spectral radius ρ(M) < 1. The rate of convergence is governed by the largest eigenvalue of M; for the model Laplace problem it is ≈ 1 − π²Δx²/... , so halving Δx roughly quadruples the number of iterations. A matrix's condition number indicates how much round-off is amplified.

Key points: diagonal dominance of the coefficient matrix guarantees convergence of Jacobi and Gauss-Seidel; SOR with 1 < ω < 2 accelerates convergence.

## Termination of iteration
Iterations are stopped on a tolerance: max|φ^(k+1) − φ^(k)| < ε, or the normalised residual ||b − Aφ||/||b|| < ε, or a fixed iteration count. Choose ε small compared to the physical accuracy you need - tighter tolerances buy little but cost much.

## Boundary and initial conditions
Well-posed problems need the right number of conditions: Dirichlet (φ specified), Neumann (∂φ/∂n specified) and Robin (mixed aφ + b∂φ/∂n = c). For transient problems an initial condition φ(x, 0) is also required. Use one-sided differences or ghost nodes to implement boundary derivatives; the boundary treatment often controls the overall accuracy of the solution.

## Quick self-check
1. Derive the central first-derivative formula and its order of accuracy. - (φ_{i+1} − φ_{i−1})/(2Δx), second-order accurate O(Δx²).
2. What is the stability limit for the explicit 1-D heat scheme? - r = αΔt/Δx² ≤ 1/2.
3. State the Lax equivalence theorem. - For a well-posed linear problem, consistency plus stability implies convergence.
