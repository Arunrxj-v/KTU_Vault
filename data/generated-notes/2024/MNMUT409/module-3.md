# ENERGY STORAGE DEVICES (MNMUT409) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats supercapacitors and ultracapacitors: features, electrochemical fundamentals, electrode-electrolyte interfaces, performance metrics, design and fabrication, and technologies including graphene-based devices. It then introduces the flywheel and hybridization, and closes with battery charging: requirements, architectures, power factor, standards and wireless charging.

## Supercapacitors and ultracapacitors: features and working principle
A supercapacitor stores charge at the electrode-electrolyte interface and has far higher capacitance than a conventional capacitor.
- Features: high power density, very long cycle life, fast charging and low energy density; low equivalent series resistance (ESR) matters.
- Families: electric double-layer capacitors (EDLC, electrostatic) and pseudocapacitors (fast Faradaic redox); "ultracapacitor" usually means an organic-electrolyte EDLC (about 2.7 V per cell).

**Exam tip:** Contrast supercapacitor (power, life) with battery (energy, chemistry) in a short table.

## Electrochemical fundamentals and electrode-electrolyte interfaces
- Charge is stored in the electric double layer (Helmholtz, Gouy-Chapman and Stern models); interface capacitance `C = εA/d` grows with electrode area and a thinner double layer.
- Electrode materials: activated carbon, carbon nanotubes, graphene; electrolytes: aqueous, organic or ionic liquid.
- Pseudocapacitance comes from fast surface redox reactions (RuO2, MnO2, conducting polymers).
- For two electrodes in series: `1/C_cell = 1/C_pos + 1/C_neg`.

**Exam tip:** Explain that ions accumulate at the interface; this is the crux of electrode-electrolyte questions.

## Charge-discharge characteristics and energy/power density
- At constant current the voltage rises or falls almost linearly, unlike a battery's flat plateau.
- Energy `E = ½CV²`; maximum power `P = V²/(4ESR)`; time constant `τ = RC`.
- On a Ragone plot supercapacitors sit between conventional capacitors and batteries.

**Exam tip:** Because `E ∝ V²`, raising the cell voltage from 2.7 V to 3.0 V raises energy by about 23% - a good numerical point.

## Design, fabrication and ultracapacitor technologies
- Components: two porous electrodes, separator, electrolyte, current collectors and packaging.
- Fabrication: coat activated carbon with binder and additive on the collector, dry, calender, wind or stack with a separator, fill electrolyte and seal.
- Technologies: EDLC, pseudocapacitor, hybrid (one capacitive and one battery-like electrode) and lithium-ion capacitor.
- Graphene-based ultracapacitors: very high theoretical surface area (about 2630 m²/g) and conductivity, but restacking reduces real performance.

## Introduction to flywheel and hybridization
- A flywheel stores kinetic energy, `E = ½Iω²`, and acts as a high-power buffer.
- Hybridization combines a high-energy battery with a high-power supercapacitor or flywheel to meet peaks, capture braking energy and extend battery life.

## Battery charging: basic requirements
- A supply matching the battery voltage and chemistry, with the correct charge profile (constant current-constant voltage for Li-ion).
- Current limiting, accurate voltage regulation, proper termination, temperature monitoring and protection against reverse polarity and overcharge.
- Galvanic isolation and communication with the battery management system.

## Charger types and architectures
- On-board versus off-board; unidirectional versus bidirectional (allowing vehicle-to-grid).
- Typical architecture: AC-DC power-factor-correction stage followed by an isolated DC-DC converter.
- Slow AC charging, moderate AC charging and fast DC charging.

## Grid voltages, frequencies and wiring
- Typical supplies: 120 V/60 Hz, 230 V/50 Hz, and three-phase industrial systems.
- Wiring includes live, neutral and protective earth; correct earthing, residual-current protection and cable sizing for the charging current.

## Charger functions
- Rectification, power factor correction, voltage/current control, protection, metering and communication (e.g., CAN, PLC).

## Real power, apparent power and power factor
- Real power `P` (W), reactive power `Q` (var), apparent power `S` (VA); `S² = P² + Q²`.
- Power factor `PF = P/S = cos φ`.
- A poor power factor draws extra current for the same useful power, loading the grid and the wiring.

**Exam tip:** A 3.3 kW charger at PF 0.7 draws about 4.7 kVA; explain why utilities care about kVA.

## Charging standards, technologies and wireless charging
- Conductive standards: IEC 61851, SAE J1772, CHAdeMO, CCS, GB/T (India: Bharat AC/DC); they define connector geometry, safety, signalling and communication.
- Wireless charging uses resonant inductive coupling between aligned coils (static) or along a road (dynamic); efficiency falls with misalignment and distance, and interoperability and safety are key issues.

## Quick self-check
1. State the energy and power formulas for a supercapacitor. - `E = ½CV²` and `P = V²/(4ESR)`.
2. What mainly separates a supercapacitor from a battery? - The supercapacitor stores charge electrostatically with high power and long life; the battery stores energy chemically with high energy.
3. Define power factor. - The ratio of real power to apparent power, `cos φ`.
