# ENERGY STORAGE DEVICES (MNMUT409) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers EV batteries: types, ratings, parameters, curves and aging, cell construction, testing, models and state estimation, plus energy management and hybridization.

## Types of batteries and comparison
A battery cell converts chemical energy into electrical energy through redox reactions; cells are primary (non-rechargeable) or secondary (rechargeable).
- Common chemistries: lead-acid, nickel-cadmium, nickel-metal hydride, lithium-ion and lithium iron phosphate (LFP).
- Compare by specific energy, power, cycle life, cost, safety and memory effect; Li-ion dominates EV traction, lead-acid the 12 V auxiliary loads.

**Exam tip:** Prepare a comparison table of chemistry, specific energy, cycle life and typical EV use.

## Battery rating, range and recycling
- Ratings: nominal voltage (V), capacity (Ah), C-rate and energy (`Wh = V × Ah`).
- Range depends on usable pack energy and consumption: `Range ≈ usable energy / consumption (Wh/km)`.
- Recycling routes: pyrometallurgical (smelting), hydrometallurgical (leaching) and direct, recovering Li, Ni, Co, Mn, Cu and Al; second-life stationary use usually comes first.

**Exam tip:** State your assumptions whenever you compute range.

## Battery parameters and pack discharge curves
- Key parameters: capacity, energy, SOC, internal resistance, round-trip efficiency and self-discharge.
- A discharge curve plots terminal voltage against capacity at constant current or power: an IR drop, a plateau and a rapid end-of-discharge fall (knee).
- Higher C-rate lowers voltage and usable capacity (Peukert effect).

**Exam tip:** Label the IR drop and the knee point on your sketch.

## Battery aging
- Calendar aging (time, temperature, SOC) and cycle aging (throughput, depth of discharge, C-rate) cause SEI growth, lithium plating and active-material loss.
- Aging appears as capacity fade and resistance growth.

## Constructional features of battery types
### Nickel-based battery
- NiCd uses nickel hydroxide and cadmium electrodes in KOH; NiMH replaces cadmium with a hydrogen-storing metal hydride.
- Robust and abuse-tolerant, but memory effect (NiCd) and lower specific energy.

### Lead-acid battery
- PbO2 positive, Pb negative, dilute H2SO4 electrolyte; about 2 V per cell.
- Cheap and high-current capable, but heavy and low specific energy (about 30-40 Wh/kg).

### Lithium-ion battery
- Lithium metal-oxide positive (e.g., NMC, LCO), graphite negative, organic electrolyte and separator.
- About 3.6-3.7 V per cell and 150-250 Wh/kg; requires a protection circuit.

### Lithium-phosphate (LFP) battery
- LiFePO4 positive (about 3.2-3.3 V) with graphite negative: excellent thermal stability, long cycle life and lower cost, but somewhat lower energy density.

### Graphene battery
- Graphene electrodes give high conductivity and surface area, promising fast charging and high power; real performance depends on the full cell design, not graphene alone.

**Exam tip:** Sketch the cell and label positive and negative electrodes, electrolyte, separator and casing.

## Common battery testing methods
- Capacity test by constant-current discharge; C-rate, pulse-power and hybrid pulse power characterization (HPPC) tests for power capability and resistance.
- Cycle-life tests, electrochemical impedance spectroscopy (EIS) and abuse tests (overcharge, nail penetration, thermal); coulombic efficiency = discharge Ah / charge Ah.

## Battery models and SOC, SOD, SOH, DOD
- Electrical models: Rint (source plus resistance) and Thevenin (RC branches); electrochemical models also exist.
- `SOC` = remaining charge / rated capacity; `DOD = 1 - SOC`; `SOD` denotes the depth-of-discharge state in many texts; `SOH` = current capacity or power / initial value.
- Estimation: coulomb counting, open-circuit voltage lookup, Kalman filtering and impedance-based methods.

**Exam tip:** Coulomb counting drifts, OCV needs a rested cell, and a Kalman filter combines both.

## High energy and power density batteries
- Specific energy (Wh/kg) favours range; specific power (W/kg) favours acceleration; a Ragone plot shows the trade-off.
- LFP favours power and cycle life; high-Ni NMC favours energy.

## Energy management strategies
- Rule-based (thermostat, fuzzy), optimisation-based (ECMS, dynamic programming) and learning-based strategies aim to minimise energy use, protect the battery and share power between sources.
- Rule-based is simple but suboptimal; dynamic programming is optimal but needs the full drive cycle; ECMS is near-optimal and implementable.
- Implementation issues: driver behaviour, prediction, computation limits, calibration and real-time constraints.

## Hybridization of energy storage devices
- Combine a high-energy battery with a high-power supercapacitor, flywheel or fuel cell.
- Topologies: passive (parallel), active (DC-DC) and battery-ultracapacitor.
- Benefits: peak power, longer battery life and better regenerative braking capture.

## Quick self-check
1. Define SOH. - Current capacity (or power) divided by the initial value.
2. Why does a discharge curve fall faster at high C-rate? - Higher current increases the IR drop and reduces usable capacity.
3. Which energy management strategy is optimal but needs the whole drive cycle in advance? - Dynamic programming.
