# HEAT TRANSFER OPERATIONS (CHT204) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers boiling and condensation heat transfer, then moves to evaporation - single- and multiple-effect evaporators, their auxiliaries, performance, and the feeding arrangements used in industry. These are the core unit operations behind concentration of solutions and steam economy in process plants.

## Pool boiling and regimes
Pool boiling occurs when a heated surface is submerged in a stagnant pool of liquid at its saturation temperature.
- Natural convection (small dT): single-phase convection.
- **Nucleate boiling:** bubbles form at nucleation sites; the ideal operating region with high heat flux and moderate temperature difference.
- **Critical heat flux (CHF):** peak of the boiling curve - beyond it, vapour blankets the surface.
- **Transition boiling:** unstable film, decreasing flux with increasing dT.
- **Film boiling:** stable vapour film; high dT but low flux; the Leidenfrost point marks its minimum flux.
- **Zuber correlation for CHF:** q_max = 0.149 h_fg rho_v^0.5 [sigma g (rho_l - rho_v)]^0.25.
**Exam tip:** Sketch the boiling curve (q vs. dT) and label all regimes - nearly guaranteed in some form.

## Condensation
Condensation occurs when vapour contacts a surface below its saturation temperature.
- **Dropwise:** droplets form and fall; very high heat transfer coefficients (up to ~10 times film), but hard to maintain without promoters.
- **Filmwise:** a continuous liquid film drains under gravity and controls the resistance; common in practice.
- **Nusselt theory for film condensation on a vertical plate (no derivation required):** h = 0.943 [k_l^3 rho_l (rho_l - rho_v) g h_fg / (mu_l L dT)]^0.25.
**Exam tip:** Remember h depends on dT^(-1/4) - heat flux rises with dT but h falls.

## Evaporation and evaporator types
Evaporation concentrates a solution by boiling off solvent (usually water) using steam as the heating medium.
- **Short-tube vertical (calandria) evaporator:** a bundle of vertical tubes with a central downcomer; natural circulation; suitable for scaling and foaming liquids, low cost.
- **Auxiliaries:** steam traps (remove condensate), vacuum devices (ejectors/vacuum pumps reduce boiling point), entrainment separators (demisters prevent product loss).
**Exam tip:** Match each auxiliary with its function - a three-mark favourite.

## Performance, capacity and economy
- **Capacity:** mass of vapour produced per unit time (kg/s).
- **Economy:** kg of vapour per kg of steam supplied; about 0.8-0.9 for a single effect (below 1 because of feed heating and boiling-point elevation).
- **Factors affecting performance:** boiling-point elevation, liquid head (hydrostatic), fouling, entrainment, non-condensables, feed temperature and concentration.
- **Material and energy balance for a single effect:** F = L + V (total), F x_F = L x_L (solute), and F h_F + S h_S = L h_L + V h_V + S h_c.
**Exam tip:** Write the three balances before solving any numerical - they are the method marks.

## Multiple-effect evaporators and feeding arrangements
Steam from effect 1 heats effect 2, etc., so roughly N kg of vapour are produced per kg of steam in an N-effect unit (economy ~ 0.8N with rising boiling-point elevation losses).

Feeding arrangements:
- **Forward feed:** feed enters effect 1 and flows with the vapour. Merits: simplest, often no pumps, feed is hot. Demerits: the last effect handles the most viscous, concentrated liquid at the lowest temperature - poor heat transfer.
- **Backward feed:** feed enters the last effect against the steam direction. Merits: concentrated liquid is handled at high temperature (lower viscosity, better h). Demerits: pumps between effects, more heat for cold feed.
- **Mixed feed:** combines both to balance pumping cost and heat economy.
- **Parallel feed:** fresh feed to each effect; used for crystallising solutions.
**Exam tip:** Compare forward vs. backward feed in a two-column table: direction, pumping, viscosity handling, heat economy.

## Quick self-check
1. What is critical heat flux in pool boiling? - The maximum heat flux at the end of nucleate boiling, beyond which a vapour blanket forms.
2. Define evaporator economy. - Mass of vapour produced per unit mass of steam supplied.
3. Which feed arrangement best handles viscous concentrated liquor and why? - Backward feed, because the concentrated liquor is in the hottest effect, reducing viscosity.
