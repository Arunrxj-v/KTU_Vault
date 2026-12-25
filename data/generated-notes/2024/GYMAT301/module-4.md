# Mathematics for Physical Science (GYMAT301) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies the local behaviour of analytic functions - Taylor, Maclaurin and Laurent series, zeros and isolated singularities - and develops residues and the residue theorem into a practical method for evaluating real integrals.

## Taylor and Maclaurin series
If f is analytic in |z - z₀| < R, then
f(z) = Σ_{n=0}^∞ f^{(n)}(z₀)(z - z₀)^n/n!, valid inside the largest circle where f is analytic.
- The **Maclaurin series** is the case z₀ = 0: e^z = Σ z^n/n!, sin z = Σ (-1)^n z^{2n+1}/(2n+1)!, cos z = Σ (-1)^n z^{2n}/(2n)! and 1/(1 - z) = Σ z^n for |z| < 1.
- The radius of convergence is the distance from z₀ to the nearest singularity.
- Use known series and algebra: e.g. 1/(1 + z²) = Σ (-1)^n z^{2n}, |z| < 1.

## Laurent series
In an annulus r < |z - z₀| < R where f is analytic,
f(z) = Σ_{n=-∞}^{∞} a_n (z - z₀)^n, with a_n = (1/(2πi)) ∮ f(z)/(z - z₀)^{n+1} dz.
- **Example:** e^{1/z} = 1 + 1/z + 1/(2z²) + ... for |z| > 0.
- **Exam tip:** Partial fractions plus geometric series is the fastest route to Laurent expansions.

## Singularities: isolated, poles, essential, removable
An isolated singularity z₀ has a punctured neighbourhood where f is analytic. Classify by the Laurent series:
- **Removable:** no negative powers (e.g. sin z / z at 0); the limit exists and f(z₀) can be redefined.
- **Pole:** finitely many negative powers, ending at a_{-m} ≠ 0 - a pole of order m (e.g. 1/z² has order 2).
- **Essential:** infinitely many negative powers (e.g. e^{1/z} at 0); the behaviour near z₀ is wild (Picard's theorem).

## Zeros of analytic functions; poles and zeros
- z₀ is a **zero of order m** of f if f(z₀) = 0 and f^{(k)}(z₀) = 0 for k < m, with f^{(m)}(z₀) ≠ 0; locally f(z) = (z - z₀)^m φ(z) with φ(z₀) ≠ 0.
- Poles and zeros are reciprocal: if f has a zero of order m at z₀, then 1/f has a pole of order m there.
- For f = g/h with g(z₀) ≠ 0 and h having a zero of order m at z₀, f has a pole of order m at z₀.
- **Example:** (z - 1)/(z² + 1) has simple poles at z = ±i.

## Formulas for residues and the residue theorem
The **residue** is Res(f, z₀) = a_{-1}, the coefficient of 1/(z - z₀) in the Laurent series.
- Removable singularity: residue 0.
- Simple pole: Res = lim_{z→z₀} (z - z₀) f(z); for f = g/h, Res = g(z₀)/h′(z₀) when h(z₀) = 0 and h′(z₀) ≠ 0.
- Pole of order m: Res = (1/(m-1)!) lim_{z→z₀} d^{m-1}/dz^{m-1} [(z - z₀)^m f(z)].
**Residue theorem:** if C is a simple closed positively oriented contour and f is analytic inside and on C except for isolated singularities z_k inside, then
∮_C f(z) dz = 2πi Σ_k Res(f, z_k).
- **Example:** ∮ e^z/(z(z - 1)) dz around |z| = 2 equals 2πi[Res(0) + Res(1)] = 2πi[-1 + e].

## Residue integration of rational functions of cos θ and sin θ
For I = ∫₀^{2π} R(cos θ, sin θ) dθ with R rational and finite on the circle, set z = e^{iθ}: cos θ = (z + z^{-1})/2, sin θ = (z - z^{-1})/(2i), dθ = dz/(iz).
Then I = ∮_{|z|=1} R(...) dz/(iz) = 2πi Σ residues inside the unit circle.
- **Example:** ∫₀^{2π} dθ/(2 + cos θ): the poles are z = -2 ± √3; only z = -2 + √3 lies inside, and the integral equals 2π/√3.
- **Exam tip:** Check that R has no pole on |z| = 1 and include only residues inside the unit circle.

## Quick self-check
1. Classify the singularity of 1/z³ at 0. - A pole of order 3.
2. What is the residue of f at a removable singularity? - 0.
3. State the residue theorem. - ∮_C f dz = 2πi times the sum of residues inside C.
