# Network Analysis And Synthesis (EET292) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
For sinusoidal steady state, phasors turn differential equations into algebra. This module covers AC circuit analysis, resonance and frequency response, magnetically coupled circuits, and the two-port parameters used to describe networks as building blocks.

## AC steady-state analysis
- Impedance Z = R + jX; admittance Y = 1/Z.
- The same KVL/KCL, node and mesh methods apply with complex numbers.
- Series resonance minimises impedance; parallel resonance maximises it.
- Instantaneous power leads to the power triangle with P, Q and S.

## Resonance and frequency response
- Series RLC: ω0 = 1/√(LC); at resonance XL = XC and the current is maximum.
- Quality factor Q = ω0L/R = 1/(ω0CR) = (1/R)√(L/C).
- Bandwidth BW = ω0/Q, bounded by the half-power frequencies.
- Sharp resonance is useful in tuning and unwanted in power systems.

**Exam tip:** Q also measures how many times the reactive energy stored exceeds the energy lost per radian.

## Magnetically coupled circuits
- Mutual inductance M gives v2 = M di1/dt; the coupling coefficient k = M/√(L1L2) ≤ 1.
- The dot convention fixes the sign of the induced voltage.
- The ideal transformer is the limit as k → 1.

## Two-port networks
- Parameters relate V1, I1, V2 and I2: Z-parameters, Y-parameters, h-parameters and ABCD (transmission).
- Reciprocity: z12 = z21 (passive, bilateral); symmetry: z11 = z22 in a symmetrical network.
- Interconnections: series (Z adds), parallel (Y adds), cascade (ABCD multiplies).
- h-parameters suit transistors; ABCD suits transmission lines and cascades.

## Filters
- Low-pass, high-pass, band-pass and band-stop responses come from the same transfer function.
- The cut-off frequency is where the magnitude falls to 1/√2 (−3 dB).
- Each pole gives 20 dB/decade of roll-off, so the order sets selectivity.
- Passive filters use RLC elements; active filters use op-amps. A band-pass response is a series resonance taken across the resistor.

## Quick self-check
1. At series resonance, what is the impedance? - Purely resistive and minimum, equal to R.
2. Define Q of a resonant circuit. - ω0 × stored energy / average power loss (ω0L/R for series).
3. Condition for a reciprocal two-port? - z12 = z21 (equivalently y12 = y21).
