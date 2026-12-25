# Linear Algebra and Complex Analysis (MA201) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers complex integration: line integrals in the complex plane, Cauchy's integral theorem and formula, and the resulting series expansions (Taylor, Maclaurin and Laurent). These tools are used in Module 4 to evaluate real integrals via residues.

## Definition of complex line integrals

For a curve \(C\) given by \(z(t)\), \(a\le t\le b\), and a continuous \(f\),

\[ \int_C f(z)\,dz = \int_a^b f(z(t))\,z'(t)\,dt. \]

- The value generally depends on the path \(C\).
- Reversing orientation changes the sign; splitting \(C\) into pieces adds the integrals.
- If \(f = u+iv\) and \(dz = dx+i\,dy\), the complex integral splits into real line integrals \(\int (u\,dx - v\,dy) + i\int (u\,dy + v\,dx)\).

## First and second evaluation methods

- **First method:** parametrize the path, substitute \(z=z(t)\), \(dz=z'(t)dt\), and integrate in \(t\).
- **Second method:** use indefinite integration when \(f\) has an antiderivative \(F\) in the domain: \(\int_{z_1}^{z_2} f(z)dz = F(z_2)-F(z_1)\); this is path-independent.
- Use the second method only when \(f\) is analytic in a simply connected domain containing the path.

Example: \(\int_C z^2 dz\) from 0 to \(1+i\) equals \((1+i)^3/3\) regardless of path, since \(z^2\) is entire.

**Exam tip:** If the integrand has a singularity between the endpoints, the second method fails; parametrize instead.

## Cauchy's integral theorem, independence of path, multiply connected domains

**Cauchy's integral theorem:** if \(f\) is analytic in a simply connected domain \(D\) and \(C\) is a closed contour in \(D\), then

\[ \oint_C f(z)\,dz = 0. \]

- Consequently the integral between two points is independent of the path in \(D\).
- For multiply connected domains, the integral around the outer boundary equals the sum of integrals around inner boundaries (same orientation).
- A typical application: deform the contour through regions where \(f\) is analytic without changing the integral.

## Cauchy's integral formula and derivatives

If \(f\) is analytic inside and on a simple closed contour \(C\) and \(z_0\) is inside,

\[ f(z_0) = \frac{1}{2\pi i}\oint_C \frac{f(z)}{z-z_0}\,dz, \]

and for derivatives,

\[ f^{(n)}(z_0) = \frac{n!}{2\pi i}\oint_C \frac{f(z)}{(z-z_0)^{n+1}}\,dz. \]

- This gives a quick way to evaluate integrals of the form \(\oint \frac{g(z)}{(z-z_0)^{n+1}}dz = \frac{2\pi i}{n!}g^{(n)}(z_0)\).
- It also proves that analytic functions are infinitely differentiable.
- Applications include evaluating real integrals and computing residues indirectly.

**Exam tip:** Check that the singular point lies inside the contour before applying the formula; otherwise the integral is zero.

## Taylor and Maclaurin series

If \(f\) is analytic at \(z_0\), then near \(z_0\)

\[ f(z) = \sum_{n=0}^{\infty} \frac{f^{(n)}(z_0)}{n!}(z-z_0)^n, \]

with radius of convergence at least the distance to the nearest singularity; the Maclaurin series is the case \(z_0=0\).

- Standard expansions: \(e^z\), \(\sin z\), \(\cos z\), \(\frac{1}{1-z}=\sum z^n\) for \(|z|<1\).
- Practical methods: substitute, multiply series, differentiate or integrate known series.
- Power series as Taylor series: any convergent power series is the Taylor series of its sum.

## Laurent's series

If \(f\) is analytic in the annulus \(r<|z-z_0|<R\), then

\[ f(z) = \sum_{n=-\infty}^{\infty} c_n (z-z_0)^n, \qquad c_n = \frac{1}{2\pi i}\oint_C \frac{f(z)}{(z-z_0)^{n+1}}dz. \]

- The negative-power part is the **principal part**, which classifies the singularity.
- It is valid in an annulus, unlike the Taylor series which needs analyticity at the centre.
- Example: \(e^{1/z} = 1 + 1/z + 1/(2!z^2) + \dots\) for \(|z|>0\).

**Exam tip:** For Laurent expansions about \(0\), rewrite \(f\) in powers of \(z\) converging in the stated annulus; the coefficient \(c_{-1}\) is the residue used in Module 4.

## Quick self-check

1. **When does a closed contour integral vanish?** When the integrand is analytic inside and on the contour.
2. **What does Cauchy's integral formula compute?** The value of an analytic function at an interior point from its boundary values.
3. **What distinguishes a Laurent series from a Taylor series?** The Laurent series allows negative powers and converges in an annulus around a singularity.
