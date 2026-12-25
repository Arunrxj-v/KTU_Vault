# Probability (MA205) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Probability applications in engineering often end in equations that cannot be solved exactly. Numerical methods provide the answer: interpolation estimates unknown values, iteration finds roots, quadrature integrates, and Runge-Kutta solves differential equations. The past KTU questions include each of these.

## Interpolation
Given tabulated data, interpolation estimates values between the points.

- **Past KTU question:** Use Newton's forward difference formula to find y at x = 1.5.
- Newton forward formula: y(x) = y₀ + uΔy₀ + u(u−1)/2! Δ²y₀ + …, with u = (x − x₀)/h and Δ the forward differences.
- **Past KTU question:** Given f(0) = 1, f(1) = 3, f(3) = 55, use Lagrange's interpolation method to find f(2).
- Lagrange form: f(x) = Σ y_i ∏_{j≠i} (x − x_j)/(x_i − x_j), which needs no equal spacing.

**Exam tip:** Newton forward needs equal intervals; Lagrange works for unequal spacing - choose accordingly.

## Root finding
- **Past KTU question:** Find a positive root of 3x = 11 cos x between 0 and 1 using Newton-Raphson's method.
- Newton-Raphson: x_{n+1} = x_n − f(x_n)/f′(x_n), with f(x) = 3x − 11 cos x.
- f′(x) = 3 + 11 sin x. Starting from x₀ = 0.5 gives rapid quadratic convergence.
- Bisection is slower but always converges if the sign changes.

**Exam tip:** Show the iteration table with successive values - marks are given for convergence evidence.

## Numerical integration
- **Past KTU question:** Evaluate an integral by the trapezoidal rule (5 ordinates).
- Trapezoidal rule: ∫ ≈ h/2 [y₀ + 2(y₁ + … + y_{n−1}) + y_n], h = (b−a)/n.
- With 5 ordinates there are 4 subintervals; compute h first, then substitute.

**Exam tip:** Count intervals, not ordinates: 5 ordinates means n = 4.

## Numerical solution of differential equations
- **Past KTU question:** Use the Runge-Kutta method to find y(0.2) for a given dy/dx with y(0) known and h = 0.2.
- Fourth-order RK: k₁ = h f(x, y); k₂ = h f(x + h/2, y + k₁/2); k₃ = h f(x + h/2, y + k₂/2); k₄ = h f(x + h, y + k₃); y_{n+1} = y_n + (k₁ + 2k₂ + 2k₃ + k₄)/6.
- Euler's method is the simplest alternative but much less accurate.

**Exam tip:** Keep at least 4 decimal places through the k-values to avoid rounding drift.

## Quick self-check
1. When is Newton's forward formula appropriate? - When the points are equally spaced near the start of the table.
2. Write the Newton-Raphson iteration. - x_{n+1} = x_n − f(x_n)/f′(x_n).
3. Trapezoidal rule with 4 intervals uses how many ordinates? - Five.
