# Mathematics for Electrical Science and Physical Science – 2 (GYMAT201) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module develops multiple integration: double integrals over plane regions, techniques for evaluating them (order reversal, polar coordinates), geometric applications to area and volume, and triple integrals in Cartesian and cylindrical coordinates.
## Double integrals
A double integral ∬_R f(x, y) dA is defined as a limit of Riemann sums and evaluated as an iterated integral over the region R.
- For a rectangular region: ∫_a^b ∫_c^d f(x, y) dy dx.
- For a y-simple region: ∫_a^b ∫_{g1(x)}^{g2(x)} f(x, y) dy dx.
- Fubini's theorem lets you integrate in either order when R is a rectangle and f is continuous.
## Reversing the order of integration
Some integrands have no elementary inner antiderivative; reversing dx dy to dy dx makes them solvable.
- Sketch R first and rewrite its boundary inequalities.
- Example: ∫_0^1 ∫_x^1 e^(y²) dy dx = ∫_0^1 ∫_0^y e^(y²) dx dy = (e − 1)/2.
**Exam tip:** a sketch of the region is worth marks and prevents wrong limits.
## Change of coordinates (Cartesian to polar)
With x = r cos θ, y = r sin θ, the area element becomes dA = r dr dθ (Jacobian J = r).
- Use polar form when R is a disc, annulus or sector, or when the integrand contains x² + y².
- Limits: θ from 0 to 2π for a full disc, r from 0 to the radius.
## Areas and volumes by double integrals
- Area of R = ∬_R 1 dA.
- Volume under z = f(x, y) over R = ∬_R f(x, y) dA; the same integral gives the volume between two surfaces using their difference.
## Triple integrals
∭_T f(x, y, z) dV integrates over a solid T, evaluated as three successive single integrals.
- In Cartesian coordinates dV = dz dy dx, with limits from the solid's bounding surfaces.
- Volume of T = ∭_T 1 dV.
- In cylindrical coordinates x = r cos θ, y = r sin θ, z = z, so dV = r dz dr dθ; use it for cylinders, cones and paraboloids.
- Example: the volume of a cylinder r ≤ a, 0 ≤ z ≤ h is ∫_0^{2π} ∫_0^a ∫_0^h r dz dr dθ = πa²h.
## Quick self-check
1. What is dA in polar coordinates? r dr dθ.
2. Reverse the order of ∫_0^1 ∫_x^1 f dy dx. ∫_0^1 ∫_0^y f dx dy.
3. Volume of a sphere of radius a by triple integrals? 4πa³/3, using an appropriate coordinate system.
