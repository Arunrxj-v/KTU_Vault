# Advanced Mechanics of Solids (ME202) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module specializes the elasticity equations to two-dimensional polar coordinates, which suit circular geometries such as disks, cylinders and plates with holes. Airy's stress function and the polynomial method are applied to a cantilever, a thick cylinder (Lamé) and a small hole in a loaded plate (Kirsch).

## Equilibrium equations in polar coordinates
For a plane element with no body forces, force balance gives:
- Radial: ∂σr/∂r + (1/r)∂τrθ/∂θ + (σr - σθ)/r = 0.
- Tangential: ∂τrθ/∂r + (1/r)∂σθ/∂θ + 2τrθ/r = 0.
- The terms with 1/r come from the curvature of the coordinate lines and disappear in Cartesian form.
**Exam tip:** Dropping the (σr - σθ)/r term is the most common mistake in polar derivations.

## Strain-displacement relations (2D polar)
- εr = ∂u/∂r
- εθ = u/r + (1/r)∂v/∂θ
- γrθ = (1/r)∂u/∂θ + ∂v/∂r - v/r
- Compatibility in the absence of body forces requires ∇²(σr + σθ) = 0, a form of the Beltrami-Michell equation.

## Airy stress function and the biharmonic equation
A scalar Φ(r, θ) chosen so that equilibrium is satisfied identically:
- σr = (1/r)∂Φ/∂r + (1/r²)∂²Φ/∂θ²
- σθ = ∂²Φ/∂r²
- τrθ = -∂/∂r[(1/r)∂Φ/∂θ]
Compatibility demands ∇⁴Φ = 0, where ∇² = ∂²/∂r² + (1/r)∂/∂r + (1/r²)∂²/∂θ².
**Exam tip:** The standard algorithm is: choose Φ, verify ∇⁴Φ = 0, then satisfy the boundary conditions.

## Polynomial method of solution
- Pick simple polynomials in r and θ that satisfy the biharmonic equation by inspection, e.g. Φ = A r², Φ = A r²θ, Φ = A r² cos 2θ, Φ = A ln r.
- Determine the constants from boundary conditions and superpose solutions.
- The term Φ = A r²θ is valid only in a sector, since the resulting stresses must remain single-valued.
**Exam tip:** Start with A r²θ for a cantilever-type sector problem and with A ln r for a pressured cylinder or hole.

## Bending of a cantilever with end load
- With an end load P at the free end of a rectangular section, the Airy solution gives σx = -Pxy/I, σy = 0 and τxy = P(c² - y²)/(2I).
- The parabolic shear stress distribution is statically equivalent to the end force, so the solution is valid away from the point of application (Saint-Venant's principle).
- The maximum bending stress is at the fixed end: σmax = P L c/I.

## Lamé's problem: thick cylinder
For a cylinder a ≤ r ≤ b under internal pressure p_i and external pressure p_o:
- σr = (a²p_i - b²p_o)/(b² - a²) - a²b²(p_i - p_o)/[r²(b² - a²)]
- σθ = (a²p_i - b²p_o)/(b² - a²) + a²b²(p_i - p_o)/[r²(b² - a²)]
- With internal pressure only, the maximum hoop stress is at r = a: σθ,max = p_i(b² + a²)/(b² - a²).
**Exam tip:** Always check σr(a) = -p_i and σr(b) = -p_o to catch sign errors.

## Stress concentration: small hole in a large plate (Kirsch)
- A large plate under uniaxial tension σ with a circular hole of radius a has tangential stress at the edge σθ = σ(1 - 2 cos 2θ).
- At θ = ±90° the stress reaches σθ = 3σ; at θ = 0 it is -σ.
- The stress concentration factor Kt = σmax/σnominal = 3, independent of hole size and material.
**Exam tip:** Kt = 3 is a standard check result; under biaxial or shear loading the factor differs, so match the loading case.

## Quick self-check
1. Write the radial equilibrium equation in polar coordinates. → ∂σr/∂r + (1/r)∂τrθ/∂θ + (σr - σθ)/r = 0.
2. What equation must an Airy stress function satisfy in a body-force-free region? → ∇⁴Φ = 0 (biharmonic).
3. What is the stress concentration factor for a circular hole in a plate under uniaxial tension? → 3.
