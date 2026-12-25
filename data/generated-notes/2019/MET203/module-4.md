# Mechanics Of Fluids (MET203) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats viscous flow in pipes: Reynolds number and friction factor, the derivation of the velocity and shear-stress distributions for laminar pipe flow, discharge from tanks, compound pipe networks with equivalent length and diameter, and power transmission through pipelines.

## Reynolds Number and Friction Factor
**Re = ρVD/μ = VD/ν.**
- Re < 2000: laminar; 2000-4000: transitional; Re > 4000: turbulent.
For laminar flow in a circular pipe, the Darcy-Weisbach friction factor is **λ = 64/Re**, equivalently the Fanning friction factor **f = 16/Re** (λ = 4f). For turbulent flow, f depends on Re and relative roughness (Moody chart; Colebrook equation).

## Laminar Flow Through Circular Pipes
Using Newton's law τ = −μ du/dr and force balance on a cylinder:
- **Shear stress distribution:** τ = (−dp/dx)(r/2) - linear, zero at the axis, maximum at the wall (τ_w = Δp R/(2L)).
- **Velocity distribution:** u(r) = (1/(4μ))(−dp/dx)(R² − r²) - parabolic, u_max = Δp R²/(4μL) at the centre.
- **Discharge (Hagen-Poiseuille):** Q = π Δp R⁴/(8μL).
- Head loss: h_f = 32μVL/(ρgD²) = f L V²/(2gD) with f = 16/Re.

## Viscous Flow Discharge from a Tank
For a long narrow vertical pipe fed from a tank (height H above the pipe inlet), the discharge follows from the energy equation with losses: H = V²/(2g) + h_f. In the laminar regime h_f = 32μVL/(ρgD²), giving a linear equation in V:
**H = V²/(2g) + 32μVL/(ρgD²)** - solve for V (neglect V²/2g if the pipe is long), then Q = AV.

## Compound Pipes: Equivalent Length and Diameter
For pipes in series of the same material (same f), Darcy-Weisbach gives the equivalence:
**L_eq/D_eq⁵ = Σ L_i/D_i⁵.**
- Equivalent length of a given diameter: L_eq = D_eq⁵ Σ (L_i/D_i⁵).
- Equivalent diameter for a given total length: D_eq = (L_eq / Σ(L_i/D_i⁵))^{1/5}.
- For parallel pipes, the head loss is common and Q = Σ Q_i, giving for equal diameters L_eq = (Σ 1/√L_i)⁻², and in general 1/√(L_eq/D_eq⁵) = Σ 1/√(L_i/D_i⁵). Minor losses (entry, bends, valves) are added as h_m = K V²/(2g), or as equivalent lengths L_e = KD/λ.

## Power Transmission Through a Pipe
For a pipe transmitting power P at inlet pressure p, the maximum power at the outlet is
**P = ρgQ (H − h_f)**, where H = p/(ρg) is the available head and h_f = f L V²/(2gD).
Efficiency η = (H − h_f)/H. For maximum power, h_f = H/3, which fixes the optimum diameter. Given efficiency, P and H, solve for D with Q = AV.
Example: 2100 m pipeline, 103 kW transmitted, inlet pressure 392.4 N/cm², η = 0.8, f = 0.005 - find D from the loss equation.

**Exam tip:** Keep the Darcy f (= 4 × Fanning f) convention consistent; the exam formula sheet may use either.

## Quick self-check
1. *What is the velocity profile in laminar pipe flow?* - Parabolic, with maximum at the axis.
2. *How does Q scale with pipe radius in laminar flow?* - Q ∝ R⁴ (Hagen-Poiseuille).
3. *What is the condition for maximum power transmission?* - Head loss equals one third of the available head.
