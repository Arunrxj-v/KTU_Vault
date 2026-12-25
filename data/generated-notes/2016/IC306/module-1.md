# Industrial Instrumentation II (IC306) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the flow-measurement foundation: the difference between rate and total flow, the fluid mechanics needed to understand meters, and the electronic compensation that keeps a reading accurate when pressure, temperature or density change.

## Flow rate and total flow
**Volumetric flow** Q (m³/s) is the volume passing per unit time; **mass flow** ṁ (kg/s) is the mass per unit time, with ṁ = ρQ. **Total flow** is the integral of rate over time (m³ or kg), accumulated by a totaliser. Flow meters are classified as differential-pressure, positive-displacement, inferential (turbine, propeller), variable-area, electromagnetic, ultrasonic, vortex, thermal and open-channel types. Selection depends on the fluid, accuracy, rangeability, viscosity, cost and installation.

## Fluid mechanics concepts
- **Viscosity** μ (Pa·s) is resistance to shear; kinematic viscosity ν = μ/ρ.
- **Reynolds number** Re = ρvD/μ = vD/ν.
- **Flow regimes:** laminar Re < 2000 (viscous, parabolic profile), transitional 2000-4000, turbulent Re > 4000 (flatter profile, mixing).
- **Law of continuity:** A1v1 = A2v2 for incompressible flow, or ρ1A1v1 = ρ2A2v2.
- **Bernoulli's equation:** p1/γ + v1²/2g + z1 = p2/γ + v2²/2g + z2 for steady ideal flow along a streamline; with losses add a head-loss term h_L.

These relations explain why a restriction works as a meter: the reduced area raises velocity and lowers pressure, and the pressure difference indicates flow.

## Linearisation and compensation of flow meters
Some meters give an output proportional to flow (**linear**), others to flow squared (**nonlinear**). A differential-pressure meter produces ΔP ∝ Q², so its signal needs square-root extraction to become linear in flow. Other nonlinear meters need function generation or digital curve fitting.

Gas density depends on pressure and temperature, so gas flow is compensated. Volumetric flow at base conditions is Q_b = Q_f (P_f/P_b)(T_b/T_f)(Z_b/Z_f), while mass flow through a DP meter follows ṁ ∝ sqrt(ΔP × P/T). Liquid temperature compensation corrects density and viscosity when temperature changes.

**Tap location** must represent the fluid: on top of the pipe for gases, at the side for liquids, and with condensation pots for steam. **Flow computers** process the sensor inputs, apply compensation and totalise. **Multivariable flowmeters** measure several quantities (such as DP, pressure and temperature) in one instrument and output compensated flow.

## Quick self-check
1. **Relation between mass and volumetric flow?** ṁ = ρQ.
2. **Reynolds number for D = 0.05 m, v = 2 m/s, ν = 1×10⁻⁶ m²/s?** Re = 100,000, so the flow is turbulent.
3. **Why square-root a DP meter signal?** Because ΔP ∝ Q², so the square root is linear in flow.
