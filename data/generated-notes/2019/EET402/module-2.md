# ELECTRICAL SYSTEM DESIGN AND ESTIMATION (EET402) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 moves from components to design: the requirements for residential, commercial and high-rise installations, load survey and diversity, sizing of conductors and boards, design steps and estimation, pre-commissioning tests, and lighting design calculations.

## General requirements for electrical installations
For residential, commercial and high-rise buildings, design must address: adequate power supply and distribution, protection against shock and fire, proper earthing, ventilation and accessibility of panels, emergency lighting and fire-alarm provisions, lightning protection, and compliance with the NEC and local building rules. High-rise buildings add vertical distribution, fire-lift supplies, standby generation and pressure considerations.

## Load survey and diversity factor
**Load survey:** list every load (lamp, fan, socket, AC, motor) with its wattage and estimate the maximum demand per circuit and per phase.

**Diversity factor:** not all loads operate at once.

`Diversity factor = sum of individual maximum demands / maximum demand of the system`

A diversity factor greater than 1 reduces the transformer or cable size below the arithmetic sum. Its inverse is the coincidence factor. The resultant load is the connected load multiplied by the demand factor.

## Sizing and selection
- **Wires and cables:** choose by current-carrying capacity after derating (ambient temperature, grouping, conduit fill), voltage drop limit (often 3% for final circuits, 5% overall), and short-circuit withstand.
- **MSB (main switchboard), SSB (sub-switchboard) and DB (distribution board):** sized by total connected load per board and phase balance; protection devices rated with discrimination so the downstream device trips first.
- **Protection devices:** co-ordinate MCB/MCCB ratings with cable capacity and earth-loop impedance.

## Design steps, estimation and tests
1. Collect the architectural layout and load requirements.
2. Mark points (light, fan, socket, power) and circuit them by phase balance.
3. Calculate load, diversity, current and cable size.
4. Select protection, boards and meters.
5. Prepare the single-line diagram (SLD).
6. Estimate material: quantity lengths (allow vertical drop and wastage), conduits, boxes, switches, cable sizes, boards, earthing.
7. Verify and test.

Electrical CAD helps draw layouts and SLDs but is optional.

**Pre-commissioning tests for domestic installation:** insulation resistance (megger), earth continuity, polarity, RCCB trip test, and measurement of earth resistance.

## Lighting design calculations
- **Luminous flux** Φ - lumens (lm), the total light output.
- **Luminous intensity** I - candela (cd), flux per solid angle.
- **Illuminance** E - lux (lm/m²), flux received per unit area.

**Lumen method:** the number of luminaires is

`N = (E × A) / (Φ_lamp × n × CU × LLF)`

where A is area, n lamps per luminaire, CU the coefficient of utilisation and LLF the light loss factor.

**Factors affecting CU:** room index (size and mounting height), reflectance of ceiling, walls and floor, and luminaire type. **LLF** combines lamp lumen depreciation, luminaire dirt depreciation and room surface dirt.

## Quick self-check
1. *A hall of 100 m² needs 300 lux using 2000 lm luminaires, CU 0.6 and LLF 0.8. How many luminaires?* N = (300×100)/(2000×0.6×0.8) ≈ 31.
2. *What does diversity factor allow the designer to do?* Size equipment below the sum of all connected maximum demands, because loads do not all operate simultaneously.
3. *Which test checks insulation of new wiring?* The insulation-resistance test with a megger.
