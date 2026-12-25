# Mechanics Of Fluids (MET203) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers boundary-layer theory and dimensional analysis. It studies how a boundary layer grows on a flat plate, when it separates, and how drag is estimated from a velocity profile, then applies the Buckingham π theorem to derive similarity criteria and design model tests.

## Boundary Layer Concepts
When a fluid flows over a surface, the velocity varies from zero at the wall (no slip) to the free-stream value U∞ at the boundary-layer edge δ. The boundary layer is:
- **Laminar** near the leading edge (Re_x < ~5×10⁵), described by the Blasius solution;
- **Turbulent** further downstream, with a thin laminar sublayer near the wall.

Useful measures: displacement thickness δ* = ∫₀^δ (1 − u/U∞) dy, and momentum thickness θ = ∫₀^δ (u/U∞)(1 − u/U∞) dy.

## Separation: Attached, Detached or Verge
The criterion is the velocity gradient at the wall:
- **(∂u/∂y)_{y=0} > 0:** attached flow (favourable pressure gradient, accelerating).
- **(∂u/∂y)_{y=0} = 0:** on the verge of separation (zero wall shear, dp/dx equivalent to the critical adverse gradient).
- **(∂u/∂y)_{y=0} < 0:** separated (detached) flow - adverse pressure gradient, backflow, wake formation.
Separation increases form drag (e.g. bluff bodies, diffusers); streamlining delays it.

## Drag Coefficient from a Velocity Profile
For the profile u/U∞ = (3/2)(y/δ) − (1/2)(y/δ)³ with δ = √(280νx/(13U∞)):
- momentum thickness θ = ∫₀^δ (u/U∞)(1 − u/U∞) dy = 39δ/280;
- local drag coefficient from the momentum-integral equation τ_w/(ρU∞²) = dθ/dx gives
**C_fx = 0.646/√(Re_x)** (laminar Blasius-type result).
The drag force on one side of a plate length L is F = (1/2)ρU∞² L × average C_f.

## Dimensional Analysis
To derive relations between physical quantities (e.g. pressure drop Δp in a pipe depending on D, L, V, ρ, μ, ε):
1. Write Δp = f(D, L, V, ρ, μ, ε).
2. Count variables n and fundamental dimensions m (M, L, T) - the number of π terms is n − m.
3. Choose **repeating variables** that: include all dimensions, do not form a dimensionless group among themselves, and are preferably one geometric (D), one kinematic (V), one fluid property (ρ).
4. Form each π term as the product of the repeating variables raised to unknown powers times one remaining variable; solve by dimension matching.
Result: Δp/(ρV²) = φ(L/D, ε/D, Re) - the standard friction-factor form.
**Exam tip:** Selection rule - the repeating variables must contain all the fundamental dimensions and must not themselves be dimensionless combinations.

## Model Testing and Similarity
Geometric, kinematic and dynamic similarity are required. Dynamic similarity needs equal dimensionless groups:
- **Reynolds similarity** Re_m = Re_p for fully enclosed flows (pipe flow, submarines, aircraft at low speed).
- **Froude similarity** Fr_m = Fr_p for free-surface flows (ships, open channels, weirs).
- If both Re and Fr must match simultaneously, scale distortion or a different model fluid is needed - a common two-part exam question.

## Quick self-check
1. *How do you decide whether a boundary layer has separated?* - By the sign of (∂u/∂y) at the wall: negative means separation.
2. *What makes good repeating variables?* - They must span all fundamental dimensions and be dimensionally independent of each other.
3. *Which similarity governs ship model tests?* - Froude similarity (wave-making dominates).
