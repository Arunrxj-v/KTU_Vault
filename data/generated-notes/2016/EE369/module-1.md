# High Voltage Engineering (EE369) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the generation of high voltages for testing and research: high DC voltages from rectifier and multiplier circuits, electrostatic generators, high AC voltages from cascaded transformers and resonant circuits, and impulse voltages and currents from multistage impulse generators.

## Generation of high DC voltages
High DC is needed for DC cable tests, HVDC equipment and electrostatic applications.
- Half-wave rectifier circuit: a transformer feeds a rectifier valve and a smoothing capacitor; the output approaches the peak value V_max with ripple depending on load and capacitance. For a load current I and frequency f, ripple δV ≈ I/(fC). Regulation is poor for heavy loads.
- Voltage doubler/full-wave circuit: two capacitors charge on alternate half-cycles to roughly double the output.
- Cockcroft-Walton voltage multiplier: a ladder of capacitors and diodes; each stage adds approximately 2V_max (under no load), so n stages give about 2nV_max. Under load the output drops roughly in proportion to I·n³/(fC), so the multiplier is best suited to low-current loads. It is compact and widely used in particle accelerators and X-ray units.
- Electrostatic generator (Van de Graaff): a belt carries charge to a dome; V = Q/C_dome; limited current, very stable voltage.

**Exam tip:** Derive the no-load and loaded output of the Cockcroft-Walton circuit - the ripple and drop formulas are standard exam items.

## Generation of high AC voltages
High AC test voltages are produced by transformers and resonant circuits.
- Cascaded transformers: several transformer units with their secondaries in series; the voltage of each unit is added, but the loading and stray capacitance to earth limit the highest usable voltage. The number of stages is limited by cost and short-circuit current.
- Series resonant circuit: a variable reactor in series with the capacitive load forms a resonant circuit driven near its natural frequency. The test object sees a voltage Q times the supply voltage, where Q is the quality factor; the output waveform is nearly sinusoidal and the short-circuit current is naturally limited - the basis of modern resonant test sets.

## Generation of impulse voltages
Impulse voltages simulate lightning and switching surges; standard lightning impulse is 1.2/50 µs.
- Basic impulse generator: capacitor C₁ charged through a resistor and discharged through a sphere gap into a wave-shaping network (damping resistor R₁ and tail resistor R₂) charging the load capacitor C₂.
- Multistage (Marx) generator: capacitors are charged in parallel and, when the gaps spark over, connected in series to multiply the voltage by the number of stages. Output voltage ≈ n·V_charge minus losses.
- Construction: stages mounted on insulated supports, with charging resistors, sphere gaps and wave-shaping elements; an insulating cylinder or frame holds the assembly.
- Triggering: the first gap is triggered (e.g., by a trigatron or a pulse), causing the remaining gaps to spark over in cascade.
- Wavefront and wavetail are controlled by R₁ and R₂; approximate T₁ ≈ 3R₁C₂ and T₂ ≈ 0.7R₂(C₁ + C₂) for typical arrangements.

**Exam tip:** Draw the Marx circuit for n stages and label the charging path versus the discharge path - a common 9-mark question.

## Generation of impulse currents
Impulse currents (e.g., 8/20 µs) test arresters and current-carrying equipment. A capacitor bank discharges through a low-inductance circuit with damping and shaping elements; the waveshape is set by R, L and C of the discharge path, typically an underdamped RLC response.

## Quick self-check
1. What is the no-load output of an n-stage Cockcroft-Walton multiplier? - Approximately 2nV_max.
2. Why is a series resonant test set attractive for capacitive loads? - It produces a high sinusoidal voltage with Q-times amplification and inherently limited short-circuit current.
3. In a Marx generator, how are capacitors connected during charging and discharging? - In parallel during charging and in series during discharge.
