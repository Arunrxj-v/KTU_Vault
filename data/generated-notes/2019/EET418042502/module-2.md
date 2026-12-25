# ELECTRIC AND HYBRID VEHICLES (EET418042502) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the energy storage side of electric and hybrid vehicles: the main battery chemistries, supercapacitors and flywheels, charging strategies and cell equalisation. It also explains the working principle of hydrogen fuel cells and what limits their practical efficiency.

## Battery types
- **Lithium-ion**: highest energy density, no memory effect; common chemistries NMC, LFP and NCA.
- **Nickel-metal hydride (NiMH)**: used in early hybrids; moderate density but tolerant of abuse.
- **Sodium-based** (Na-ion, ZEBRA): abundant raw materials, promising where low cost matters.
- **Metal-air** (e.g. zinc-air): very high theoretical energy, but poor rechargeability limits use.
- Key comparison parameters: specific energy (Wh/kg), specific power, cycle life, cost and safety.

## Supercapacitors and flywheels
- A supercapacitor stores charge electrostatically - very high power, low energy - ideal for acceleration peaks and regenerative braking.
- A flywheel stores kinetic energy in a spinning rotor; it gives high power and long life if losses are kept low in vacuum with magnetic bearings.
- Both are often combined with a battery pack rather than used alone.

## Battery charging strategies
- **CC-CV**: constant current until a limit voltage, then constant voltage while current tapers.
- Other strategies: pulse, taper and adaptive charging based on state of charge and temperature.
- Charging rate is expressed as C-rate (1C = full capacity in one hour).
- Fast charging must respect cell limits; regenerative charging recovers braking energy.

## Charge equalisation
- Cells in series drift apart with age and temperature, so some become overcharged or over-discharged.
- **Passive** equalisation bleeds energy from the highest cells through resistors.
- **Active** equalisation shuttles energy between cells using capacitors or inductors, saving energy.
- The BMS monitors voltage and temperature and carries out balancing to protect cells and extend pack life.

## Hydrogen fuel cell: principle
- At the anode: \(H_2 \rightarrow 2H^+ + 2e^-\).
- At the cathode: \(O_2 + 4H^+ + 4e^- \rightarrow 2H_2O\).
- A proton exchange membrane conducts ions while electrons flow through the external circuit; platinum catalyses the reactions.
- Reversible cell voltage is about 1.23 V; a loaded cell delivers roughly 0.6-0.7 V, so many cells are stacked in series.

## Practical efficiency of fuel cells
- Maximum theoretical efficiency is \(\Delta G/\Delta H\), about 83% at room temperature.
- Practical PEM efficiency is roughly 40-60%, limited by activation, ohmic and concentration polarisation.
- Auxiliaries (pumps, compressor) and hydrogen production/storage further reduce well-to-wheel efficiency.
- Waste heat can be recovered for cogeneration.

## Quick self-check
1. Which chemistry dominates modern EV packs and why? - Lithium-ion, because it gives high specific energy and power with long cycle life.
2. What is a supercapacitor best used for in a vehicle? - High-power peaks such as launch assist and regenerative braking.
3. What limits practical fuel-cell efficiency? - Polarisation losses (activation, ohmic, concentration) plus auxiliary loads.
