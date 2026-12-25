# Linear Algebra and Complex Analysis (MA201) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module studies conformal mappings: analytic functions viewed as transformations of the complex plane. It covers elementary mappings such as \(z^2\), \(e^z\), \(1/z\), linear fractional transformations and the cross ratio, with attention to how circles and lines are mapped.

## Geometry of analytic functions and conformal mapping

A mapping \(w=f(z)\) is **conformal** where \(f\) is analytic and \(f'(z)\neq 0\): it preserves angles between curves, both in magnitude and orientation.

- Analytic functions are locally rotations plus scalings: \(f'(z)\) gives the magnification and rotation.
- Where \(f'=0\), angles may be multiplied (not preserved), e.g. \(w=z^2\) doubles angles at the origin.
- Translation, rotation, scaling and inversion are the elementary building blocks.

## The mapping \(w=z^2\)

Writing \(z = re^{i\theta}\), \(w = r^2 e^{2i\theta}\).

- Angles at the origin are doubled; the mapping is conformal except at \(z=0\).
- The first quadrant \(0<\theta<\pi/2\) maps onto the upper half plane.
- Lines through the origin become lines; circles centred at the origin become circles.

**Exam tip:** For \(w=z^2\) questions, always state that it is not conformal at \(z=0\) because \(f'(0)=0\).

## Conformality of \(w=e^z\)

With \(z = x+iy\), \(w = e^x e^{iy}\).

- Vertical strips \(0<y<\pi\) map onto the upper half plane.
- Horizontal lines \(y=c\) map to rays with argument \(c\); vertical lines \(x=c\) map to circles \(|w|=e^c\).
- \(f'(z)=e^z\neq 0\) everywhere, so the mapping is conformal everywhere.

## The mapping \(w = z + 1/z\)

- \(w = z + 1/z\) maps circles \(|z|=r\) to ellipses (for \(r\neq 1\)) and the unit circle to the segment \([-2,2]\) on the real axis.
- The Joukowski mapping is used in aerodynamics to map a circle to an aerofoil shape.
- It is conformal where \(1 - 1/z^2 \neq 0\), i.e. \(z \neq \pm 1\).

## Properties of \(w=1/z\)

Inversion \(w=1/z = \bar z/|z|^2\).

- It maps circles and lines to circles and lines: a circle not through the origin maps to a circle; one through the origin maps to a line.
- It is conformal except at \(z=0\), and maps the upper half plane to the lower half plane (with orientation reversed).
- Combined with rotation and scaling it generates \(w = (az+b)/(cz+d)\).

## Circles and straight lines, extended complex plane, fixed points

The **extended complex plane** adds \(\infty\), making lines into circles through \(\infty\) ("generalized circles").

- Linear fractional transformations map generalized circles to generalized circles.
- **Fixed points** satisfy \(z = \frac{az+b}{cz+d}\), i.e. \(cz^2 + (d-a)z - b = 0\).
- A transformation with two fixed points can be written in normal form as \(\frac{w-\alpha}{w-\beta} = K\frac{z-\alpha}{z-\beta}\).

## Special linear fractional transformations, cross ratio, mapping of disks and half planes

The **cross ratio** of four points is

\[ (z_1,z_2;z_3,z_4) = \frac{(z_3-z_1)(z_4-z_2)}{(z_3-z_2)(z_4-z_1)}. \]

- It is invariant under every linear fractional transformation.
- A transformation mapping three points \(z_1,z_2,z_3\) to \(w_1,w_2,w_3\) is found by equating cross ratios.
- To map a half plane to a disk, send a point in the region to the centre and a boundary point to \(\infty\), e.g. \(w = \frac{z-z_0}{z-\bar z_0}\) maps the upper half plane to the unit disk when \(\mathrm{Im}\,z_0>0\).

**Exam tip:** Cross ratio is the fastest route for "map this region to the unit disk" problems; fix three boundary points to determine the map.

## Conformal mapping by \(w=\sin z\) and \(w=\cos z\)

- \(\sin z = \sin x\cosh y + i\cos x\sinh y\); \(\cos z\) is \(\sin(z+\pi/2)\).
- Horizontal strips of width \(\pi\) map onto half planes or ellipses; the strip \(-\pi/2 < x < \pi/2\) maps one-to-one onto a region bounded by hyperbolas.
- Both are conformal where the derivative is nonzero: \((\sin z)'=\cos z\neq 0\), i.e. \(z\neq \pi/2+n\pi\).

## Quick self-check

1. **What condition makes an analytic mapping conformal?** \(f'(z)\neq 0\).
2. **What does \(w=1/z\) do to a circle through the origin?** It maps it to a straight line.
3. **What is the cross ratio used for?** It is invariant under linear fractional transformations, so it determines the map sending three points to three prescribed images.
