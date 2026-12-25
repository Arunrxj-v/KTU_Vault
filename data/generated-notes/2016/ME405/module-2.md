# Refrigeration and Air Conditioning (ME405) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 develops the vapour compression cycle, the workhorse of refrigeration, and the vapour absorption cycle that replaces the compressor with a heat-driven process. It covers the T-s and P-h representations, COP calculations, methods of improving COP, cascade systems, and the main absorption systems with their relative merits.

## Vapour Compression Cycle
A vapour compression refrigeration (VCR) system uses a compressor, condenser, expansion device, and evaporator with a phase-changing refrigerant.

- 1-2: isentropic compression from saturated vapour to superheated vapour; 2-3: constant-pressure condensation; 3-4: isenthalpic throttling (h3 = h4); 4-1: evaporation absorbing heat.
- Refrigerating effect q0 = h1 - h4; compressor work w = h2 - h1; COP = (h1 - h4)/(h2 - h1).
- On the T-s diagram the cycle lies under the vapour dome; on the P-h diagram it is a quadrilateral between two pressure levels.
- It beats air cycles because the latent heat of vaporisation gives a much larger refrigerating effect per kg of fluid.

**Exam tip:** Throttling is isenthalpic, not isentropic; confusing the two is the most common error in numericals.

## Improving the COP
- Superheating the suction vapour protects the compressor from liquid slugging; the COP improves only when the superheat is picked up from the cold space.
- Undercooling (subcooling) the liquid after the condenser lowers h4 and so increases the refrigerating effect with no extra compressor work; COP clearly improves.
- Liquid-suction heat exchanger: the cold suction vapour subcools the warm liquid, combining both effects.
- Other measures: raise the evaporator pressure, lower the condenser pressure, keep the two pressures close, and avoid pressure drops in the lines.

**Exam tip:** When asked how to improve COP, sketch the P-h diagram before and after subcooling to show the larger refrigerating effect.

## Cascade Systems
A cascade system couples two or more VCR cycles that use different refrigerants.

- The condenser of the low-temperature cycle rejects heat to the evaporator of the high-temperature cycle through a cascade heat exchanger.
- Each cycle works at a moderate pressure ratio, so volumetric efficiency stays high and very low temperatures (below -70 °C) become possible.
- Typical use: cold storage and gas liquefaction, where a single refrigerant would need extreme pressures.

**Exam tip:** Cascade means several separate cycles stacked; compound (multi-stage) means one refrigerant compressed in stages.

## Vapour Absorption Systems
A vapour absorption system replaces the compressor with an absorber, a pump, a generator, and a rectifier, and uses heat instead of shaft work.

- Ammonia-water system: ammonia is the refrigerant and water the absorbent; it is effective at low temperatures and needs the vapour distilled from the solution.
- Lithium bromide-water system: water is the refrigerant and LiBr the absorbent; it is used in large air conditioning plants driven by waste heat or steam.
- Electrolux system: three fluids (ammonia, water, hydrogen) with no pump; hydrogen equalises the pressure and circulation is by gravity.
- COP_absorption = Q_evaporator / Q_generator; it is lower than the VCR COP, but the energy input may be free waste heat.
- Drawbacks: larger and heavier for the same capacity, needs a heat source and cooling water, lower COP, and more complex solution maintenance.

**Exam tip:** Compare absorption with compression on at least four points: energy input, moving parts, COP, size, and noise.

## Quick self-check
1. Why is throttling drawn vertically on a P-h diagram? - It is isenthalpic, so h stays constant while the pressure falls.
2. Which absorbent is paired with water in a LiBr system? - Lithium bromide, with water as the refrigerant.
3. What does undercooling do to COP? - It increases the refrigerating effect without extra work, so COP rises.
