# Special Electric Machines (EET426) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module extends rotating-machine ideas to linear motion and covers special machines used in domestic, industrial and aerospace applications: linear induction and synchronous motors, hysteresis and repulsion motors, and universal/AC series motors.

## Linear induction motor (LIM)
- Construction: a flat stator (primary) with a three-phase winding and a conducting plate or rail as the secondary.
- Principle: the travelling magnetic field induces currents in the secondary; the Lorentz force produces thrust.
- Slip s = (vs − v)/vs, with synchronous speed vs = 2fτ (τ = pole pitch).
- End effect: the finite primary length distorts the flux at entry and exit, reducing thrust - significant at high speed.
- Transverse edge effect: currents across the width and the overhang raise the effective secondary resistance and reduce thrust.

**Past KTU question:** Define end effect in linear induction motor.

**Past KTU question:** Explain the transverse edge effects in Linear Induction Motors.

- Thrust equation: air-gap power Pg = 3I2′²R2′/s, so thrust F = Pg/vs = 3I2′²R2′/(s·vs). With I2′ = E2/√((R2′/s)² + X2²), F = 3E2²(R2′/s) / [vs((R2′/s)² + X2²)].

**Past KTU question:** Derive the thrust equation for Linear Induction motors.

- Goodness factor G = ωLm/R2′ = 2πf·Lm/R2′, the ratio of magnetising reactance to referred secondary resistance. High G means low slip at rated thrust and better efficiency and power factor.

**Past KTU question:** Define goodness factor of LIM with equations.

## Linear synchronous motor
- The mover carries magnets or a field winding; the track stator carries a three-phase winding.
- Synchronous speed vs = 2fτ; thrust is controlled by the current angle.
- Applications: maglev transport, wafer handling, ropeless elevators, amusement rides, electromagnetic launchers and industrial positioning.

**Past KTU question:** List the applications of Linear Synchronous motor.

## Hysteresis motor
- The rotor is a smooth cylinder of hard magnetic material (hysteresis ring) on a non-magnetic core.
- The rotating field magnetises the rotor; hysteresis makes the magnetisation lag the field and produces torque.
- It starts by induction and runs at synchronous speed; it is quiet and smooth.
- Applications: clocks, tape recorders, turntables.

**Past KTU question:** Explain the working principle of Hysteresis motor.

## Repulsion motor
- A single stator winding; the rotor has a commutator and short-circuited brushes, and the rotor field repels the stator field.
- Brush position controls speed and direction; it has high starting torque.

**Past KTU question:** With relevant diagram explain the construction and working of repulsion motor.

## Universal motor and AC series motor
- The universal motor is a small series motor that runs on AC or DC; it is used in drills, mixers and vacuum cleaners.

**Past KTU question:** With neat diagram explain the construction and working of universal motors.

- AC series motor modifications: laminate the field and yoke, add a compensating winding to reduce armature reaction, keep the flux low, and use higher-resistance brushes.

**Past KTU question:** What are the modifications of DC series motor for AC operation?

- Equivalent circuit: V = E + I(Ra + Rf) + jI(Xa + Xf). In the phasor diagram the current I sets the flux, the back EMF E lags the flux by 90°, and V is the phasor sum of E and the impedance drops.

**Past KTU question:** Draw the equivalent circuit and the phasor diagram of AC Series motor.

## Quick self-check
1. Synchronous speed of a LIM? - vs = 2fτ, where τ is the pole pitch.
2. What is end effect? - Thrust loss from the finite primary length distorting the air-gap field at entry and exit.
3. Goodness factor definition? - G = ωLm/R2′, the magnetising reactance over the referred secondary resistance.
