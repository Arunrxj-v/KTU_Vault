# Electrical System Design (EE405) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns principles into a design procedure for buildings: assessing load, applying diversity, sizing conductors and boards, drawing single-line diagrams and estimating material. It also covers lighting design calculations and the pre-commissioning tests that prove an installation is safe before energisation.

## General requirements for electrical installations
Residential, commercial and high-rise buildings share the same safety objectives - protection against shock, fire and overload - but differ in scale and services.
- **Residential:** adequate circuits, RCCB protection, correct earthing, provision for future load, safe access to switches.
- **Commercial:** higher load density, three-phase distribution, emergency lighting, UPS for critical loads, metering per tenant.
- **High-rise:** vertical risers, fire-rated cables, standby generator/UPS, lift supply, lightning protection, earthing of structural steel, and statutory fire-safety requirements.

Common requirements: compliance with IS 732 and the National Building Code, proper earthing, discrimination, and maintainable access.

## Load survey and diversity factor
A **load survey** inventories every connected load (lighting, sockets, motors, HVAC, lifts) with its rating and duty.
- Connected load = sum of all equipment ratings.
- **Diversity factor** = sum of individual maximum demands / maximum demand on the supply. It is at least 1 and recognises that all loads never peak together.
- Designers more often use a **demand factor** (maximum demand / connected load, at most 1) per load category.

The maximum demand determines service size, transformer rating and metering. An accurate survey avoids oversizing (wasted cost) or undersizing (nuisance tripping).

## Sizing conductors, boards and protection
- **Wires:** compute branch current, apply derating for ambient temperature and grouping, check voltage drop (typically at most 3% for a final circuit) and short-circuit withstand.
- **MSB (Main Switch Board):** incoming from the transformer or service, with main breaker, metering and busbars.
- **SSB (Sub Switch Board):** fed from the MSB, distributes to sections or floors.
- **DB (Distribution Board):** final circuits with MCBs/RCCBs per circuit.

Protection is selected so the device rating lies between design current and cable capacity (**Ib ≤ In ≤ Iz**), with backup and selectivity.

## Design steps, estimation and SLD
Typical sequence:
1. Collect loads and survey.
2. Compute maximum demand with diversity.
3. Decide supply type and voltage.
4. Select cables and protection.
5. Lay out boards and conduits.
6. Prepare a **single-line diagram (SLD)** showing sources, boards, breakers and feeders.
7. Estimate quantities (cables, boxes, switches, breakers, earth wire).
8. Verify.

Electrical CAD is optional but standard in professional practice. Material estimation multiplies measured quantities by rates, adding wastage and labour to give project cost.

**Pre-commissioning tests:** insulation resistance, earth resistance, polarity, continuity of protective conductors, RCD trip test, and visual inspection - all recorded before energising.

## Lighting design calculations
- **Luminous flux (Φ):** total light output of a lamp, in lumens (lm).
- **Luminous intensity (I):** flux per solid angle, in candelas (cd), I = Φ/ω.
- **Illuminance (E):** flux incident per unit area, in lux (lx), E = Φ/A.

Lumen method for the number of lamps:
**N = (E × A) / (Φ × CoU × LLF)**
where A is the area (m²), E the required illuminance, CoU the coefficient of utilisation (depends on room index and reflectances) and LLF the light loss factor (lamp lumen depreciation, dirt, maintenance).

**Exam tip:** Work in consistent units - a lux is a lumen per square metre - and state the CoU and LLF you assumed.

## Quick self-check
1. Define diversity factor. - Sum of individual maximum demands divided by the maximum demand on the supply.
2. What does the lumen method compute? - The number of lamps needed to reach a required illuminance.
3. Name two pre-commissioning tests. - Insulation resistance and earth resistance (also polarity and RCD trip tests).
