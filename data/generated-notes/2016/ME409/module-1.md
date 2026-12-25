# Compressible Fluid Flow (ME409) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the governing equations for compressible flow, introduces Mach number and stagnation properties, and applies them to one-dimensional isentropic flow in variable-area ducts - the basis for nozzle analysis, mass flow, choking and the operation of nozzles at different pressure ratios.

## Regimes of flow
Compressibility matters when density changes are significant, i.e., at high Mach number. Regimes: incompressible (M < 0.3, density nearly constant), subsonic (0.3 < M < 1), sonic (M = 1), supersonic (1 < M < 5) and hypersonic (M > 5). For a perfect gas the speed of sound is a = √(γRT), so it depends only on temperature.

## Governing equations (Reynolds transport theorem)
The Reynolds transport theorem converts conservation laws for a control volume. For steady one-dimensional flow:
- **Continuity:** ρAV = constant, or dρ/ρ + dA/A + dV/V = 0.
- **Momentum:** pA + ρAV² = constant (impulse function), and dp + ρV dV = 0 for frictionless flow.
- **Energy:** h + V²/2 = h₀ = constant (adiabatic), with h = cpT.
- **Entropy:** ds = cp dT/T − R dp/p; ds ≥ 0.

## Mach number, Mach waves and sonic boom
Mach number M = V/a measures speed relative to the speed of sound. A disturbance in supersonic flow cannot propagate upstream: it is confined to a **Mach cone** of half-angle μ = sin⁻¹(1/M) (Mach angle). A **sonic boom** is heard when the cone from an accelerating aircraft sweeps over an observer. M < 1 is subsonic, M = 1 sonic, M > 1 supersonic.

## Stagnation state and properties
Stagnation (total) properties are those reached if the flow is brought to rest adiabatically. For a perfect gas:
- T₀/T = 1 + (γ−1)/2 M²
- p₀/p = [1 + (γ−1)/2 M²]^(γ/(γ−1))
- ρ₀/ρ = [1 + (γ−1)/2 M²]^(1/(γ−1))

The **adiabatic energy equation** h₀ = h + V²/2 = cpT + V²/2 shows that static enthalpy falls as kinetic energy rises. The **adiabatic ellipse** is the locus of possible states (velocity vs enthalpy or temperature) for fixed h₀; it visualises how a flow accelerates at the expense of enthalpy.

## Regions of flow
At a given stagnation pressure and temperature, the flow can be: no-flow (settled), subsonic, sonic, or supersonic. In a converging nozzle the flow can at most reach M = 1 at the throat; to go supersonic the duct must diverge after the throat (convergent-divergent nozzle).

## One-dimensional isentropic flow and nozzles
For isentropic flow of a perfect gas, p/ρ^γ = constant. From continuity and the isentropic relations:
- Area relation: A/A* = (1/M)[(2/(γ+1))(1 + (γ−1)/2 M²)]^((γ+1)/(2(γ−1))), where A* is the sonic throat area.
- Mass flow: ṁ = A p₀ √(γ/(RT₀)) M [1 + (γ−1)/2 M²]^−(γ+1)/(2(γ−1)).

Mass flow is maximum at M = 1. **Critical properties** at the throat: T*/T₀ = 2/(γ+1), p*/p₀ = (2/(γ+1))^(γ/(γ−1)) (≈ 0.528 for γ = 1.4), ρ*/ρ₀ = (2/(γ+1))^(1/(γ−1)).

**Choking:** once the exit pressure is low enough that the throat is sonic, the mass flow is fixed (ṁ_max) no matter how far the back pressure is lowered. This is why a nozzle "chokes".

## Impulse function and nozzle operation
The impulse function F = pA + ρAV² = pA(1 + γM²) is useful for problems with frictionless ducts and shocks. A C-D nozzle operating at different back pressures shows: subsonic flow everywhere at high back pressure; sonic throat with subsonic exit; sonic throat with a shock in the diverging part; fully supersonic isentropic flow at the design pressure; and over-expansion/under-expansion outside the nozzle at other pressures.

**Exam tip:** for numericals, use gas tables (or the formulas above) with the stagnation conditions, find the throat state at M = 1, then work from A/A*.

## Quick self-check
1. At what Mach number is mass flow through a nozzle maximum? - M = 1 at the throat.
2. What is the Mach angle at M = 2? - μ = sin⁻¹(0.5) = 30°.
3. Which property is constant in adiabatic flow? - Stagnation enthalpy (and stagnation temperature).
