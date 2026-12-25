# Computational Fluid Dynamics (AO401) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends the finite volume method from pure diffusion to convection-diffusion, compares the central-difference and upwind schemes, and then tackles incompressible viscous flow: the staggered grid, pressure-correction methods and the SIMPLE algorithm that couples pressure and velocity when solving the Navier-Stokes equations. It ends with techniques for presenting CFD results.

## FVM for steady-state diffusion
For ∇·(Γ∇φ) + S = 0 the cell balance is D_e(φ_E − φ_P) − D_w(φ_P − φ_W) + S·ΔV = 0, where D = ΓA/δx is the diffusion conductance. This produces a_P φ_P = a_E φ_E + a_W φ_W + b exactly as in the conduction module - the only difference is that φ is a general scalar.

## FVM for convection-diffusion problems
For ∇·(ρφ**V**) = ∇·(Γ∇φ) the face flux has two parts: a convective part F φ (F = ρuA is the mass flow) and a diffusive part D(φ_neighbour − φ_P).

Integrating over the cell: (F_e φ_e − F_w φ_w) = D_e(φ_E − φ_P) − D_w(φ_P − φ_W).

Key points: the Peclet number Pe = F/D = ρuδx/Γ measures the relative strength of convection to diffusion; the cell Peclet number decides which interpolation scheme is acceptable.

## Central difference and upwind schemes
- **Central difference:** at the face, φ_e = (φ_P + φ_E)/2. Second-order accurate but for |Pe| > 2 the coefficient a_E becomes negative, which can produce oscillations and unbounded, non-physical values (e.g. negative concentrations).
- **Upwind:** take the face value from the upstream node - φ_e = φ_P if u > 0, φ_E otherwise. First-order accurate, always gives positive coefficients and bounded solutions, but suffers numerical diffusion (the truncation error looks like an artificial viscosity proportional to F·Δx).

The hybrid scheme switches to upwind when |Pe| ≥ 2. Higher-order options (QUICK, second-order upwind) reduce numerical diffusion while retaining boundedness with limiters.

Key points: the classic trade-off - accuracy (central) versus stability/boundedness (upwind). The exponential scheme is the exact solution of the 1-D convection-diffusion equation; the power-law scheme approximates it cheaply.

**Exam tip:** the Peclet-number argument for when central differencing fails is a standard 9-mark discussion.

## Two-dimensional incompressible viscous flows
The governing equations for incompressible flow are ∂u/∂x + ∂v/∂y = 0 and the momentum equations with pressure gradients. The difficulty: pressure appears only as a gradient in momentum, with no equation of its own - continuity must be used to determine it. Also, a linear field diffuses exactly but a pressure gradient on a collocated grid can be invisible to the discrete equations (checkerboard pressure field).

Key points: the unknown field is (u, v, p); the equations are non-linear and coupled; pressure acts as the Lagrange multiplier enforcing continuity.

## Staggered grid
Store scalar quantities (p, T) at cell centres but velocity components at the cell faces (u at east/west faces, v at north/south faces).

Key points: the staggered arrangement gives a compact, consistent pressure gradient for each velocity equation, avoids the checkerboard problem, and makes continuity a natural cell balance. Its cost is bookkeeping - different control volumes for u, v and p.

**Exam tip:** explain *why* the staggered grid is used (checkerboard suppression + compact pressure gradient) - that is what examiners want.

## Pressure correction methods
The idea: guess a pressure field p*, solve the momentum equations for u*, v*, then correct so that continuity is satisfied. Write p = p* + p′ and u = u* + u′, derive a Poisson-like equation for p′ from the continuity equation, solve it, and correct velocities and pressure.

Key points: the pressure-correction equation is elliptic and resembles a diffusion equation for p′; the source term is the continuity imbalance; the sequence is repeated until the residuals fall below a tolerance.

## SIMPLE algorithm (Semi-Implicit Method for Pressure-Linked Equations)
Step-by-step:

1. Guess the pressure field p*.
2. Solve the momentum equations to obtain u*, v*.
3. Solve the pressure-correction equation ∇²p′ = (ρ/Δt)·(mass imbalance) using the u*, v* fluxes.
4. Correct: p = p* + α_p p′, u = u* + u′, v = v* + v′ (using the cell-face velocity corrections).
5. Solve the scalar/energy equations if present.
6. Treat the corrected p as the new guess and repeat until convergence.

Key points: "semi-implicit" means the pressure correction is implicit while the velocity correction is explicit; under-relaxation (typically α_p ≈ 0.3, α_u ≈ 0.7) is essential because the correction often overshoots; the SIMPLER, SIMPLEC and PISO variants improve the convergence or the transient handling.

**Exam tip:** write the SIMPLE steps as a numbered algorithm with a flow chart - it is one of the most reliably asked questions of the whole course.

## Computer graphics techniques to present CFD results
Visualisation turns the numerical field into understanding: colour-contour plots of pressure, temperature and velocity magnitude; vector plots and streamlines for the flow pattern; iso-surface and volume rendering; line graphs along cuts; animation of transient results; residual and convergence plots to document solution quality. Software options include ParaView, Tecplot and MATLAB/Python libraries (Matplotlib, PyVista).

Key points: always state the scale (legend), plot the mesh resolution where it matters, and confirm grid independence before presenting contours as physical results.

## Quick self-check
1. What is the cell Peclet number and why does it matter? - Pe = F/D; central differencing becomes oscillatory/unbounded for |Pe| > 2, so upwind is used instead.
2. Why is a staggered grid used? - It gives a compact pressure gradient and prevents checkerboard pressure oscillations.
3. List the main steps of SIMPLE. - Guess p* → solve momentum for u*, v* → solve p′ equation → correct p and velocities → repeat until converged.
