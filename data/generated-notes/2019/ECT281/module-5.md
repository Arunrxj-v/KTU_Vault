# Electronic Circuits (ECT281) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers circuits that generate waveforms or deliver power: multivibrators, power amplifier classes, and operational amplifiers.

## Multivibrators
- **Astable:** free-running square-wave generator (cross-coupled transistors or a 555 timer).
- **Monostable:** one output pulse of a set width per trigger.
- **Bistable:** flip-flop with two stable states (a latch).

The 555 timer implements all three with RC timing: astable frequency f ≈ 1.44/((R1 + 2R2)C); monostable pulse t = 1.1 RC.

## Power amplifiers
Classified by conduction angle:

- **Class A:** conducts 360°; low distortion; efficiency ≤ 25% with a resistive load (50% transformer-coupled).
- **Class B:** conducts 180°; efficiency ≤ 78.5%; crossover distortion.
- **Class AB:** conducts slightly more than 180°; reduces crossover distortion; standard in audio.
- **Class C:** conducts much less than 180°; high efficiency, used with tuned RF loads.

Push-pull circuits use complementary or transformer-coupled pairs. Efficiency η = P_out/P_dc.

**Exam tip:** Compare classes in a table: conduction angle, efficiency, distortion, application.

## Operational amplifiers
Ideal op-amp: infinite gain, infinite input impedance, zero output impedance, infinite bandwidth, zero offset.

- **Inverting amplifier:** A = -R_f/R_in.
- **Non-inverting:** A = 1 + R_f/R_1.
- **Voltage follower:** A = 1.
- **Integrator:** output = -(1/RC)∫v_in dt.
- **Differentiator:** output = -RC dv_in/dt.
- **Comparator:** compares the input with a reference and saturates.

Practical limits: finite gain-bandwidth, slew rate, offset voltage, bias current, and output swing.

## Further op-amp applications
- **Active filters:** the Sallen-Key low-pass uses an op-amp with RC elements for a second-order response.
- **Precision rectifier:** the op-amp removes the diode drop.
- **Instrumentation amplifier:** three op-amps give high input impedance and good common-mode rejection.
- **Oscillator:** the Wien bridge uses a non-inverting op-amp with a lead-lag network.
- **Voltage regulator:** an op-amp compares a reference with a fraction of the output and drives a pass transistor.

Op-amps also implement peak detectors, sample-and-hold circuits, and active rectifiers in instrumentation systems.

## Quick self-check
1. Which audio class has the highest efficiency? - Class B (up to 78.5%).
2. What is the gain of an inverting op-amp with R_f = 10 kΩ and R_in = 2 kΩ? - -5.
3. What does a monostable multivibrator produce? - One output pulse of fixed width per trigger.
