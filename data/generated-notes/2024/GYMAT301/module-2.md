# Mathematics for Physical Science (GYMAT301) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces complex functions and their calculus - limits, continuity, differentiability and analyticity - leading to the Cauchy-Riemann equations and harmonic functions. It finishes with conformal mappings and the standard mappings used in potential problems.

## Complex functions, limits and continuity
- A complex function w = f(z) can be written f(z) = u(x, y) + i v(x, y) with z = x + iy.
- Limit: lim_{z→z₀} f(z) = L if f(z) can be made arbitrarily close to L whenever z is close enough to z₀ - the same L for every path of approach.
- Continuity: lim_{z→z₀} f(z) = f(z₀). Sums, products and quotients (with non-zero denominator) of continuous functions are continuous.
- **Example:** f(z) = z̄ is continuous everywhere but nowhere differentiable.

## Derivative and analytic functions
- Derivative: f′(z₀) = lim_{h→0} [f(z₀ + h) - f(z₀)]/h with h complex - the same value must result from every direction h → 0.
- f is **analytic** at z₀ if it is differentiable in some neighbourhood; analytic in a domain if analytic at every point. Entire means analytic in the whole plane (polynomials, e^z, sin z).
- Rules: sum, product, quotient and chain rule - the same as in the real case.
- z̄ and |z|² are nowhere analytic (except at a single point); 1/z is analytic on C \ {0}.

## Cauchy-Riemann equations and Laplace's equation
For f = u + iv differentiable, the **Cauchy-Riemann equations** hold:
u_x = v_y, u_y = -v_x.
- Equivalently f′(z) = u_x + i v_x = v_y - i u_y.
- Conversely, if u_x, u_y, v_x, v_y are continuous and satisfy C-R in a domain, f is analytic there.
- Differentiating again gives u_xx + u_yy = 0 and v_xx + v_yy = 0: the real and imaginary parts of an analytic function satisfy **Laplace's equation** ∇²u = 0.

## Harmonic functions and harmonic conjugates
A function u(x, y) with continuous second partials satisfying u_xx + u_yy = 0 in a domain is **harmonic**.
- If f = u + iv is analytic, u and v are harmonic: u is a harmonic conjugate of v and vice versa (up to an additive constant).
- To find a harmonic conjugate of u:
1. Set v_y = u_x and integrate in y: v = ∫u_x dy + φ(x).
2. Differentiate the result in x, set v_x = -u_y and solve for φ′(x); integrate.
- **Example:** u = x² - y² gives v = 2xy + C, so f(z) = z².
- **Exam tip:** Verify ∇²u = 0 first; a non-harmonic u has no harmonic conjugate.

## Conformal mapping
- An analytic function with f′(z) ≠ 0 is **conformal**: it preserves angles between curves (in magnitude and orientation), acting locally as a rotation and scaling.
- Applications: solving potential problems by mapping a complicated region to a simple one (a half-plane or disc), transporting boundary conditions while preserving Laplace's equation.

## Standard mappings
- **w = z²:** doubles angles at the origin; maps the first quadrant onto the upper half-plane; conformal except at 0.
- **w = e^z:** maps horizontal strips onto sectors or annuli; periodic with period 2πi; maps the strip 0 < Im z < π onto the upper half-plane.
- **w = 1/z:** maps lines and circles not through the origin to circles (lines if through the origin); conformal except at z = 0; swaps the upper and lower half-planes.
- **w = sin z:** conformal except where cos z = 0 (z = π/2 + kπ); maps characteristic strips onto half-planes or sheets.
- **Exam tip:** For each mapping find where f′(z) = 0 and describe the image of the boundary first.

## Quick self-check
1. State the Cauchy-Riemann equations. - u_x = v_y and u_y = -v_x.
2. Is u = x² + y² harmonic? - No: u_xx + u_yy = 4 ≠ 0.
3. Why is w = z² not conformal at z = 0? - f′(0) = 0, so it does not preserve angles there.
