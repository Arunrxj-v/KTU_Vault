# Environmental Engineering II (CE402) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sewer design under full and partial flow, wastewater disposal into streams (self-purification, oxygen sag, Streeter-Phelps), and preliminary and primary treatment units: screens, grit chambers, detritus chambers, flow equalisation and sedimentation tanks.

## Design of circular sewers
- Circular sewers are designed for a design flow using the Manning (or Kutter/Chezy) equation:
  `Q = (1/n)·A·R^(2/3)·S^(1/2)`, where `A` = flow area, `R` = hydraulic radius (area/wetted perimeter), `S` = bed slope, `n` = roughness.
- **Full-flow condition:** `D` chosen so that the design flow does not exceed the full-bore capacity, with a minimum velocity (self-cleansing, typically 0.6-0.9 m/s) and maximum velocity (erosion limit, ~3 m/s) checked.
- **Partial flow:** at low flows the depth `d` is less than `D`; the partial-flow hydraulic elements are read from a proportional-element chart. Interestingly, velocity peaks at about `d/D ≈ 0.8` (not at full depth), and discharge peaks near `d/D ≈ 0.94`.
- Design criteria: minimum size (150 mm for sewers), minimum cover, proper gradients, and ventilation/manholes at intervals.

**Exam tip:** The non-obvious fact that a sewer flows slightly faster at ~0.8 depth than when full is a classic short-answer question.

## Wastewater disposal and self-purification
- **Self-purification of streams:** dilution, sedimentation, oxidation, reduction, sunlight, and biological action restore stream quality downstream.
- **Dilution:** the waste is mixed with stream water; the degree of dilution depends on stream flow and waste flow.
- **Oxygen sag curve:** dissolved oxygen (DO) in a river drops below saturation after a waste discharge as carbonaceous matter decays, then recovers as reaeration exceeds oxygen demand. The lowest point is the critical deficit.
- **Streeter-Phelps equation:** `D = (K1·L0/(K2 - K1))·(e^(-K1 t) - e^(-K2 t)) + D0·e^(-K2 t)`, where `D` = DO deficit (`D = DO_saturation - DO`), `K1` = deoxygenation constant, `K2` = reaeration constant, `L0` = initial BOD, `D0` = initial deficit, `t` = travel time.
- **Critical time:** `t_c = (1/(K2 - K1))·ln[ (K2/K1)·(1 - D0(K2 - K1)/(K1·L0)) ]`.
- **Land treatment:** effluent is applied to land (ridge-and-furrow, overland flow, slow-rate infiltration) where soils and vegetation finish treatment; requires suitable land and prevents groundwater contamination.

## Preliminary and primary treatment
- **Screening:** removes rags, plastics and large debris. Coarse bars ~6-40 mm spacing; fine screens smaller. Design checks head loss (clean and clogged) and approach velocity (~0.3-0.6 m/s to avoid deposition).
- **Grit chamber:** removes sand and heavy inorganic grit that would abrade pumps. Design uses settling velocity (~0.15-0.3 mm/s for 0.2 mm particles) and a detention time of 30-60 s at peak flow.
- **Detritus chamber:** removes finer, heavier solids after grit removal; needs lower velocity and a longer detention time.
- **Flow equalisation tank:** dampens flow and strength variations so downstream units receive a steady load; it also improves settling performance.
- **Sedimentation tank (primary clarifier):** removes settleable solids by gravity. Design via **surface overflow rate** (SOR, m³/m²/day) equal to the settling velocity of the design particle, **detention time** `t = V/Q` (typically 1.5-2.5 h), weir loading, and solids loading. BOD removal is typically 30-40%, suspended solids 50-70%.
- **Stoke's law** for discrete settling: `v = g(ρs - ρ)d²/(18μ)`.

**Exam tip:** Distinguish grit (inorganic, high settling velocity) from primary sludge (organic, lower velocity) and justify grit removal before pumps.

## Quick self-check
1. Write the Streeter-Phelps sag equation. — D = (K1L0/(K2−K1))(e^−K1t − e^−K2t) + D0e^−K2t.
2. On what parameter is a sedimentation tank sized? — Surface overflow rate (equal to the settling velocity of the design particle).
3. Why remove grit before pumps? — It is abrasive and damages impellers and valves.
