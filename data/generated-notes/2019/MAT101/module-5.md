# Linear Algebra And Calculus (MAT101) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers power-series representations of functions - Taylor and binomial series and the standard series for exponential, trigonometric and logarithmic functions - and Fourier series, including Euler formulas, convergence, half-range series and Parseval's theorem.

## Taylor Series
If f has derivatives of all orders at a, its Taylor series is
**f(x) = Σ_{n=0}^∞ f⁽ⁿ⁾(a) (x − a)ⁿ / n!**, with the Maclaurin series the special case a = 0.
The Lagrange remainder Rₙ shows convergence where the remainder tends to zero. Example: sin πx about x = 1/2: substitute u = x − 1/2 and expand sin(π/2 + πu) = cos(πu).

## Binomial Series
For |x| < 1 and any real exponent n:
**(1 + x)ⁿ = 1 + nx + n(n−1)x²/2! + n(n−1)(n−2)x³/3! + …**
Valid for |x| < 1 (except when n is a non-negative integer, where the series terminates). Example: (1 + x)⁻² = 1 − 2x + 3x² − 4x³ + …, |x| < 1.

## Series for Exponential, Trigonometric and Logarithmic Functions
- eˣ = Σ xⁿ/n!, all x.
- sin x = x − x³/3! + x⁵/5! − …, cos x = 1 − x²/2! + x⁴/4! − …, all x.
- ln(1 + x) = x − x²/2 + x³/3 − …, −1 < x ≤ 1.
These come from Maclaurin expansions and are used to compute limits and approximate values.

## Fourier Series and Euler Formulas
A 2π-periodic (or L-periodic) function is represented as
**f(x) = a₀/2 + Σ_{n=1}^∞ (aₙ cos nx + bₙ sin nx)** for period 2π,
with **a₀ = (1/π)∫_{−π}^{π} f dx**, **aₙ = (1/π)∫_{−π}^{π} f cos nx dx**, **bₙ = (1/π)∫_{−π}^{π} f sin nx dx**.
For period 2L replace nx by nπx/L and use 1/L in place of 1/π. Even functions have bₙ = 0 (cosine series); odd functions have aₙ = 0 (sine series).

**Exam tip:** Check symmetry first - it halves the work.

## Convergence of Fourier Series
(Without proof) At a point where f is continuous, the Fourier series converges to f(x). At a jump discontinuity it converges to the mean value
**(f(x⁻) + f(x⁺))/2.**
This is how the value at a jump (e.g. f(x) = x on −π < x < π at x = π) is determined. Additional conditions (Dirichlet) require f to be bounded, piecewise continuous and piecewise monotone.

## Half-Range Sine and Cosine Series
On 0 < x < L one can expand with aₙ = 0 using bₙ = (2/L)∫₀^L f sin(nπx/L) dx (half-range sine series), or with bₙ = 0 using aₙ = (2/L)∫₀^L f cos(nπx/L) dx (half-range cosine series). The choice depends on the boundary conditions - sine series for odd extension, cosine series for even extension.

## Parseval's Theorem
(Without proof) For the Fourier series of f on [−π, π]:
**(1/π)∫_{−π}^{π} f² dx = a₀²/2 + Σ (aₙ² + bₙ²).**
It expresses energy conservation between the function and its frequency components, and is a standard trick for summing series such as Σ 1/n⁴ = π⁴/90.

## Quick self-check
1. *State the Maclaurin series of eˣ.* - Σ xⁿ/n!, convergent for all x.
2. *To what value does a Fourier series converge at a jump?* - The average of the left- and right-hand limits, (f(x⁻) + f(x⁺))/2.
3. *When do you use a half-range cosine series?* - When expanding f on (0, L) as an even extension, i.e. when only cosine terms are wanted.
