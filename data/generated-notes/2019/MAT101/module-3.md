# Linear Algebra And Calculus (MAT101) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops multiple integration. It covers double integrals in Cartesian coordinates, reversing the order of integration, polar coordinates, applications to area, volume, mass and centre of gravity, and triple integrals in Cartesian, cylindrical and spherical coordinates.

## Double Integrals (Cartesian)
For a region R: a ≤ x ≤ b, g₁(x) ≤ y ≤ g₂(x),
**∬_R f(x, y) dA = ∫_a^b ∫_{g₁(x)}^{g₂(x)} f(x, y) dy dx.**
Evaluate the inner integral first. Fubini's theorem allows swapping the order when f is continuous on a rectangle. For simple regions, x runs over constants and y over functions of x (type I), or the reverse (type II).

**Exam tip:** Sketch the region before integrating - it makes the limits obvious.

## Reversing the Order of Integration
When the given order is hard (e.g., ∫₀⁴ ∫_{x²}^{...}), sketch the region, express it with the other variable outer, and rewrite the limits. Example: ∫₀⁴ ∫_{√y}^{2} (e^{x³}/√y) dx dy is evaluated by reversing to ∫₀² ∫₀^{x²} (e^{x³}/√y) dy dx, because e^{x³} has no elementary antiderivative in x.

## Change of Coordinates (Cartesian to Polar)
With x = r cosθ, y = r sinθ, the Jacobian is
**|∂(x,y)/∂(r,θ)| = r**, so dA = r dr dθ.
A disk x² + y² ≤ a² becomes 0 ≤ r ≤ a, 0 ≤ θ ≤ 2π; a circle-sector limit becomes a θ-range. Example: area between x² + y² = 4, y = x and the y-axis in the first quadrant: ∫_{π/4}^{π/2} ∫₀² r dr dθ = π/2.

## Areas and Volumes using Double Integrals
- **Area** = ∬_R 1 dA.
- **Volume** under z = f(x, y) over R = ∬_R f(x, y) dA.
- Example: volume bounded by the cylinder x² + y² = 4 and the planes y + z = 4, z = 0 is ∬ (4 − y) dA over the disk = 16π.

## Mass and Centre of Gravity of Inhomogeneous Laminas
For a lamina with density ρ(x, y):
- **Mass** M = ∬_R ρ dA.
- **Moments** M_x = ∬_R y ρ dA, M_y = ∬_R x ρ dA.
- **Centre of gravity** (x̄, ȳ) = (M_y/M, M_x/M).

## Triple Integrals and Volume
∭_V f(x, y, z) dV over a box or a z-simple region: integrate over the z-limits first:
**∭_V f dV = ∬_D [∫_{z₁(x,y)}^{z₂(x,y)} f dz] dA.**
**Volume** = ∭_V 1 dV. Example: volume under z = 4 − x − 2y over the rectangle 0 ≤ x ≤ 2, 0 ≤ y ≤ 1.

## Triple Integrals in Cylindrical and Spherical Coordinates
- **Cylindrical:** x = r cosθ, y = r sinθ, z = z; dV = r dz dr dθ. Natural for cylinders and cones.
- **Spherical:** x = ρ sinφ cosθ, y = ρ sinφ sinθ, z = ρ cosφ; **dV = ρ² sinφ dρ dφ dθ**. Natural for spheres and cones.
- Example: ∭ √(1 − x² − y² − z²) dV over the unit sphere = ∫₀^{2π}∫₀^{π}∫₀¹ √(1 − ρ²) ρ² sinφ dρ dφ dθ = π²/4.

**Exam tip:** Choose coordinates matching the boundary surfaces: cylinder → cylindrical, sphere → spherical.

## Quick self-check
1. *What is the Jacobian of the polar transformation?* - r, so dA = r dr dθ.
2. *How do you find the centre of gravity of a lamina?* - Divide its moments about the axes by its mass: (M_y/M, M_x/M).
3. *Which coordinate system suits a cone and a sphere?* - Spherical coordinates, where both boundaries become simple limits on φ and ρ.
