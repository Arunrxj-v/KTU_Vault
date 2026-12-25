# Computational Fluid Dynamics (AO401) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the physical and mathematical foundation of CFD: the governing equations of fluid flow and heat transfer, their conservative form, the general transport equation, and the classification of partial differential equations into elliptic, parabolic and hyperbolic types. It closes by comparing experimental, theoretical and numerical approaches and surveying CFD applications.

## Introduction to computational fluid dynamics
CFD is the numerical solution of the equations that govern fluid motion and heat transfer, usually on a discrete mesh with a computer. The workflow is: define the geometry and physics → choose the governing equations → discretise the domain and equations → solve the algebraic system iteratively → post-process and validate.

Key points: CFD predicts flow fields where experiments are expensive or impossible (blood flow, combustion); it is inherently approximate because of discretisation and modelling errors; validation against theory or experiment is mandatory.

## Governing equations of fluid flow and heat transfer
The equations express conservation of mass, momentum and energy:

- Continuity: ∂ρ/∂t + ∇·(ρ**V**) = 0.
- Momentum (Navier-Stokes): ∂(ρ**V**)/∂t + ∇·(ρ**VV**) = −∇p + ∇·τ + ρ**g**.
- Energy: ∂(ρe)/∂t + ∇·(ρe**V**) = −p∇·**V** + ∇·(k∇T) + Φ.

Key points: the unknowns are velocity components, pressure, density and temperature; closure requires the equation of state and constitutive relations (Newtonian viscosity, Fourier conduction); compressibility links density to pressure via the equation of state.

**Exam tip:** learn to identify each term (transient, convection, diffusion, source) in the Navier-Stokes equation - examiners often ask you to label them.

## Conservative form of the Navier-Stokes equation
In conservative (divergence) form all fluxes appear inside the divergence operator, ∂U/∂t + ∇·F = S, so that a control-volume statement is exact: what leaves one cell enters its neighbour and mass/momentum are conserved even on a coarse mesh.

Key points: the non-conservative form expands the derivatives (ρ D**V**/Dt = −∇p + μ∇²**V**); both are analytically equivalent for smooth fields, but only the conservative form preserves the fluxes numerically. Finite volume methods discretise the conservative form directly.

## General transport equation
Any conserved scalar φ obeys ∂(ρφ)/∂t + ∇·(ρφ**V**) = ∇·(Γ∇φ) + S_φ, where Γ is the diffusion coefficient and S_φ the source term. Transient + convection = diffusion + source.

Key points: set φ = 1, Γ = 0 to recover continuity; φ = u, Γ = μ, S = −∂p/∂x + body forces to recover momentum; φ = T, Γ = k/c_p for energy. This single equation is the template for the finite difference and finite volume discretisations in later modules.

## Classification of partial differential equations
For a general second-order PDE A φ_xx + B φ_xy + C φ_yy + ... = 0, the discriminant B² − 4AC classifies it:

- **Elliptic** (B² − 4AC < 0): e.g. Laplace equation ∇²φ = 0. Represents equilibrium/steady diffusion; boundary conditions on the whole closed boundary; information propagates in all directions; solved by iterative relaxation.
- **Parabolic** (B² − 4AC = 0): e.g. ∂φ/∂t = α∇²φ (heat equation). Represents marching in time with diffusion; needs initial conditions plus boundary values; marching solution.
- **Hyperbolic** (B² − 4AC > 0): e.g. wave equation φ_tt = c²φ_xx (or inviscid supersonic flow). Represents wave propagation with finite characteristic speeds; needs initial and boundary conditions along characteristics.

Key points: unsteady Navier-Stokes is mixed - parabolic in time-like directions, elliptic for pressure; steady supersonic inviscid flow is hyperbolic, subsonic is elliptic. The type determines whether the problem is well-posed and which numerical scheme is stable.

**Exam tip:** always compute the discriminant with the coefficients of the *second-derivative* terms, and name a physical example for each class.

## Comparison of experimental, theoretical and numerical approaches
- **Experimental:** real physics, but expensive, scale effects, limited instrumentation access.
- **Theoretical/analytical:** exact insight for simple cases only; rarely possible for real geometries.
- **Numerical (CFD):** cheap once set up, full-field data, but subject to discretisation and model error and requires validation.

Key points: the three are complementary - CFD is typically validated against experiment or theory.

## Applications of CFD
Aerospace (aerodynamics, combustion), automotive (drag, cooling), turbomachinery, heat exchangers and electronics cooling, chemical and process engineering, biomedical flows, weather and environmental modelling, and hydrodynamics. In each the common thread is prediction of flow, pressure, temperature or species distribution.

## Quick self-check
1. Write the general transport equation and name its terms. - ∂(ρφ)/∂t + ∇·(ρφV) = ∇·(Γ∇φ) + Sφ: transient, convection, diffusion, source.
2. Classify the Laplace equation. - Elliptic (B² − 4AC < 0).
3. Why prefer the conservative form for discretisation? - It guarantees conservation of mass, momentum and energy across control volumes even on a coarse mesh.
