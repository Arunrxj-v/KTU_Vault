# Electrical Technology (EE209) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers DC machines: the generator that converts mechanical energy into DC electrical energy and the motor that does the reverse. The emphasis is on emf and torque equations, characteristics and the power-flow picture that links input, losses and output.

## DC generator: emf equation and characteristics

A DC generator has a field winding and an armature winding rotating in a magnetic field; the commutator produces direct current at the terminals.

- Generated emf: E_g = (PΦNZ)/(60A), where P = poles, Φ = flux per pole, N = speed in rpm, Z = armature conductors, A = parallel paths.
- No-load (open-circuit) characteristic: E_g rises with field current and saturates because of magnetic saturation.
- Load (external) characteristic: terminal voltage falls with load current because of armature reaction and the I_a R_a drop.

**Past KTU question:** Draw and explain the no-load and load characteristics of a DC shunt generator.

**Exam tip:** For a shunt generator the field is connected across the armature terminals, so the field current itself depends on terminal voltage - this explains the dropping characteristic.

## DC motor: principle and torque

When a current-carrying conductor lies in a magnetic field, it experiences a force F = BIl; the resulting torque turns the armature.

- Back emf: E_b = (PΦNZ)/(60A) = V - I_a R_a.
- Torque: T = (PΦI_a Z)/(2πA) N·m, so T ∝ ΦI_a.
- The motor draws armature current I_a = (V - E_b)/R_a, which is why starting currents are huge and starters are needed.

**Past KTU question:** Explain the principle of operation of a DC motor.

## Power flow diagram and power stages

The power-flow diagram traces conversion from electrical input to mechanical output:

- Input: P_in = V·I_L (motor). Field copper loss: I_f²R_f. Armature copper loss: I_a²R_a.
- Developed mechanical power: P_m = E_b I_a.
- Subtract friction, windage and iron losses to get the shaft output P_out.
- Efficiency η = P_out / P_in.

For a generator the arrows reverse: mechanical input → developed power E_g I_a → electrical output after copper losses.

**Past KTU question:** Draw and explain the power flow diagram of a DC motor.

**Exam tip:** Write the losses in the order they appear: copper first, then core and mechanical - examiners look for that sequence.

## Speed control and starter

- Flux control: reduce field current to raise speed (constant-power type).
- Armature-voltage control: vary V across the armature (constant-torque type).
- Armature-resistance control: add resistance in series with the armature - simple but lossy.
- A three-point starter limits starting current until the motor builds up back emf.

## Quick self-check

1. What is back emf at standstill? - Zero, so I_a = V/R_a is very large.
2. Write the torque equation. - T = PΦI_aZ/(2πA).
3. Why does a shunt generator's terminal voltage fall on load? - Armature reaction plus I_aR_a drop.
