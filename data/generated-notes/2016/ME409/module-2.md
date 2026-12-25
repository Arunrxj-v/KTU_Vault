# Compressible Fluid Flow (ME409) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Fanno flow is adiabatic flow of a perfect gas through a constant-area duct with wall friction. Friction drives every flow towards M = 1, causing choking when the duct is long enough. This module derives the governing relations, sketches the Fanno curve, and shows how to use gas tables; isothermal flow is mentioned as an elementary extension.

## Assumptions and governing equations
Assumptions: steady, one-dimensional, constant area, perfect gas, adiabatic walls (no heat transfer), constant friction factor, friction only from the wall.

Governing equations:
- Continuity: ρV = constant.
- Energy: T₀ = constant, so cpT + V²/2 = constant.
- Momentum with friction: dp + ρV dV + (4f (dx/D)) (ρV²/2) = 0.
- Entropy: ds = cp dT/T − R dp/p, increasing along the duct.

Because T₀ is fixed while the static temperature changes, friction converts pressure energy into entropy, not into total heat.

## The Fanno curve
Plotting all states reachable by friction on an h-s diagram gives the **Fanno curve**, a line of constant stagnation enthalpy. On a p-v diagram it is a curve of constant stagnation enthalpy and mass flux. The curve has a maximum entropy at M = 1: from any starting Mach number, friction moves the state along the curve toward M = 1. In the subsonic branch M rises; in the supersonic branch M falls. The point M = 1 is the choke point and no further change is possible along the same duct.

## Fanno relations for a perfect gas
Using the sonic state (*) as reference:
- T/T* = (γ+1)/(2 + (γ−1)M²)
- p/p* = (1/M) √[(γ+1)/(2 + (γ−1)M²)]
- V/V* = M √(T/T*)
- p₀/p₀* = (1/M)[(2 + (γ−1)M²)/(γ+1)]^((γ+1)/(2(γ−1)))

Duct length to choke:
4 f L*/D = (1 − M²)/(γM²) + (γ+1)/(2γ) ln[ (γ+1)M² / (2(1 + (γ−1)/2 M²)) ]

For a duct of finite length L, 4fL/D = (4fL*/D)|M₁ − (4fL*/D)|M₂, and the exit Mach number is found from the gas tables for the given 4fL/D.

## Variation of Mach number with duct length
Subsonic entry: M increases along the duct; T falls, p falls, V rises, and p₀ falls because of friction. Supersonic entry: M decreases; T rises, p rises, V falls. The limiting length L* is the length that would just choke the flow. If the actual duct is longer than L*, the flow adjusts (mass flow reduced) and the exit is sonic. **Exam tip:** always state the entry Mach number and use L* comparisons before solving.

## Choking due to friction
When the duct length exceeds the choking length, mass flow cannot increase further; the inlet adjusts. This is friction choking, analogous to thermal choking and nozzle choking. Applications include long gas pipelines, capillary tubes and inlet ducts.

## Isothermal flow (elementary idea)
If heat transfer through the walls keeps the temperature constant instead of adiabatic, the flow follows the isothermal line: T = constant, p V = constant, and friction still drives M toward 1/√γ. The isothermal model suits long, slowly-flowing gas pipelines. Use gas tables for Fanno flow in exams, but remember which assumption (adiabatic vs isothermal) the problem states.

## Quick self-check
1. What is constant along a Fanno line? - Stagnation temperature (and stagnation enthalpy).
2. What happens to Mach number in subsonic Fanno flow? - It increases toward M = 1.
3. What causes choking in a constant-area duct? - Wall friction; beyond L* the flow cannot pass the fixed mass flow.
