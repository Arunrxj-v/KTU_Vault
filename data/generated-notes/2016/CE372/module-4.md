# Engineering Hydrology (CE372) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Flood estimation gives the design discharge for bridges, culverts, spillways and flood-control works, while flood routing predicts how a flood wave moves through a reservoir or channel. This module covers peak-flow estimation, flood-frequency analysis and the common routing methods.

## Peak discharge estimation
- **Rational method:** **Q = 0.278 C I A** (Q in m³/s, A in km², I in mm/h) where C is the runoff coefficient, I the design rainfall intensity for the time of concentration, and A the catchment area.
- **Empirical formulas:** Dickens Q = Cd A^(3/4) and Ryves Q = C A^(2/3), developed for specific regions.
- **SCS curve-number method:** converts rainfall to runoff using CN, which depends on soil group, land use and antecedent moisture.

Key points:
- The rational method is limited to small catchments (roughly below 50 km²).
- I is taken for a duration equal to the time of concentration.
- C ranges from about 0.1 for parks to 0.9 for paved areas.

**Exam tip:** in the rational method, match the intensity duration to tc and use the design return period.

## Flood-frequency analysis
Annual peak flows are fitted to a probability distribution to estimate the flood for a return period T.

- The **return period** T = 1 / P(X ≥ x) and the risk over n years is **R = 1 - (1 - 1/T)^n**.
- **Gumbel (EV1) distribution:** xT = x̄ + K σ, where the reduced variate y = -ln[-ln(1 - 1/T)] and K = (y - yn)/Sn.
- **Log-Pearson III** is widely used in the USA; plotting positions use the Weibull formula P = m/(n+1).

Key point: a 100-year flood has a 63% chance of occurring at least once in 100 years - a common conceptual trap.

## Reservoir routing
Storage-indication (modified Puls) method:
**I1 + I2 + (2S1/Δt - O1) = (2S2/Δt + O2)**
where I = inflow, O = outflow and S = storage. A storage-elevation-outflow table is used step by step.

Key points:
- Routing attenuates the peak and delays it (lag).
- The emergency spillway and freeboard are designed from the routed peak.

## Channel routing
The **Muskingum method** is the standard:
**S = K [x I + (1 - x) O]**
where K is the travel time and x (0 to 0.5) is a weighting factor. Combined with continuity, this yields:
**O2 = C0 I2 + C1 I1 + C2 O1**
with C0, C1, C2 functions of K, x and Δt.

Key points:
- Choose Δt so that K/3 ≤ Δt ≤ K.
- Negative coefficients indicate an unsuitable Δt.

**Exam tip:** write the C0, C1, C2 formulas, compute them numerically, then fill the routing table.

## Flood management
Structural measures: reservoirs, levees, channel improvement, flood walls. Non-structural measures: flood forecasting and warning, zoning, insurance, relocation. Design is usually based on a standard project flood or probable maximum flood for spillways.

## Quick self-check
1. Give the rational formula and its units.
   - Q = 0.278 C I A, Q in m³/s, A in km², I in mm/h.
2. What is the risk of a 50-year flood in 20 years?
   - R = 1 - (1 - 1/50)^20 ≈ 33%.
3. Why does routing reduce a flood peak?
   - Channel and reservoir storage temporarily hold water, spreading the inflow volume over a longer time.
