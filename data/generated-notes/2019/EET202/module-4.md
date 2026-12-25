# DC Machines & Transformers (EET202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends transformer study to autotransformers and three-phase transformers: copper saving, connections and vector groupings, all-day efficiency, Scott connection, parallel operation and tap changing.

## Autotransformer and copper saving
An autotransformer has a single winding with a tapped portion shared by primary and secondary.
- Voltage ratio V1/V2 = (N1 + N2)/N2 approximately, or N1/N2 for the whole winding.
- Copper saving: compared with a two-winding transformer of the same rating, saved copper is a fraction (1 - k) of the total, where k = transformation ratio (V2/V1).
- Advantages: smaller, cheaper, better efficiency and regulation; disadvantage: no electrical isolation between windings. Used for starters (induction motor), variable AC supplies and transmission interconnection.

## Three-phase transformer construction and connections
- Three-limb core (core type) or three single-phase units (bank). Shell type also exists.
- Connections: Y-Y, Delta-Delta, Y-Delta, Delta-Y.
- Y connection: phase voltage = line voltage/sqrt(3). Delta: line current = sqrt(3) * phase current.
- Choice depends on insulation level, third harmonics and loading; Delta can handle unbalanced loads and third harmonics; Y gives a neutral point.
- In a Y-Y bank, a neutral shift can occur under unbalanced loading; Delta connections are more stable.

## Power transformer vs distribution transformer; all-day efficiency
- Power transformers: large units at generating stations/substations, loaded near full capacity continuously, high voltage.
- Distribution transformers: small, near consumers, lightly loaded for most of the day, so core loss dominates - hence all-day (energy) efficiency matters.
- All-day efficiency = output energy in kWh / input energy in kWh over 24 h.

## Scott connection
Converts three-phase to two-phase (or back). One transformer (main) is connected across two lines, its centre tap feeding the second (teaser) transformer across the third line and the centre tap. For balanced operation, the teaser transformer has sqrt(3)/2 times the turns of the main per phase, and the two secondary emfs are in quadrature. Used for supplying two-phase loads from a three-phase supply.

## Vector groupings
Clock-notation (Dd0, Yy0, Yd1, Yd11, Dy1, Dy11 etc.): uppercase for HV, lowercase for LV, digit = phase displacement of LV emf relative to HV in clock hours (x30 degrees). Grouping matters for parallel operation and protection.

## Parallel operation and tap changers
- Essential conditions: same voltage ratio, same polarity/phase sequence and vector group, similar per-unit impedance (to share load properly).
- Desirable: similar ratings and efficiency.
- Tap changers adjust turns to compensate for voltage variation: off-load (de-energised) and on-load (OLTC with diverter switch and resistor/induction transition).

## Quick self-check
1. What is the main advantage of an autotransformer? - Smaller size and cost due to copper saving, with higher efficiency.
2. Essential conditions for paralleling transformers? - Equal voltage ratio, same polarity/vector group and phase sequence.
3. What is all-day efficiency? - Energy efficiency over 24 hours, important for distribution transformers.
