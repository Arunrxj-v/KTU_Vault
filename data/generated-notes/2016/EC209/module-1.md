# Analog Electronics(Mc) (EC209) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the semiconductor diode and the circuits built from it: clippers, clampers, rectifiers and Zener regulators. It moves from the PN junction and its V-I characteristics through the piecewise linear model to practical wave-shaping and power-supply circuits. These circuits are the entry point for the rest of analog electronics.

## The PN junction and V-I characteristics
Definition: A diode is a two-terminal device formed by a PN junction that conducts mainly in one direction.
- Forward bias: current rises exponentially above the barrier, about 0.7 V for silicon and 0.3 V for germanium.
- Reverse bias: only leakage current flows until breakdown.
- A Zener diode is heavily doped and operates safely in reverse breakdown, where the voltage is nearly constant.
- The ideal model treats a diode as a short when on and an open when off; the practical model adds a 0.7 V drop.
**Past KTU question:** Draw V-I characteristics of a Zener diode and explain; how can a Zener diode be used as a voltage regulator?

## Piecewise linear model
Definition: An approximation of the diode characteristic by straight-line segments.
- Reverse region below breakdown is modelled as open circuit or high resistance.
- Forward region above threshold is modelled as a battery V-gamma in series with a resistance rf.
- A breakdown segment with battery Vz and resistance rz supports Zener analysis.
- It is more accurate than the ideal model while keeping hand analysis tractable.
**Past KTU question:** Elucidate the piecewise linear model of a diode.

## Clippers and clampers
Definition: Wave-shaping circuits that remove or shift parts of a waveform.
- A positive clipper removes the positive half-cycle; a negative clipper removes the negative half.
- Biased clippers set an arbitrary threshold with a DC source in series with the diode.
- A two-level (double-diode) clipper clips both peaks at chosen levels, useful for protection.
- A clamper adds a DC level using a diode, capacitor and resistor, shifting the whole waveform without changing its shape.
- The capacitor charges to the peak on one half-cycle and then acts as a battery.
**Past KTU question:** Write a short note on positive clipper; explain the working of two-level clipper with a suitable diagram.

## Rectifiers and efficiency
Definition: Rectifiers convert AC to DC, usually with diodes.
- Half-wave: one diode conducts for half a cycle; ripple frequency equals the input frequency.
- Full-wave: centre-tap uses two diodes; the bridge uses four and needs no centre tap.
- Maximum efficiency: half-wave eta = 40.6%, full-wave 81.2%.
- Half-wave derivation: Pdc = Idc^2 RL with Idc = Im/pi; Pac = Irms^2 RL with Irms = Im/2; hence eta = 4/pi^2 = 0.406.
- A filter capacitor reduces ripple and raises the DC output.
**Past KTU question:** Derive rectifier efficiency of half wave rectifier.

## Zener voltage regulator
Definition: A shunt regulator that holds a constant output at the Zener breakdown voltage.
- A series resistor RS limits current; the load is in parallel with the Zener.
- Design: RS = (Vin - Vz) / (Iz + IL), choosing Iz above the knee current.
- Line regulation concerns input variation at fixed load; load regulation concerns load variation at fixed input.
- Efficiency is poor when Vin - Vz is large, but the circuit is simple and robust.

## Quick self-check
1. What is the main difference between a clipper and a clamper?
   Answer: A clipper removes part of the waveform; a clamper shifts the whole waveform to a new DC level.
2. Why is the half-wave rectifier less efficient than the bridge?
   Answer: It uses only half the input cycle, so the ripple content is much higher.
3. In which region must a Zener operate to regulate?
   Answer: Reverse breakdown, beyond the knee current.
