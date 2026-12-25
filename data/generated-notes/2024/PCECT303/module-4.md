# Analog Circuits (PCECT303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the output side of analog systems: power amplifier classes and circuits, followed by linear voltage regulators with their protection schemes. The recurring theme is efficiency versus distortion, and for regulators, regulation versus device stress.

## Power amplifier classes
Power amplifiers are classified by conduction angle. Class A conducts for the full 360°; maximum theoretical efficiency is 50% with a transformer-coupled load (25% for a resistive load without a transformer), with low distortion. Class B conducts for 180°, with a theoretical maximum efficiency of π/4 = 78.5%, but suffers crossover distortion. Class AB conducts between 180° and 360°, using a small bias to remove crossover distortion while keeping good efficiency. Class C conducts for less than 180°, achieving high efficiency only with a tuned load, at high distortion. Class D is a switching amplifier: the output devices are either on or off and PWM encodes the signal, allowing efficiency above 90% at the cost of switching loss and EMI.

**Exam tip:** Distinguish device dissipation from delivered power; efficiency is Pout/PDC, and the class B maximum is 78.5%, not 100%.

## Power amplifier circuits
The transformer-coupled class A amplifier uses the primary impedance reflected from the load to swing above and below the DC point, improving swing and efficiency. Push-pull class B uses NPN and PNP devices conducting on opposite half-cycles; complementary symmetry eliminates the centre-tapped transformer. Class AB adds a bias network (diodes or a VBE multiplier) between the bases. Distortion sources include crossover, harmonic and clipping; negative feedback around the stage reduces them at the price of gain.

**Exam tip:** For a class B stage, PDC = (2/π)VCC Î and Pout = VCC Î/2, so η = π/4 at maximum; device dissipation peaks well below maximum output.

## Linear voltage regulators
A series regulator places a pass transistor between input and load; an error amplifier compares a fraction of the output with a reference and drives the pass device to hold the output constant. A shunt regulator places the regulating element in parallel with the load and sinks excess current. Key specifications are line regulation (ΔVout/ΔVin), load regulation (ΔVout/ΔIL), dropout voltage and ripple rejection.

Short-circuit protection uses current sensing: simple current limiting clamps the pass-device current; foldback protection reduces the current limit as the output voltage falls, so the pass device dissipates much less under a sustained short. Design involves choosing the pass-transistor rating, the reference, the feedback divider ratio Vout = Vref(1 + R1/R2), and compensation for stability.

**Exam tip:** Foldback trades lower short-circuit current for reduced device stress; know its current-voltage locus against simple limiting.

## Quick self-check
1. What is the maximum efficiency of an ideal class B amplifier? 78.5% (π/4).
2. Why is class AB preferred over class B in audio? It removes crossover distortion with a small bias.
3. What does load regulation measure? The change in output voltage for a change in load current.
