# Process Modeling and Simulation (CH467) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module treats distributed-parameter models, where variables change with position as well as time: plug-flow reactors, heat exchangers, packed beds and diffusion-reaction systems. The balances become partial differential equations, classified and solved with appropriate boundary conditions.

## From shell to partial differential equation
Writing a balance on a thin slice of thickness Δz and letting Δz → 0 gives a PDE. For a tubular reactor with axial diffusion, convection and reaction:

∂c_A/∂t = D ∂²c_A/∂z² - v ∂c_A/∂z + r_A(c_A)

- The diffusion term is second-order (parabolic type).
- Setting D = 0 gives the plug-flow model: ∂c_A/∂t = -v ∂c_A/∂z + r_A.
- At steady state with no reaction: v dc_A/dz = 0 → constant, with the boundary value applied at the inlet.

## Classification of PDEs
A second-order linear PDE A u_xx + B u_xy + C u_yy + ... is classified by B² - 4AC:

- **Parabolic** (B² - 4AC = 0): diffusion-reaction, heat conduction with time - marches forward in time.
- **Hyperbolic** (B² - 4AC > 0): wave and pure convection equations - information travels along characteristics.
- **Elliptic** (B² - 4AC < 0): steady-state diffusion - boundary-value problems.

**Exam tip:** classification tells you which numerical method and which boundary conditions apply; an elliptic problem needs conditions all around the boundary, a parabolic one only in space plus an initial condition.

## Heat exchanger models

Plug-flow shell-and-tube exchanger with constant flow rates and one shell-side fluid at temperature T_s:

Hot stream: (ṁ c_p)_h dT_h/dz = -U A/L (T_h - T_c)

- Counter-current: both stream temperatures change along the exchanger.
- Energy balance over a differential area gives dΔT/dA = -U ΔT (1/C_h ± 1/C_c), whose integral yields the log-mean temperature difference.
- Distributed dynamic models add heat capacity terms ∂T/∂t and are used for startup and control studies.

## Diffusion-reaction in a catalyst pellet
Steady diffusion with first-order reaction in a slab:

D d²c/dx² - k c = 0

- Solution: c/c_s = cosh(φ x/L)/cosh φ, where φ = L√(k/D) is the Thiele modulus.
- Effectiveness factor η = tanh φ / φ; for large φ, η ≈ 1/φ (strong diffusion limitation).
- With generation in a sphere: D (1/r²) d/dr (r² dc/dr) = -r_A, giving the classic parabolic profile for zero-order reaction.

**Exam tip:** the effectiveness factor links the microscopic model to the observable reaction rate; large Thiele modulus means the reaction is confined near the surface.

## Initial and boundary conditions
- Parabolic PDEs: initial condition at t = 0 plus two spatial conditions (e.g. inlet concentration and exit zero-gradient).
- Elliptic PDEs: values or gradients on the whole boundary.
- Boundary condition types: Dirichlet (fixed value), Neumann (fixed gradient), Robin (mixed, e.g. convection: -k ∂T/∂x = h(T - T_∞)).
- In plug-flow models the inlet condition is usually Dirichlet; the Danckwerts boundary conditions add diffusion at inlet and outlet.

## Applications
- Packed-bed reactor with axial dispersion and heat exchange: two coupled PDEs.
- Adsorption column: mass balance with equilibrium isotherm - breakthrough curves.
- Drying and membrane separation: coupled heat and mass PDEs.
- Groundwater pollution: parabolic dispersion in porous media.

## Quick self-check
1. **Classify the diffusion-reaction equation.** Answer: parabolic when time-dependent; elliptic at steady state.
2. **What is the Thiele modulus?** Answer: φ = L√(k/D), the ratio of reaction rate to diffusion rate.
3. **Which boundary conditions does a steady heat-conduction problem need?** Answer: one condition on every part of the boundary (Dirichlet, Neumann or Robin).
