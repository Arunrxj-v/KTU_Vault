# ENERGY STORAGE DEVICES (MNMUT409) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers fuel cell vehicles: layout, energy storage analysis and characteristics, and the main fuel cell types with their electrodes, electrolytes and performance. It then treats hydrogen as a fuel: sources, production, storage and handling, engine performance, emissions and safety.

## Layout of a fuel cell vehicle
- Main parts: fuel cell stack, hydrogen tank, air compressor, power electronics, traction motor, buffer battery or supercapacitor, and thermal management.
- The stack supplies steady power while the buffer handles transients and regenerative braking.
- Versus a battery EV, an FCEV refuels faster and stores more energy per kg, but has lower round-trip efficiency and needs hydrogen infrastructure.

**Exam tip:** Draw the block diagram: H2 tank -> stack -> DC/DC converter -> motor, with a battery branch.

## Fuel cell based energy storage: analysis and characteristics
- A fuel cell converts the chemical energy of fuel and oxidant into electricity: `H2 + ½O2 -> H2O`.
- The ideal cell voltage comes from Gibbs free energy: `E = -ΔG/(nF)`, about 1.23 V per cell at standard conditions.
- The V-I curve has three regions: activation loss (Tafel) at low current, ohmic loss (`IR`) in the middle, and concentration loss at high current.
- Efficiency is about `V_cell/1.25` (ratio to the enthalpy voltage), or 40-60% for real hydrogen cells; heat is a by-product.

**Exam tip:** Sketch the polarization curve and label the three loss regions - a classic 9-mark question.

## Fuel cell types
### Alkaline fuel cell (AFC)
- Electrolyte: KOH; OH- ions carry charge; operates at about 60-200 °C.
- Good performance with pure H2/O2 but intolerant of CO2, which carbonates the electrolyte.

### Proton exchange membrane (PEM) fuel cell
- Solid polymer electrolyte (e.g., Nafion); H+ moves from anode to cathode; platinum catalysts; about 60-100 °C.
- High power density and fast start-up; CO-sensitive; the favourite for automotive use.

### Direct methanol fuel cell (DMFC)
- Methanol is fed directly to the anode; PEM electrolyte; low temperature.
- Low power density and methanol crossover; suited to portable applications.

### Phosphoric acid fuel cell (PAFC)
- Electrolyte: phosphoric acid; about 150-200 °C; CO-tolerant; used for stationary power.

### Molten carbonate fuel cell (MCFC)
- Molten carbonate electrolyte; CO3²- ions; about 600-700 °C; can reform fuel internally; corrosion limits life; large stationary plants.

### Solid oxide fuel cell (SOFC)
- Solid ceramic electrolyte (e.g., yttria-stabilised zirconia); O²- conduction; about 800-1000 °C.
- High efficiency and fuel flexibility, but slow start-up and thermal stress on the ceramic.

**Exam tip:** Memorise one table row per type: electrolyte, charge carrier, temperature, and main application.

## Hydrogen fuels: sources and production
- Sources: natural gas, coal, water, biomass; labelled grey, blue or green by production path.
- Steam methane reforming (SMR), the dominant route: `CH4 + H2O -> CO + 3H2`, then water-gas shift `CO + H2O -> CO2 + H2`.
- Electrolysis of water (alkaline or PEM) using electricity; coal gasification; biomass routes.

**Exam tip:** For "production techniques", draw a block flow diagram of SMR plus shift, and one electrolyser.

## Storage and handling
- Options: compressed gas (350-700 bar), liquid hydrogen (-253 °C), metal hydrides and chemical carriers (ammonia, methanol).
- Issues: boil-off, permeation, hydrogen embrittlement of metals, venting and cryogenic insulation.

## Hydrogen engine performance and emissions
- Hydrogen has high gravimetric energy (about 120 MJ/kg) and a wide flammability range; combustion mainly gives water.
- Emissions: near-zero CO2, but NOx can form at high combustion temperature; pre-ignition and backfire are risks.
- Lean operation gives good efficiency, but power can be limited by the low volumetric energy of the air-fuel mixture.

**Exam tip:** Emphasise near-zero CO2 but possible NOx - a common short-answer trap.

## Safety aspects
- Flammability range about 4-75% in air; very low minimum ignition energy (about 0.02 mJ); the flame is nearly invisible.
- Measures: leak detection, ventilation, pressure relief, grounding, tank crash protection and standards (ISO/SAE).

## Quick self-check
1. What is the theoretical voltage of an H2/O2 fuel cell at standard conditions? - About 1.23 V.
2. Which fuel cell type uses a solid polymer membrane? - The PEM fuel cell.
3. Name two hydrogen production methods. - Steam methane reforming and water electrolysis.
