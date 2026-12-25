# Theory of Elasticity (RAT433) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module solves two-dimensional problems in Cartesian and polar coordinates using Airy's stress function. It covers plane stress versus plane strain, beams, stress concentration and the circular hole, axisymmetric stress, and the thick-walled cylinder under internal and external pressure.

## Cartesian coordinates: plane stress and plane strain
- **Plane stress** (thin plate): σz = τxz = τyz = 0, so εz = -(ν/E)(σx + σy).
- **Plane strain** (long body): εz = γxz = γyz = 0, so σz = ν(σx + σy).

For plane strain the effective modulus is E/(1-ν²), which is why the same solution form applies with modified constants.

## Airy's stress function
Choose φ(x, y) such that
- **σx = ∂²φ/∂y², σy = ∂²φ/∂x², τxy = -∂²φ/∂x∂y**

These satisfy equilibrium with zero body force. Compatibility then requires the biharmonic equation:
**∇⁴φ = ∂⁴φ/∂x⁴ + 2∂⁴φ/∂x²∂y² + ∂⁴φ/∂y⁴ = 0**

The stress-function method for plane stress and plane strain is the same; only the elastic constants in the displacement relations differ.

## Airy's function for simple beams
A polynomial φ gives simple beam fields:
- Pure bending: φ = (M/2I) y² gives σx = M/I, the familiar bending stress.
- Cantilever with an end load: a cubic term gives bending plus shear.
- Simply supported beam under UDL: higher-order terms give σx = My/I together with transverse shear and a small σy.

**Narrow cantilever of rectangular section under edge load P** (length L, depth 2c, width b, I = 2bc³/3):
- σx = -Pxy/I (x measured from the free end)
- τxy = -P(c² - y²)/(2I)
- σy = 0
- Tip deflection δ = PL³/(3EI)

The shear stress is parabolic across the depth and zero at the top and bottom surfaces.

**Simply supported beam under UDL:** the bending stress follows σx = My/I with M the local moment; the elasticity solution adds a parabolic shear stress and a transverse σy, which elementary theory neglects.

## Stress concentration
Geometric discontinuities (holes, notches, fillets) raise the local stress above the nominal value. The factor **Kt = σmax/σnominal** depends on geometry and loading. Ductile materials may yield locally; brittle materials are more sensitive.

## Infinite plate with a circular hole
For a far-field uniaxial tension σ (Kirsch solution), with hole radius a:
- σθ at the hole edge = σ(1 - 2cos2θ)
- **Maximum σθ = 3σ** at θ = 90° (the sides perpendicular to the load)
- Minimum σθ = -σ at θ = 0° (top and bottom)

For **biaxial** loading, superpose solutions: equal biaxial tension gives σθ = 2σ at the edge; unequal tension σx, σy gives σθ = 3σy - σx at the most critical point.

**Exam tip:** The uniaxial 3× factor and the biaxial 2× factor are standard results worth memorising.

## General equations in polar coordinates
Equilibrium (body forces R, Θ):
- ∂σr/∂r + (1/r)∂τrθ/∂θ + (σr - σθ)/r + R = 0
- ∂τrθ/∂r + (1/r)∂σθ/∂θ + 2τrθ/r + Θ = 0

With Airy's function φ(r, θ):
- **σr = (1/r)∂φ/∂r + (1/r²)∂²φ/∂θ²**
- **σθ = ∂²φ/∂r²**
- **τrθ = -(∂/∂r)((1/r)∂φ/∂θ)**

## Stress distribution symmetrical about an axis
For no θ dependence, φ = A ln r + B r² + C r² ln r + D, giving
- σr = A/r² + 2B + C(2 ln r + 1)
- σθ = -A/r² + 2B + C(2 ln r + 3)

A/r² is the "Lamé" term (internal or external pressure), C the rotating-cylinder/thermal term.

## Thick-walled cylinder under internal and external pressure
With internal radius a, external radius b, internal pressure pi and external pressure po (Lamé):
- **σr = (a²pi - b²po)/(b² - a²) - [a²b²(pi - po)]/[r²(b² - a²)]**
- **σθ = (a²pi - b²po)/(b² - a²) + [a²b²(pi - po)]/[r²(b² - a²)]**

For pi only: σr = -pi at r = a and 0 at r = b; hoop stress is maximum at the bore, σθ = pi(b² + a²)/(b² - a²). If b is much larger than a, σθ approaches pi - the thin-cylinder limit.

## Quick self-check
1. Write the boundary conditions for a thick cylinder under internal pressure only. - σr = -pi at r = a; σr = 0 at r = b.
2. What is Kt at the edge of a circular hole under uniaxial tension? - About 3 (σθ = 3σ).
3. What is the biharmonic equation for Airy's function? - ∇⁴φ = 0.
