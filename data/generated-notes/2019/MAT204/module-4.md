# Probability (MAT204) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers numerical integration and the numerical solution of initial-value problems: the trapezoidal rule, Simpson's 1/3 and 3/8 rules, Euler and modified Euler methods, and the fourth-order Runge-Kutta method. Each is a discretisation with a characteristic error order.

## Numerical Integration: Trapezoidal Rule
With step h = (b − a)/n and nodes x_i:
**∫_a^b f dx ≈ (h/2)[f(x₀) + 2f(x₁) + … + 2f(x_{n−1}) + f(x_n)].**
- Error: −(b − a)h² f″(ξ)/12 - exact for polynomials of degree ≤ 1.
- Simple to apply but needs small h for accuracy (error O(h²)).

## Simpson's 1/3 and 3/8 Rules
- **Simpson's 1/3 rule** (n even): ∫ ≈ (h/3)[f₀ + 4(f₁ + f₃ + …) + 2(f₂ + f₄ + …) + f_n]; error O(h⁴), exact for cubics. It fits a parabola through each pair of subintervals.
- **Simpson's 3/8 rule** (n a multiple of 3): ∫ ≈ (3h/8)[f₀ + 3f₁ + 3f₂ + 2f₃ + 3f₄ + 3f₅ + 2f₆ + … + f_n]; error O(h⁴), exact for cubics.
Example: ∫₀¹ dx/(1 + x²) ≈ π/4 can be evaluated with h = 0.25 by Simpson's 1/3 rule to about 4 decimals.

**Exam tip:** Remember the parity conditions - n even for 1/3, n multiple of 3 for 3/8.

## Euler's & Modified Euler's Methods
For y′ = f(x, y), y(x₀) = y₀:
- **Euler:** y_{n+1} = y_n + h f(x_n, y_n); explicit, first order, error O(h), can be unstable.
- **Modified Euler (Heun / improved Euler):** predictor ỹ_{n+1} = y_n + h f(x_n, y_n), then corrector y_{n+1} = y_n + (h/2)[f(x_n, y_n) + f(x_{n+1}, ỹ_{n+1})]; second order, error O(h²).
- Example: y′ = x + y, y(0) = 1, h = 0.1: Euler gives y(0.1) ≈ 1.1; modified Euler corrects it to 1 + 0.05[(1) + (1.2)] = 1.11.

## Runge-Kutta 4th Order (RK4)
**k₁ = f(x_n, y_n)**
**k₂ = f(x_n + h/2, y_n + h k₁/2)**
**k₃ = f(x_n + h/2, y_n + h k₂/2)**
**k₄ = f(x_n + h, y_n + h k₃)**
**y_{n+1} = y_n + (h/6)(k₁ + 2k₂ + 2k₃ + k₄).**
Fourth-order accuracy O(h⁴) with no derivative evaluations - the standard workhorse for IVPs. It is a weighted average of four slope estimates at different points of each step.

## Quick self-check
1. *Why must n be even for Simpson's 1/3 rule?* - Because each pair of subintervals is fitted by a parabola.
2. *Compare Euler and RK4 accuracy.* - Euler is O(h) (first order); RK4 is O(h⁴) (fourth order).
3. *Which rule is exact for cubic polynomials?* - Simpson's 1/3 and 3/8 rules.
