# Fluid Mechanics and Machinery (PCMET303) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with real fluid flow in pipes: laminar and turbulent regimes, viscous losses, dimensional analysis and boundary layers. It connects the theoretical Navier-Stokes equations with the engineering formulas used to size piping systems.

## Laminar and turbulent pipe flow; Reynolds number
- **Laminar flow:** fluid moves in orderly layers, governed by viscosity.
- **Turbulent flow:** eddies and random fluctuations dominate, with intense mixing.
- The **Reynolds number** Re = ρVD/μ = VD/ν decides the regime: Re < 2000 laminar, 2000-4000 transitional, > 4000 turbulent in pipe flow.
- Re also governs friction factor and heat-transfer behaviour, so it is the key dimensionless group for viscous flow.

## Shear stress and velocity distribution
- In a pipe, the shear stress varies linearly from zero at the axis to τ_w at the wall: τ = (Δp/2L) r.
- Laminar velocity profile is parabolic: u(r) = (Δp/4μL)(R² - r²), maximum at the axis.
- Turbulent profiles are flatter near the centre and steep near the wall, often approximated by a power law u/u_max = (1 - r/R)^{1/n}.

## Hagen-Poiseuille, Darcy-Weisbach and Chezy equations
- **Hagen-Poiseuille** for laminar pipe flow: Δp = 32 μ L V / D², equivalently h_f = 32μLV/(ρgD²).
- **Darcy-Weisbach:** h_f = f L V²/(2gD), the general head-loss formula with friction factor f.
- For laminar flow f = 64/Re; for turbulent flow f comes from the Moody chart or Colebrook equation.
- **Chezy's equation:** V = C√(R_h S), with R_h the hydraulic radius and S the hydraulic gradient.

## Major and minor losses; hydraulic gradient and energy line
- **Major loss** is friction along the pipe (Darcy-Weisbach).
- **Minor losses** occur at fittings: valves (K values), bends, contractions and expansions: h_m = K V²/(2g).
- The **hydraulic gradient line (HGL)** plots pressure head plus datum; the **total energy line (TEL)** plots total head and lies above the HGL by the velocity head.
- TEL always falls in the direction of flow; a pump adds head, a turbine removes it.

**Exam tip:** In series pipes, the discharge is common; in parallel pipes, the head loss is common. Use that before writing energy equations.

## Navier-Stokes equation
The Navier-Stokes equations are Newton's second law applied to a viscous fluid element:
ρ(∂V/∂t + V·∇V) = -∇p + μ∇²V + ρg
- Each term is inertia per unit volume; the right side is pressure force, viscous force and gravity.
- They reduce to Euler's equation when μ = 0, and to Hagen-Poiseuille for steady laminar pipe flow.
- They are non-linear and solved analytically only for simple cases; CFD solves them numerically.

## Dimensional analysis - Buckingham's π theorem
If a phenomenon depends on n variables involving m fundamental dimensions, it can be described by n - m dimensionless groups (π terms).
Algorithm:
1. List all variables and their dimensions.
2. Choose m repeating variables containing all fundamental dimensions.
3. Form each π by combining the repeating variables with one remaining variable.
4. Check each π is dimensionless.
Example: pressure drop in a pipe Δp = f(D, L, V, ρ, μ) yields π₁ = Δp/(ρV²), π₂ = L/D, π₃ = ρVD/μ (Re).

## Boundary layer theory
- A boundary layer is the thin region near a solid surface where velocity rises from zero (no slip) to the free-stream value.
- **Laminar boundary layer:** smooth, ordered, thickness grows as x^{1/2}; Re_x = Ux/ν.
- **Turbulent boundary layer:** chaotic mixing, faster growth, larger skin friction, often after transition around Re_x ≈ 5×10⁵.
- **Separation** occurs when the adverse pressure gradient is strong: the flow reverses near the wall, the boundary layer breaks away, and a wake with increased drag forms. Streamlining or suction delays it.

## Quick self-check
1. What Re range indicates laminar pipe flow? - Re < 2000.
2. Which formula gives frictional head loss in a pipe? - Darcy-Weisbach, h_f = fLV²/(2gD).
3. What causes boundary-layer separation? - A strong adverse pressure gradient that reverses near-wall flow.
