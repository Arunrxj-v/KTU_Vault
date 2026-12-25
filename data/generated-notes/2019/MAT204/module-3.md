# Probability (MAT204) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers numerical solutions of equations and linear systems: iterative root finding by Newton-Raphson, bracketing methods (bisection, regula-falsi), and direct and iterative solutions of linear systems (Gauss elimination, Gauss-Seidel). Emphasis is on algorithms, convergence and error.

## Newton-Raphson Method
For f(x) = 0, iterate
**x_{n+1} = x_n − f(x_n)/f′(x_n).**
- Quadratic convergence near a simple root (error roughly squares each step), but needs a good initial guess and f′(x) ≠ 0.
- Geometrically it follows the tangent line to the x-axis.
- Example: for f(x) = x² − 2, x_{n+1} = (x_n + 2/x_n)/2 converges quickly to √2 from x₀ = 1: 1, 1.5, 1.4167, 1.4142…
- Fails near multiple roots or when the tangent is nearly horizontal.

**Exam tip:** The error formula is e_{n+1} ≈ (f″/(2f′)) e_n² - quote it for quadratic convergence.

## Bisection & Regula-Falsi Methods
- **Bisection:** if f(a) f(b) < 0, halve [a, b] repeatedly and keep the subinterval with a sign change: c = (a + b)/2. Always converges, linear rate, halving the error each step; after n steps the error ≤ (b − a)/2ⁿ.
- **Regula-falsi (false position):** interpolate the chord between (a, f(a)) and (b, f(b)): c = a − f(a)(b − a)/(f(b) − f(a)); keep the sign-changing subinterval. Usually faster than bisection but can be one-sided/slow on some functions.
Both are bracketing methods: they need an initial interval with a sign change.

## Gauss-Elimination Method
Direct method: reduce the augmented matrix [A | b] to upper-triangular form by row operations, then back-substitute.
- Complexity O(n³/3) for forward elimination.
- **Partial pivoting** (swap in the row with the largest pivot element) improves numerical stability and avoids division by zero.
- Variants: Gauss-Jordan elimination (reduced row echelon form) and LU decomposition for repeated solves.
Example: solving 2x + y = 5, x + 3y = 10 eliminates x from the second row and back-substitutes y = 3, x = 1.

## Gauss-Seidel Method
Iterative method for diagonally dominant systems: starting from an initial guess, update each unknown using the latest values already computed:
**x_i^{(k+1)} = (1/a_ii)[b_i − Σ_{j<i} a_ij x_j^{(k+1)} − Σ_{j>i} a_ij x_j^{(k)}].**
- Converges when A is diagonally dominant (|a_ii| > Σ_{j≠i}|a_ij|) or symmetric positive definite.
- Usually faster than Jacobi iteration (about twice as fast in many cases); error controlled by |x^{(k+1)} − x^{(k)}|.

## Quick self-check
1. *What is the order of convergence of Newton-Raphson?* - Quadratic (order 2) near a simple root.
2. *Which method is guaranteed to converge but slowest?* - Bisection.
3. *When does Gauss-Seidel converge?* - For strictly diagonally dominant (or SPD) coefficient matrices.
