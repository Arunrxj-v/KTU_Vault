# Computational Fluid Dynamics (AO401) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the finite volume method (FVM) - the workhorse of CFD because it conserves quantities cell by cell. It covers steady and transient one-dimensional conduction, the explicit, implicit and Crank-Nicolson time schemes, relaxation, boundary-condition handling, two-dimensional conduction, and the point-by-point, line-by-line and TDMA solution methods.

## Introduction to the finite volume method
The domain is divided into control volumes; each governing equation is integrated over every control volume, converting the divergence terms into surface fluxes. The result is a balance: rate of change + net flux out = source, φ_P a_P = Σ a_nb φ_nb + b.

Key points: FVM conserves exactly at the discrete level, handles unstructured meshes, and works directly with the conservative form of the equations; values are stored at cell centres and fluxes at faces.

**Exam tip:** always draw the control volume around node P with faces e, w (and n, s), and mark the distances δx_pe, δx_wp - examiners award marks for the stencil.

## FVM for steady one-dimensional conduction
For d/dx(k dT/dx) = 0 integrate over the cell: [k dT/dx]_e − [k dT/dx]_w = 0. With face fluxes k_e(T_E − T_P)/δx_pe and k_w(T_P − T_W)/δx_wp the discrete equation becomes a_P T_P = a_E T_E + a_W T_W, where a_E = k_e/δx_pe, a_W = k_w/δx_wp and a_P = a_E + a_W (plus any source contribution).

Key points: the coefficients are positive and a_P = Σ a_nb for a pure diffusion problem; a source term S = S_u + S_p T_P is linearised and moved to the left as (−S_p) to keep the matrix diagonally dominant.

## FVM for one-dimensional transient conduction
For ρc ∂T/∂t = ∂/∂x(k ∂T/∂x), integrate over the cell and time step Δt. The time integral is weighted with θ:

a_P T_P = a_P⁰ T_P⁰ + (1 − θ)(a_E T_E + a_W T_W − a_P⁰ T_P⁰ ... ) with the standard general form a_P T_P = θ(a_E T_E + a_W T_W) + (1 − θ)(a_E T_E⁰ + a_W T_W⁰) + a_P⁰ T_P⁰.

- **Explicit** (θ = 0): T_P depends only on known old values; stable only if a_P⁰ ≥ a_E + a_W (i.e. Δt small - the Fourier number limit).
- **Implicit** (θ = 1): all unknowns at the new time; unconditionally stable but first-order in time and needs a linear solve every step.
- **Crank-Nicolson** (θ = 0.5): second-order accurate, unconditionally stable for pure conduction, but can show oscillations for sharp transients or large Δt.

Key points: the time step trades accuracy against cost; the explicit scheme is cheap per step but restricted, the implicit scheme is robust.

**Exam tip:** the explicit stability condition a_P⁰ ≥ a_E + a_W (Fourier number ≤ 1/2 for uniform mesh) is a standard derivation.

## Under- and over-relaxation
When iterating φ_P = (Σ a_nb φ_nb + b)/a_P, replace it by φ_P = φ_P* + ω(φ_P_new − φ_P*) where φ_P* is the previous value:

- ω < 1: under-relaxation - slows convergence but stabilises oscillatory or coupled iterations.
- ω = 1: plain iteration.
- 1 < ω < 2: over-relaxation (SOR) - accelerates convergence for many elliptic problems.

Key points: under-relaxation is essential when solving coupled non-linear flow problems (SIMPLE uses it for pressure); over-relaxation is for linear systems.

## Handling boundary conditions - Dirichlet, Neumann, Robin
- **Dirichlet** (value given): substitute the known value directly into the boundary cell's equation - the flux term becomes known.
- **Neumann** (gradient given): express the face flux using the given derivative, e.g. q = −k ∂T/∂n; the boundary value is eliminated, typically doubling the diffusion coefficient in the half-cell formulation.
- **Robin** (mixed): h(T_∞ − T_b) = −k ∂T/∂n - combine the two into an effective coefficient and source term for the boundary cell.

Key points: never place the boundary between two nodes without accounting for the half control volume; the boundary condition enters as a source term plus modified coefficient.

## Two-dimensional steady-state conduction
For ∇·(k∇T) = 0, integrate over the 2-D cell: a_P T_P = a_E T_E + a_W T_W + a_N T_N + a_S T_S, with a_E = k_e Δy/δx_pe, etc. The resulting banded system is solved by direct or iterative methods.

## Point-by-point and line-by-line methods, TDMA
- **Point-by-point (Gauss-Seidel):** sweep node by node using the latest neighbours; simple, but convergence slows on fine grids.
- **Line-by-line:** solve one whole row (or column) implicitly at a time with TDMA, sweeping line by line; faster convergence because the strongest coupling along a line is treated implicitly.
- **TDMA (Thomas algorithm / tri-diagonal matrix algorithm):** for a_i T_i = b_i T_{i+1} + c_i T_{i−1} + d_i, forward elimination: P_i = b_i/(a_i − c_i P_{i−1}), Q_i = (d_i + c_i Q_{i−1})/(a_i − c_i P_{i−1}); back substitution: T_i = P_i T_{i+1} + Q_i. Cost O(N).

Key points: TDMA requires a diagonally dominant system; it is applied along lines and swept in alternating directions for 2-D problems.

**Exam tip:** be able to run the TDMA recurrence by hand on a 4-node system - it appears as a numerical question regularly.

## Quick self-check
1. Write the general one-dimensional implicit conduction equation. - a_P T_P = a_E T_E + a_W T_W + a_P⁰ T_P⁰ + b with a_P = a_E + a_W + a_P⁰ − S_p.
2. Why is under-relaxation used in SIMPLE? - To stabilise the coupled, non-linear pressure-velocity iteration.
3. State the TDMA recurrence relations. - P_i = b_i/(a_i − c_i P_{i−1}), Q_i = (d_i + c_i Q_{i−1})/(a_i − c_i P_{i−1}), T_i = P_i T_{i+1} + Q_i.
