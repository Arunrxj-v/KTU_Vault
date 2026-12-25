# Mechanics Of Fluids (MET203) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies momentum and energy principles to flowing fluids: the forces acting in a flow and Euler's equation, Bernoulli's equation with its energy lines, and the measurement of velocity and discharge with pitot tubes and venturi meters. It also covers head loss and flow direction between pipe sections.

## Forces in Fluid Flow and Euler's Equation
Forces on a fluid element: pressure, gravity, viscous shear, surface tension and inertia.
Euler's equation (inviscid, along a streamline):
**ρ (∂V/∂t + V ∂V/∂s) = −∂p/∂s − ρg ∂z/∂s.**
It considers pressure, gravity and inertia forces - not viscous forces. Integrating along a streamline for steady, incompressible, frictionless flow gives Bernoulli's equation:
**p/(ρg) + V²/(2g) + z = constant.**

## Pitot Tube and Pitot-Static Tube
- **Pitot tube** (open-ended facing the flow) measures the **stagnation pressure**: p₀/ρg = p/ρg + V²/2g.
- **Pitot-static tube** has both a stagnation opening and static pressure holes, so the difference p₀ − p directly gives V = √(2(p₀ − p)/ρ) (with a coefficient C_v ≈ 0.98).
A U-tube manometer connected across the two gives Δp = (ρ_m − ρ)g h, so V = √(2(ρ_m/ρ − 1)g h).
Example: submarine at depth with Δh = 170 mm of mercury, sea-water SG 1.026: V = √(2 × 9.81 × 0.17 × (13.6/1.026 − 1)) ≈ 6.39 m/s.

## Hydraulic Gradient Line and Total Energy Line
- **HGL** = p/(ρg) + z - the pressure head plus elevation.
- **TEL** = HGL + V²/(2g) - total head.
The TEL falls in the direction of flow because of losses; the HGL lies below it by the velocity head and drops at pipe fittings. In uniform-diameter pipes TEL and HGL are parallel, with a slope equal to the friction loss per unit length.

## Bernoulli Applications: Venturi Meter
For a horizontal venturi with inlet area A₁, throat A₂, and manometer deflection h:
**Q = C_d A₁ A₂ √(2g h_m) / √(A₁² − A₂²)**,
where h_m is the equivalent head of the flowing fluid, h_m = h(ρ_m/ρ − 1) for a mercury manometer. C_d ≈ 0.98. The throat has lower pressure because V₂ > V₁.

## Determine Direction of Flow and Head Loss
Between sections 1 and 2, compute the total head E_i = p_i/(ρg) + V_i²/(2g) + z_i. Flow goes from higher to lower total head, and
**h_loss = E₁ − E₂.**
Example: p₁ = 50 kPa, z₁ = 10 m, V₁ unknown; p₂ = 20 kPa, z₂ = 12 m, V₂ = 1.25 m/s - compute both heads and subtract.

**Exam tip:** With a discharge and diameter, V = Q/A; always convert pressure to head p/(ρg) before comparing sections.

## Quick self-check
1. *Which forces appear in Euler's equation?* - Pressure, gravity and inertia (not viscosity).
2. *What does a pitot-static tube measure that a pitot tube alone does not?* - The static pressure, hence the velocity directly from the difference.
3. *How is the direction of flow decided between two sections?* - Flow goes from the section with the higher total head to the one with lower total head.
