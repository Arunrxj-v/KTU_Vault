# Ee 100 Basics Of Electrical Engineering (EE100) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers single-phase AC motors used in domestic appliances and small drives: construction and principle of the single-phase induction motor, and starting methods - split phase and capacitor start. Because a single-phase supply produces a pulsating (not rotating) field, motors need auxiliary means to start, which is the central engineering idea of this module.

## Single-phase induction motor
A single-phase induction motor has a stator with one main winding and a squirrel-cage rotor.

- Problem: a single-phase winding produces a pulsating field, which can be resolved into two counter-rotating fields of half magnitude - so starting torque is zero (the rotor sits at standstill).
- Once rotating, the torque is non-zero: torque-speed characteristic shows the motor runs in either direction depending on the starting push.
- Double-revolving field theory explains this behaviour; slip relative to the forward field `s`, to the backward field `2 - s`.
- Construction: stator with main (and auxiliary) winding, laminated core, cage rotor.
- Applications: fans, pumps, washing machines, grinders - wherever only single-phase supply is available.

**Exam tip:** State clearly that a single-phase induction motor is not self-starting, and explain why via the double-revolving field theory - a very frequent question.

## Starting methods: split phase and capacitor start
Auxiliary windings create a phase difference so a rotating field appears at start.

- Split-phase motor: an auxiliary winding with high resistance/low reactance is placed in parallel with the main winding; its current leads the main current by ~25-30°, producing a small starting torque. A centrifugal switch disconnects the auxiliary winding near rated speed.
- Capacitor-start motor: a capacitor in series with the auxiliary winding gives ~80-90° phase shift, resulting in much higher starting torque - used for compressors, pumps.
- Capacitor-run and capacitor-start-capacitor-run variants improve running power factor and torque.
- Direction reversal: interchange the connections of either winding.

**Exam tip:** Compare split-phase vs capacitor-start on phase angle and starting torque - and mention the centrifugal switch, which examiners look for.

## Quick self-check
1. Why is a single-phase induction motor not self-starting? - Its pulsating field gives zero net starting torque (two equal counter-rotating fields).
2. What is the role of the centrifugal switch? - It disconnects the auxiliary winding once the motor reaches about 70-80% of rated speed.
3. Which starting method gives the higher starting torque? - Capacitor start, because the phase difference approaches 90°.
