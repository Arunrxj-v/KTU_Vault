# Linear Algebra and Complex Analysis (MA201) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module applies the Laurent series to classify singularities and evaluate integrals by residues. It culminates in the residue theorem and its use for computing real integrals of trigonometric rational functions and improper integrals over the real line.

## Singularities, zeros and poles

A point \(z_0\) is a **singularity** of \(f\) if \(f\) is not analytic there. If the Laurent series around \(z_0\) has principal part \(\sum_{n\ge1} c_{-n}(z-z_0)^{-n}\):

- **Removable singularity:** no negative powers (e.g. \(\sin z / z\) at 0).
- **Pole of order \(m\):** the lowest power is \((z-z_0)^{-m}\), i.e. \(c_{-m}\neq0\) and \(c_{-n}=0\) for \(n>m\).
- **Essential singularity:** infinitely many negative powers (e.g. \(e^{1/z}\) at 0).

A **zero** of order \(m\) at \(z_0\) means \(f(z)=(z-z_0)^m g(z)\) with \(g(z_0)\neq0\). If \(f = p/q\), poles occur where \(q=0\) (unless cancelled by zeros of \(p\)).

**Exam tip:** A pole of order \(m\) of \(1/f\) corresponds to a zero of order \(m\) of \(f\); use this for rational functions.

## Residue integration method and formulas for residues

The residue of \(f\) at \(z_0\) is the coefficient \(c_{-1}\) in its Laurent series there:

\[ \operatorname{Res}_{z=z_0} f = c_{-1}. \]

Practical formulas:

- **Simple pole:** \(\operatorname{Res}_{z_0} f = \lim_{z\to z_0} (z-z_0) f(z)\). For \(f=p/q\): \(p(z_0)/q'(z_0)\).
- **Pole of order \(m\):** \(\operatorname{Res}_{z_0} f = \frac{1}{(m-1)!}\lim_{z\to z_0}\frac{d^{m-1}}{dz^{m-1}}\big[(z-z_0)^m f(z)\big]\).
- **Essential singularity:** read \(c_{-1}\) directly from the Laurent series.

## Residue theorem and several singularities inside the contour

If \(f\) is analytic inside and on a simple closed contour \(C\) except at isolated singularities \(z_1,\dots,z_k\) inside \(C\), then

\[ \oint_C f(z)\,dz = 2\pi i \sum_{j=1}^{k} \operatorname{Res}_{z=z_j} f(z). \]

- Sum over all singularities enclosed by \(C\), counting their residues with the given orientation.
- Singularities outside \(C\) do not contribute.
- For a positively oriented contour, the integral is \(2\pi i\) times the sum of residues inside.

**Exam tip:** Draw the contour and mark the poles before computing; the commonest error is including a pole that lies outside.

## Evaluation of real integrals: rational functions of \(\sin\theta\) and \(\cos\theta\)

For \(I = \int_0^{2\pi} R(\sin\theta, \cos\theta)\,d\theta\), put \(z = e^{i\theta}\):

\[ \cos\theta = \frac{z+z^{-1}}{2}, \qquad \sin\theta = \frac{z-z^{-1}}{2i}, \qquad d\theta = \frac{dz}{iz}. \]

The integral becomes \(\oint_{|z|=1} f(z)\,dz = 2\pi i \sum \text{residues inside the unit circle}\).

Example: \(\int_0^{2\pi}\frac{d\theta}{5+3\cos\theta} = \frac{\pi}{2}\) after computing the residues at \(z=-1/3\) inside the unit circle.

## Evaluation of \(\int_{-\infty}^{\infty} f(x)\,dx\) (Type I)

If \(f(z)\) has no poles on the real axis and \(|f(z)|\le M/|z|^2\) for large \(|z|\) (so the integral over the semicircle vanishes), then

\[ \int_{-\infty}^{\infty} f(x)\,dx = 2\pi i \sum_{\text{Im}\,z>0} \operatorname{Res} f(z). \]

- Close the contour in the upper half plane for the above formula.
- If \(f\) has poles on the real axis, take the Cauchy principal value with half-residues at those poles.
- For \(f = P/Q\) with \(\deg Q \ge \deg P + 2\), the semicircle contribution tends to zero.

**Exam tip:** Verify the degree condition before applying the theorem; otherwise the large-arc integral may not vanish.

## Type I integrals from 0 to \(\infty\)

For even integrands, \(\int_0^{\infty} f(x)dx = \frac12\int_{-\infty}^{\infty}f(x)dx\), so the same residue method applies.

- If \(f\) is not even, use a different contour (e.g. a keyhole or a sector) or an auxiliary function.
- Integrals like \(\int_0^\infty \frac{dx}{1+x^4}\) are handled by the even-function shortcut.

## Quick self-check

1. **How do you classify a pole from the Laurent series?** By the lowest negative power present; its order is the pole order.
2. **State the residue theorem.** \(\oint_C f\,dz = 2\pi i\sum \operatorname{Res}\) at singularities inside \(C\).
3. **What substitution converts trigonometric integrals to contour integrals?** \(z=e^{i\theta}\), with \(\cos\theta = (z+z^{-1})/2\), \(\sin\theta = (z-z^{-1})/(2i)\), \(d\theta = dz/(iz)\).
