# HEAT AND MASS TRANSFER (MET302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats convection heat transfer: boundary layers, dimensionless groups, forced convection over plates, cylinders and inside pipes, the heat-momentum analogy, natural convection, and heat exchanger analysis by LMTD and NTU methods. It also introduces heat pipes.

## Boundary layers and dimensionless numbers
When fluid flows over a surface, a hydrodynamic boundary layer of thickness `delta(x)` and a thermal boundary layer of thickness `delta_t(x)` develop.
- Thermal diffusivity `alpha = k/(rho*cp)`; momentum diffusivity is the kinematic viscosity `nu = mu/rho`.
- The Prandtl number `Pr = nu/alpha` compares the two: `Pr ~ 1` (gases) gives similar layers, `Pr >> 1` (oils) a thin thermal layer, `Pr << 1` (liquid metals) a thick one.
- Developing flow: entrance lengths are about `0.05*Re*D` (hydrodynamic) and `0.05*Re*Pr*D` (thermal); beyond them the flow is fully developed.

Key groups: `Re = uL/nu`, `Nu = hL/k`, `Pr`, `Gr = g*beta*dT*L3/nu2`, `Ra = Gr*Pr`, `Pe = Re*Pr`, `St = Nu/(Re*Pr)`.
**Exam tip:** Learn what each group measures - `Nu` is the dimensionless heat transfer coefficient, `Ra` controls natural convection.

## External forced convection
For flow over a flat plate with critical `Re ~ 5e5`:
- Laminar local: `Nu_x = 0.332 Re_x^0.5 Pr^(1/3)`; average: `Nu_L = 0.664 Re_L^0.5 Pr^(1/3)`.
- Turbulent local: `Nu_x = 0.0296 Re_x^0.8 Pr^(1/3)`.
- Mixed boundary layer: `Nu_L = (0.037 Re_L^0.8 - 871) Pr^(1/3)`.

Cylinders use the Churchill-Bernstein correlation and spheres the Whitaker correlation (both contain a `2 + ...` term, since `Nu -> 2` for a sphere in still fluid).
**Exam tip:** Properties are evaluated at the film temperature `(Ts + Tinf)/2` for external flow.

## Internal forced convection
For flow in a circular pipe (`Re_D < 2300` laminar, `> 10^4` turbulent):
- Fully developed laminar: `Nu = 3.66` for constant wall temperature, `Nu = 4.36` for constant heat flux.
- Turbulent: Dittus-Boelter `Nu = 0.023 Re^0.8 Pr^n`, with `n = 0.4` for heating and `0.3` for cooling; Gnielinski covers a wider range.
- Friction: `f = 64/Re` (laminar), `f = 0.316 Re^-0.25` (turbulent, Blasius).

**Exam tip:** Compute `Re_D` first to pick the correlation, and use bulk-mean fluid temperature for properties.

## Analogy between heat and momentum transfer
The Reynolds analogy states `St = f/2` for `Pr = 1`. The Colburn analogy extends it to `St Pr^(2/3) = f/2`; its mass-transfer counterpart is `jH = jD`, where `jD = Sh/(Re Sc^(1/3))`. This lets a heat transfer coefficient be estimated from pressure-drop data.
**Exam tip:** Remember the `Pr^(2/3)` correction - it is the usual reason the plain Reynolds analogy fails for oils.

## Natural convection
Buoyancy, caused by density differences, drives the flow; the Rayleigh number `Ra = g*beta*dT*L3/(nu*alpha)` determines the regime.
- Vertical plate: `Nu = 0.59 Ra^0.25` (laminar, `1e4-1e9`) and `Nu = 0.1 Ra^(1/3)` (turbulent), with plate height as the characteristic length.
- Horizontal cylinder: Churchill-Chu correlation `Nu = [0.60 + 0.387 Ra^(1/6)/(1 + (0.559/Pr)^(9/16))^(8/27)]^2`.
- A vertical cylinder behaves like a plate when its boundary layer is thin compared with the diameter.

**Exam tip:** Evaluate properties at film temperature, and note `Ra` replaces `Re` as the controlling group.

## Heat exchangers
Classification: direct-contact and indirect-contact; parallel, counter, cross and shell-and-tube; compact and regenerative types.

**LMTD method:** `Q = U*A*F*dTlm`, with `dTlm = (dT1 - dT2)/ln(dT1/dT2)`. Counter-flow gives the largest mean difference; `F` corrects for other arrangements.

**NTU method:** `NTU = U*A/Cmin`, `Cr = Cmin/Cmax`, `eps = Q/Qmax`. For counter-flow, `eps = (1 - exp[-NTU(1-Cr)])/(1 - Cr exp[-NTU(1-Cr)])`.

Fouling adds a resistance: `1/UA = (1/UA)clean + Rf`. A **heat pipe** is a sealed tube with a wick: liquid evaporates in the evaporator, vapour travels to the condenser, condenses and returns by capillary action - an excellent passive conductor.
**Exam tip:** Use LMTD when all temperatures are known and NTU when outlet temperatures are unknown.

## Quick self-check
1. What does the Prandtl number measure? Answer: The ratio of momentum to thermal diffusivity, `nu/alpha`.
2. Why is counter-flow usually the most effective exchanger arrangement? Answer: It maintains the largest mean temperature difference.
3. Which dimensionless group governs natural convection? Answer: The Rayleigh number `Ra = Gr*Pr`.
