# Compressible Fluid Flow (ME409) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
A shock wave is an irreversible discontinuity that forms when supersonic flow is forced to adjust to a pressure rise. This module covers shock formation and types, the normal-shock relations, Prandtl-Meyer and Rankine-Hugoniot relations, shock behaviour in Fanno and Rayleigh flows, oblique shocks, and wind-tunnel measurement techniques.

## Development and types of shock waves
When supersonic flow encounters an obstruction, a compression corner or a back pressure, the adjustment cannot propagate upstream, so it occurs through a thin, steep region - the shock. Types: **normal shock** (perpendicular to flow, M > 1 ahead, M < 1 behind), **oblique shock** (inclined to the flow, deflecting it), and **expansion waves** (for turning away from the flow, isentropic fans). Shocks are non-isentropic: entropy rises.

## Governing equations and shock strength
Across a normal shock: continuity (ρ₁V₁ = ρ₂V₂), momentum (p₁ + ρ₁V₁² = p₂ + ρ₂V₂²) and energy (h₀ constant, T₀ constant). The shock strength is (p₂ − p₁)/p₁. The entropy rise is why total pressure drops across the shock (p₀₂ < p₀₁) while T₀ is constant.

## Normal shock relations
For a perfect gas:
- M₂² = [1 + (γ−1)/2 M₁²]/[γM₁² − (γ−1)/2]
- p₂/p₁ = 1 + 2γ/(γ+1) (M₁² − 1)
- ρ₂/ρ₁ = (γ+1)M₁²/[2 + (γ−1)M₁²]
- T₂/T₁ = [(2γM₁² − (γ−1))((γ−1)M₁² + 2)]/[(γ+1)²M₁²]
- p₀₂/p₀₁ = [(γ+1)M₁²/(2 + (γ−1)M₁²)]^(γ/(γ−1)) [(γ+1)/(2γM₁² − (γ−1))]^(1/(γ−1))

These parameters are tabulated in normal-shock gas tables.

## Prandtl-Meyer and Rankine-Hugoniot relations
The **Prandtl-Meyer relation** links the velocities on either side of a shock: V₁V₂ = a*² (equivalently M₁* M₂* = 1). It is a neat check on shock calculations.
The **Rankine-Hugoniot relations** give the jump conditions in terms of density and pressure, e.g., ρ₂/ρ₁ = [(γ+1)p₂/p₁ + (γ−1)]/[(γ−1)p₂/p₁ + (γ+1)]. They define the shock adiabat (Hugoniot curve), which differs from the isentropic curve - showing that shocks are irreversible.

## Normal shock on the T-s diagram
Plot the Fanno curve and the Rayleigh curve on the same h-s (or T-s) diagram: they intersect at two points, and a normal shock takes the flow from the supersonic intersection to the subsonic one. The entropy increases across the shock, and the static temperature rises while the stagnation temperature stays constant.

## Oblique shocks (elementary idea)
For supersonic flow over a compression corner the shock is inclined at angle β; the normal component Mn₁ = M₁ sin β obeys the normal-shock relations, while the tangential component is unchanged. Flow turning angle θ is given by the θ-β-M relation. Over an expansion corner the flow turns through an isentropic Prandtl-Meyer expansion fan.

## Wind tunnels and measurements
Wind tunnels provide controlled airflow for testing: **continuous (open/closed circuit)**, **blow-down**, **indraft (suction)**, and **shock tubes** for short-duration high-enthalpy flows. Supersonic tunnels use a convergent-divergent nozzle; the test-section Mach number is set by the area ratio and the pressure ratio.

Measurements: **velocity** from pressure (pitot-static, with supersonic corrections), hot-wire or laser Doppler anemometry; **pressure** with pitot probes, static taps and pressure transducers; **temperature** with thermocouples, RTDs and hot-wire sensors. Care is needed because a pitot probe in supersonic flow has a bow shock ahead of it.

**Exam tip:** for shock numericals, use the normal-shock tables for M₁, then apply the oblique relation Mn₁ = M₁ sin β when the shock is inclined.

## Quick self-check
1. What happens to total pressure across a normal shock? - It decreases (entropy rises), while T₀ stays constant.
2. State the Prandtl-Meyer relation. - V₁V₂ = a*² (M₁* M₂* = 1).
3. Why does a pitot probe read differently in supersonic flow? - A bow shock forms ahead of it, so the measured value is the total pressure behind the shock.
