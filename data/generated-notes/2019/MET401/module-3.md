# Design of Machine Elements (MET401) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Bearings support rotating shafts with minimum friction and wear. This module covers lubrication theory and viscosity, the design of journal (sliding-contact) bearings with the Sommerfeld number and heat balance, and the selection and life rating of rolling-contact bearings.

## Lubrication and its types
Lubrication inserts a film between surfaces to reduce friction, wear, heating and corrosion. Types:
- **Hydrodynamic (fluid-film):** a converging film dragged by motion generates pressure that fully separates the surfaces.
- **Hydrostatic:** an external pump supplies pressurised oil - full separation at zero speed.
- **Boundary:** a very thin film with asperity contact, its behaviour dominated by the lubricant's chemistry.
- **Mixed:** partial film, part asperity contact.
- **Elastohydrodynamic (EHL):** film plus elastic deformation - gear teeth and rolling bearings.

## Lubricants and viscosity
Viscosity measures resistance to shear. **Dynamic viscosity** μ has units Pa·s (or poise); **kinematic viscosity** ν = μ/ρ is in m²/s (1 cSt = 1 mm²/s). Viscosity falls steeply with temperature (viscosity index expresses how little); SAE grades (e.g., 10W-40) summarise cold and hot behaviour. Oil also carries additives for anti-wear, oxidation resistance and detergent action.

## Design of journal bearings
Parameters: journal diameter d, length l, radial clearance c, bearing pressure p = W/(l d), eccentricity e, minimum film thickness h₀ = c(1 − ε), speed N (rev/s).

- **Petroff's equation** (light load, concentric): friction coefficient f = 2π² (μ N/p)(r/c).
- **Sommerfeld number** (bearing characteristic number): S = (r/c)² (μ N/p). The eccentricity ratio, friction variable and temperature rise are read as functions of S from standard charts.
- Design procedure: choose l/d ratio (0.5-1.5), permissible p, and a target h₀; compute S; read ε and friction; then check the temperature rise by heat balance.

**Heat balance:** heat generated H_g = f W V (V = π d N, f friction coefficient) must equal heat dissipated H_d = C A (T_b − T_a), where A is the exposed area and C the heat dissipation coefficient. The operating temperature sets the actual viscosity - so the design is iterative.

**Bearing materials** must have conformability, embeddability, fatigue strength, thermal conductivity and low friction: babbitt (whitemetal), bronze, aluminium alloys, and polymer/ceramic liners. **Housing and mounting** must ensure roundness, stiffness, alignment, oil supply and sealing.

## Rolling contact bearings
Types: deep-groove ball, cylindrical roller, tapered roller, needle, spherical roller, thrust bearings. They are rated by:
- **Static load capacity C₀:** for the allowable permanent deformation under stationary load.
- **Dynamic load capacity C:** the load giving one million revolutions of rating life.
- **Equivalent dynamic load:** P = X F_r + Y F_a (for pure radial load P = F_r).
- **Bearing life:** L₁₀ = (C/P)^p million revolutions, p = 3 for ball bearings, 10/3 for roller bearings. In hours: L₁₀h = (10⁶/(60 n)) (C/P)^p.

**Stribeck's equation** relates the maximum load on a ball to the radial load for zero clearance: F_max ≈ 4.37 F_r/z for a single-row ball bearing, showing how load is shared among z balls.

**Selection:** compute P with a service-factor allowance, choose the required life, then pick a bearing with C ≥ P L^(1/p) from a manufacturer's catalogue, also checking C₀, speed limit and lubrication method.

**Exam tip:** for life problems, convert hours to million revolutions first, and remember the exponent difference between ball and roller bearings.

## Quick self-check
1. What is the Sommerfeld number? - S = (r/c)²(μN/p), a dimensionless bearing parameter.
2. Give the L₁₀ life formula. - L₁₀ = (C/P)^p million revolutions.
3. Which bearing handles combined radial and thrust load? - Tapered roller (or angular-contact ball) bearing.
