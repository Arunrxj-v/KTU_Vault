# Environmental Engineering II (CE402) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers secondary (biological) treatment - contact beds, intermittent sand filters, trickling filters, activated sludge, RBCs, septic and Imhoff tanks - plus the process engineering behind them: mass balance, kinetics, equilibrium and reactor models.

## Secondary treatment methods
- **Contact bed:** a tank filled with media that is filled with sewage, drained, and allowed to aerate; a simple batch biological process with low efficiency.
- **Intermittent sand filter:** sewage is applied intermittently to a sand bed; physical straining plus biological growth in the sand oxidises organic matter. Requires resting periods.
- **Trickling filter:** a bed of rough media (stone or plastic) over which sewage is sprinkled; a zoogleal biofilm oxidises organic matter. Design parameters: hydraulic loading (m³/m²/day), organic loading (kg BOD/m³/day), recirculation ratio. Standard filters are low-rate; **high-rate** filters use recirculation and higher loadings with smaller area.
- **Activated sludge process (ASP):** an aerated tank with mixed liquor suspended solids (MLSS) followed by a secondary clarifier, with return activated sludge (RAS) and waste activated sludge (WAS). Key parameters: `F/M = Q·S0/(V·X)` (food-to-microorganism ratio), sludge age/SRT `θc = V·X/(Qw·Xr + Qe·Xe)`, MLSS, hydraulic retention time, dissolved oxygen (1-3 mg/L), and recycle ratio. Handles high-quality effluent in a small area.
- **Rotating biological contactor (RBC):** partially submerged rotating discs with attached biofilm; aeration comes from rotation; modular, low operator attention.
- **Septic tank:** a combined settling/anaerobic digestion tank; design by detention time (~24 h) plus sludge and scum storage; effluent needs land or further treatment.
- **Imhoff tank:** a two-storey tank - upper settling chamber with sloped walls, lower digestion chamber - so settled sludge digests separately without disturbing the settling zone.

**Exam tip:** Compare trickling filter vs ASP: TF is robust, low energy, larger footprint, lower effluent quality; ASP is compact, higher effluent quality, energy-intensive and needs skilled operation.

## Mass balance, kinetics and equilibrium
- **Mass balance:** accumulation = input − output ± reaction. In steady state, `Q·S0 = Q·S + V·r`, where `r` is the reaction rate.
- **First-order kinetics** for BOD removal: `r = -k·S`, so `dS/dt = -k·S`.
- **Equilibrium processes** (adsorption, ionisation) are described by equilibrium constants; they determine final concentrations but not rates.
- These concepts let us predict effluent concentration from reactor type, volume and flow.

## Reactor types
- **Continuously stirred tank reactor (CSTR):** complete mixing, effluent concentration equals tank concentration. For first-order decay at steady state: `S = S0/(1 + k·θ)`, where `θ = V/Q`.
- **Plug-flow reactor (PFR):** no axial mixing, concentration changes along the length: `S = S0·e^(-k·θ)`.
- For the same `k` and `θ`, the PFR achieves greater removal than the CSTR because the PFR keeps a high substrate concentration through part of the reactor and avoids short-circuiting dilution.
- Real tanks fall between the two (dispersion number); the hydraulic regime affects performance, which is why flow patterns and baffling matter in ASP design.

**Exam tip:** Derive or quote the CSTR and PFR first-order formulas; comparing them is a common 9-mark question.

## Quick self-check
1. Define F/M ratio. — Food-to-microorganism ratio = Q·S0/(V·X), kg BOD per kg MLSS per day.
2. Which reactor gives better first-order removal, CSTR or PFR, for equal volume? — PFR (S = S0e^−kθ vs S0/(1+kθ)).
3. What distinguishes an Imhoff tank from a septic tank? — Separate upper sedimentation and lower digestion chambers.
