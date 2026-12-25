# Electrical Machines & Drives (PCMRT302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the induction motor, the dominant industrial AC machine. It explains how a rotating magnetic field produces torque in three-phase motors, the meaning of slip, torque-slip behaviour and starting methods, and then the principles of single-phase induction motors.

## Three-phase induction motor: construction and operation
- **Stator:** three-phase winding in slots, fed by a three-phase supply.
- **Rotor:** squirrel-cage (bars shorted by end rings) or slip-ring/wound rotor (windings brought out through brushes).
- The stator currents create a **rotating magnetic field** of synchronous speed N_s = 120 f/P (rpm), where f is frequency and P the number of poles.
- The field induces currents in the rotor; the interaction of rotor current and field produces torque, so the rotor accelerates in the field direction.
- The rotor can never reach synchronous speed, because relative motion is needed for induction.

## Slip and torque equation
- **Slip:** s = (N_s - N_r)/N_s, often expressed as a percentage; rotor speed N_r = N_s(1 - s).
- Rotor frequency f_r = s f; rotor EMF and reactance scale with s.
- Torque: T = (3/ω_s) · I₂² R₂/s, or in terms of rotor voltage:
T = [3 E₂² R₂/s] / [ω_s ((R₂/s)² + X₂²)]
- Starting torque (s = 1) is lower than maximum torque because rotor reactance dominates.
- **Maximum torque** occurs at s_m = R₂/X₂ and is independent of R₂, though R₂ sets the speed at which it occurs.

## Torque-slip characteristics
- At s = 0 torque is zero; torque rises to a maximum at s_m, then falls in the high-slip region.
- For small slip (normal operation), T ∝ s (approximately linear); this is the stable operating region.
- Adding rotor resistance (slip-ring motor) shifts s_m towards higher slip, increasing starting torque without changing maximum torque.
- Stable operation requires the load torque to intersect the motor characteristic on its falling side.

**Exam tip:** For numericals, compute s from speeds first, then use the torque ratio T/T_max = 2/(s/s_m + s_m/s).

## Starting methods
- **Direct-on-line (DOL):** simple, but draws a large starting current (5-8 times rated); suitable for small motors.
- **Stator resistance/reactance starter:** reduces voltage and hence starting current and torque.
- **Star-delta starter:** starts in star (phase voltage 1/√3 of delta), reducing starting torque to one third.
- **Autotransformer starter:** taps down voltage with lower losses than a resistor.
- **Rotor resistance starter** (slip-ring): adds external resistance to raise starting torque and limit current.

## Single-phase induction motor: working and double revolving field theory
- A single-phase winding produces a pulsating field, not a rotating one.
- **Double revolving field theory:** the pulsating field is resolved into two equal counter-rotating fields. At standstill their torques cancel, so the motor has no starting torque.
- Once the rotor turns, the forward field produces more torque than the backward field, and the motor accelerates. That is why a starting aid is needed.

## Types of single-phase induction motors
- **Split-phase (resistance-start):** an auxiliary winding with higher resistance and lower reactance gives a phase difference; a centrifugal switch removes it after starting. Moderate starting torque.
- **Capacitor-start:** a capacitor in series with the auxiliary winding creates a larger phase angle, giving high starting torque; the switch removes it after starting.
- **Capacitor-start capacitor-run:** one capacitor for starting and a smaller one left in circuit for running, improving power factor and torque smoothness.

## Quick self-check
1. Define slip. - s = (N_s - N_r)/N_s.
2. Where does maximum torque occur? - At s_m = R₂/X₂.
3. Why do single-phase induction motors need a starting winding? - The pulsating field gives no net starting torque; an auxiliary phase-shifted winding creates a rotating field.
