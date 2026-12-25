# Mathematics for Physical Science (GYMAT301) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops integration of complex functions along curves, the two practical evaluation methods, Cauchy's integral theorem for simply and multiply connected domains, and Cauchy's integral formula - the backbone of the residue methods in Module 4.

## Line integrals in the complex plane
For a curve C: z(t) = x(t) + i y(t), a ≤ t ≤ b, and continuous f,
∫_C f(z) dz = ∫_a^b f(z(t)) z′(t) dt.
Basic properties:
- Linearity: ∫_C (αf + βg) dz = α∫_C f dz + β∫_C g dz.
- Reversal changes the sign: ∫_{-C} f dz = -∫_C f dz.
- Additivity over adjoining paths.
- In real form: ∫_C f dz = ∫_C (u dx - v dy) + i ∫_C (u dy + v dx).
- **Example:** ∮ z² dz around the unit circle z = e^{it} equals ∫₀^{2π} e^{2it} i e^{it} dt = 0.

## First evaluation method
Direct parameterisation: substitute z = z(t), dz = z′(t) dt and integrate the resulting real integral in t.
- **Example:** ∫_C z̄ dz on the upper half of |z| = 1, with z = e^{it}, t: 0 → π, equals ∫₀^π e^{-it} i e^{it} dt = iπ.
- Choose the natural parameterisation (segment, circle, ...) and the correct orientation.

## Second evaluation method
If f has an antiderivative F (f analytic in a simply connected domain), use the fundamental theorem:
∫_C f(z) dz = F(z₁) - F(z₀) for C from z₀ to z₁.
- **Example:** ∫_0^{1+i} z dz = [z²/2]_0^{1+i} = (1 + i)²/2 = i.
- This is faster when an antiderivative is obvious (polynomials, e^z); it fails for 1/z around a circle enclosing 0, because 1/z has no antiderivative there.

## Cauchy's integral theorem
If f is analytic in a simply connected domain D and C is a closed contour in D, then ∮_C f(z) dz = 0.
- Consequences: integrals between two points are path independent, and the integral around any closed loop vanishes.
- It follows from Green's theorem plus the Cauchy-Riemann equations (used here without proof).
- **Example:** ∮ z³ dz over any closed contour equals 0.

## Independence of path
For analytic f in a simply connected domain, ∫_C f dz depends only on the endpoints. Conversely, path independence implies that the integral over closed paths is zero. The theorem lets us deform contours freely as long as no singularities are crossed.

## Cauchy's integral theorem for multiply connected domains
For a domain with holes (e.g. an annulus), the integral over the outer boundary equals the sum of the integrals over the inner boundaries, all oriented consistently:
∮_C f dz = Σ_k ∮_{C_k} f dz.
- Equivalently, the integral around a closed contour equals the sum of the integrals around the singularities inside it (foreshadowing residues).

## Cauchy's integral formula
If f is analytic in a simply connected domain and C is a simple closed positively oriented contour enclosing z₀ inside,
f(z₀) = (1/(2πi)) ∮_C f(z)/(z - z₀) dz,
and for derivatives f^{(n)}(z₀) = (n!/(2πi)) ∮_C f(z)/(z - z₀)^{n+1} dz.
- **Example:** ∮_C e^z/(z - 1) dz around |z| = 2 equals 2πi e.
- If z₀ lies outside C, the integrand is analytic inside and the integral is 0.
- **Exam tip:** Check which singularities lie inside the contour; split the contour if some are inside and some outside.

## Quick self-check
1. State Cauchy's integral theorem. - The closed-contour integral of an analytic function in a simply connected domain is zero.
2. Evaluate ∮ dz/z over |z| = 2. - 2πi.
3. When can you use the antiderivative method? - When f is analytic in a simply connected domain containing the path.
