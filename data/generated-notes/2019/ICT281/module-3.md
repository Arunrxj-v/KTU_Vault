# Introduction To Sensors And Transducers (ICT281) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module moves from parameter-changing sensors to inductive, self-generating and electromagnetic devices. It explains how displacement, force, temperature, light and magnetic fields are converted directly into electrical signals, and how each device's output is modelled.

## Inductive sensors and LVDTs

Inductive sensors rely on a changing magnetic circuit. In a **variable reluctance** sensor, a moving core changes coil inductance; in an **eddy-current** proximity sensor, a conducting target changes losses in an oscillator circuit.

The **Linear Variable Differential Transformer (LVDT)** has one primary and two secondary windings with a movable core:

V_out = V_s1 - V_s2 = k · x

Key points:
- Output is an AC amplitude proportional to displacement, with phase indicating direction.
- Advantages: frictionless, high resolution, robust; needs demodulation (phase-sensitive detector).
- Used for valve position, machine-tool feedback and pressure transducers.

**Exam tip:** Draw the LVDT with three windings and explain null position (V_out = 0 at the centre).

## Piezoelectric sensors

Certain crystals (quartz, PZT) generate charge when stressed:

q = d · F  (d = piezoelectric charge constant, C/N)

Key points:
- Self-generating, high-frequency response, but cannot measure true static values (charge leaks away).
- Conditioning uses a charge amplifier with a very high input impedance.
- Applications: accelerometers, force hammers, ultrasonic transducers, vibration monitoring.

**Exam tip:** Mention the equivalent circuit (charge source in parallel with capacitance and leakage resistance) and why a charge amplifier is needed.

## Thermocouples and thermoelectric effects

Two dissimilar metals joined at two junctions produce an EMF proportional to the temperature difference (Seebeck effect):

E ≈ S · (T_hot - T_cold)

Key points:
- S is the Seebeck coefficient (µV/°C); the cold junction must be compensated (ice bath or electronic reference).
- Types K, J, T and E differ in range, sensitivity and environment.
- Rugged, cheap, wide range; low output, needs cold-junction compensation and amplification.
- Peltier (current-driven heating) and Thomson effects are the related thermoelectric phenomena.

**Exam tip:** State the three thermoelectric effects and explain why the reference junction temperature matters.

## Photoelectric and Hall-effect sensors

- **Photoelectric:** LDR (resistance falls with light), photodiode (current source), phototransistor. Applications: counters, smoke detectors, optical encoders. Photodiodes are often used in photovoltaic or reverse-bias mode.
- **Hall effect:** a current-carrying semiconductor in a magnetic field develops a transverse voltage:

V_H = K_H · I · B

  Used for position, speed (gear-tooth) and current sensing. It is a self-generating magnetic sensor.

**Exam tip:** The Hall voltage formula and its use in a brushless DC motor or clamp meter is a frequent question.

## Quick self-check

1. Why can a piezoelectric sensor not measure static force? - Charge leaks through the finite input resistance, so only dynamic forces survive.
2. What is the Seebeck effect? - Generation of an EMF in a loop of two dissimilar conductors with junctions at different temperatures.
3. Write the Hall voltage expression. - V_H = K_H·I·B.
