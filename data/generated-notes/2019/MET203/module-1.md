# Mechanics Of Fluids (MET203) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces fluid properties and fluid statics: the mass/weight/volume relationships, viscosity, pressure and Pascal's law, buoyancy and equilibrium, hydrostatic forces under acceleration, and surface tension. These are the foundations for all later flow analysis.

## Fluid Properties
For a liquid: **specific gravity** S = ρ/ρ_water; **specific mass** (density) ρ = mass/volume; **specific weight** w = ρg; **specific volume** v = 1/ρ.
Example: for S = 3.0, ρ = 3000 kg/m³, w = 3000 × 9.81 = 29.43 kN/m³, and v = 1/3000 = 3.33 × 10⁻⁴ m³/kg. Viscosity μ relates shear stress to velocity gradient: **τ = μ du/dy** (Newton's law of viscosity); kinematic viscosity ν = μ/ρ.

## Pascal's Law
Pressure applied to an enclosed fluid is transmitted equally in all directions and acts normally to the containing surface. Applications: hydraulic jack, hydraulic brakes, manometers. Pressure at depth h in a static fluid: **p = ρgh** (plus surface pressure). In a U-tube manometer, pressure differences balance the fluid columns; gauge pressure is p_atm-relative.

## Viscosity and Shear Flow
For a thin plate of area A between two oils of viscosities μ₁ and μ₂ separated by gaps, the shear force on each side is τ = μ du/dy, with linear velocity distribution. If the plate sits at distances y and h − y from the two fixed walls, the forces balance when μ₁/y = μ₂/(h − y); the pull is minimised at a different position obtained by differentiating the total force. This is a standard application combining Newton's law with equilibrium.

## Buoyancy and Equilibrium of Floating Bodies
**Archimedes' principle:** the buoyant force equals the weight of fluid displaced, F_b = ρ_fluid g V_submerged.
- A body floats in equilibrium when weight = buoyant force.
- For a cube straddling two layers (water over mercury), the weight equates to the sum of displacements in each layer: W = ρ_w g V_w + ρ_Hg g V_Hg - solve for the submerged depth.
- Stability of floating bodies depends on the metacentric height GM = BM − BG; positive GM is stable.

## Fluid Masses Under Acceleration
For a tank accelerating horizontally at a, the free surface tilts with slope **tanθ = a/g**. In a rectangular tank of length L, the height difference across the tank is Δh = (a/g)L.
- Just no spilling: the free surface at one end reaches the top.
- Front bottom corner just exposed: the free surface at the front reaches the bottom.
Both conditions follow from the geometry of the tilted plane and conservation of the liquid volume.

## Surface Tension
Surface tension σ (N/m) makes a liquid surface behave like a stretched membrane; the pressure jump across a curved surface is Δp = σ(1/R₁ + 1/R₂) (\u0394p = 2σ/R for a droplet).
Splitting a drop of radius R into n equal droplets of radius r (r = R n^{−1/3}): the work required is
**W = σ ΔA = σ (4πn r² − 4πR²) = 4πσR²(n^{1/3} − 1).**
For R = 0.5 mm, n = 64: W = 4π(0.073)(0.0005)²(4 − 1) ≈ 6.9 × 10⁻⁷ J.

**Exam tip:** For droplet-splitting problems, volume is conserved - find the new radius from R³ = n r³.

## Quick self-check
1. *What is specific volume?* - Volume per unit mass, v = 1/ρ.
2. *State Archimedes' principle.* - The buoyant force on a body equals the weight of the fluid it displaces.
3. *What is the slope of the free surface in a linearly accelerating tank?* - tan θ = a/g.
