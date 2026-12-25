# Compressible Fluid Flow (ME409) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Rayleigh flow is frictionless flow of a perfect gas through a constant-area duct with heat transfer. Heating drives subsonic flow toward M = 1 and cooling drives supersonic flow toward M = 1, producing "thermal choking". This module covers the assumptions, Rayleigh relations, the h-s and p-v diagrams, maximum heat addition and gas-table use.

## Assumptions and governing equations
Assumptions: steady, one-dimensional, constant area, perfect gas, no wall friction, heat addition (or rejection) through the duct.

Governing equations:
- Continuity: ρV = constant.
- Momentum (no friction): p + ρV² = constant, i.e., p(1 + γM²) = constant.
- Energy: q = cp (T₀₂ − T₀₁), with h₀ changing by the heat added.
- Entropy rises when heat is added (ds = δq_rev/T).

Momentum is conserved while total enthalpy changes, so the Rayleigh state moves along a line of constant p + ρV².

## The Rayleigh line
On an h-s diagram the Rayleigh curve has entropy maximum at M = 1. From a subsonic state, heat addition raises M toward 1; from a supersonic state, heat addition lowers M toward 1. On a p-v diagram the Rayleigh line is a straight line (p + ρV² = const) in the p-v plane. The point M = 1 is the limit point of the line.

## Rayleigh relations for a perfect gas
With the sonic reference state (*):
- T/T* = [(γ+1)M/(1 + γM²)]²
- p/p* = (γ+1)/(1 + γM²)
- V/V* = M √(T/T*) = (γ+1)M²/(1 + γM²)
- p₀/p₀* = [(γ+1)/(1 + γM²)] [2(1 + (γ−1)/2 M²)/(γ+1)]^(γ/(γ−1))
- T₀/T₀* = [2(γ+1)M²(1 + (γ−1)/2 M²)]/(1 + γM²)²

Heat added per unit mass between two states: q = cp(T₀₂ − T₀₁) = cp T₀* (T₀₂/T₀* − T₀₁/T₀*).

## Maximum heat addition and the location of maximum points
The maximum possible heat addition q_max is that which brings the flow to M = 1 (thermal choke). Starting subsonically, T₀ rises, reaches a maximum, then falls as M approaches 1? Careful: for the Rayleigh line, both static temperature T and total temperature T₀ have maxima at particular Mach numbers: T is maximum at M = 1/√γ (below M = 1), while T₀ is maximum at M = 1. The entropy maximum is at M = 1. These points matter in combustion-duct problems.

## Thermal choking
If more heat is added than q_max, the flow cannot absorb it at the given inlet conditions: the upstream flow adjusts (mass flow decreases), just as in friction choking. A subsonic flow heated beyond M = 1 is choked; a supersonic flow cooled beyond M = 1 is also choked. Combustion in ramjets and afterburners is the classic application.

## Using Rayleigh gas tables
Tabulate T/T*, p/p*, T₀/T₀*, p₀/p₀* versus M. For a problem: evaluate the inlet state from M₁, the exit state from the heat added (using T₀ ratios), then verify whether M = 1 has been passed - if so the flow chokes and the assumed mass flow is wrong. **Exam tip:** state clearly that momentum is conserved and total temperature changes; this distinguishes Rayleigh from Fanno flow.

## Quick self-check
1. Which quantity is constant in Rayleigh flow? - p + ρV² (impulse function per unit area), i.e., momentum flux, not T₀.
2. What happens to M in a heated subsonic Rayleigh flow? - It increases toward M = 1.
3. Where is entropy maximum on the Rayleigh line? - At M = 1, the thermal choke point.
