# Ee 100 Basics Of Electrical Engineering (EE100) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces electric machines: DC generators and motors (construction, working, back EMF, motor types and applications), transformers (construction, EMF equation, losses and efficiency), and three-phase induction motors (squirrel-cage vs slip-ring, synchronous speed, slip). These are the workhorses that convert between electrical and mechanical energy.

## DC machines
A DC machine can act as a generator (mechanical → electrical) or motor (electrical → mechanical).

- Construction: field poles with windings, armature (rotating), commutator and brushes.
- Generator principle: rotating armature conductors in the field induce EMF; commutator gives unidirectional output.
- Motor principle: current-carrying conductor in a magnetic field experiences force `F = BIl`; back EMF `Eb = V - IaRa` opposes the supply (a natural speed control).
- EMF equation: `E = PΦNZ/(60A)` (P poles, Φ flux, N speed rpm, Z conductors, A parallel paths).
- Types by field connection: shunt, series, compound (short/long). Shunt: nearly constant speed; series: high starting torque; compound: combines both.
- Applications: shunt - lathe tools, fans; series - cranes, traction; compound - lifts.
- Voltage relations: `V = Eb + IaRa` (motor), `Eb = V - IaRa` (generator sign conventions apply).

**Exam tip:** Draw the motor/generator diagram, write the back-EMF relation, and practise the basic `P = Eb·Ia` numerical.

## Transformers
A transformer transfers AC power between two windings via mutual induction.

- Construction: laminated core (reduce eddy currents) with primary and secondary windings; core type and shell type; single-phase and three-phase.
- Working: alternating flux links both windings; `V1/V2 = N1/N2 = I2/I1` (ideal).
- EMF equation: `E = 4.44 f N Φm` (f frequency, Φm maximum flux, N turns).
- Losses: copper loss (I²R, varies with load²), core/iron loss (hysteresis + eddy, roughly constant).
- Efficiency: `η = output/(output + losses)`; maximum when copper loss = iron loss.
- Why transformers are rated in kVA: both voltage and current matter; losses depend on load.

**Exam tip:** Derive or apply `E = 4.44 f N Φm` and compute efficiency at full load - both standard questions.

## Three-phase induction motor
Most industrial motors are induction (asynchronous) machines.

- Principle: the rotating field from the three-phase stator induces currents in the rotor; the rotor current interacts with the field to produce torque - no electrical connection to the rotor needed (squirrel-cage) or slip rings with rotor resistance (slip-ring/wound rotor).
- Synchronous speed: `Ns = 120 f / P` (rpm).
- Slip: `s = (Ns - Nr)/Ns`; rotor speed `Nr = Ns(1 - s)`; at standstill s = 1, near synchronous s is small (2-5%).
- Rotor frequency: `fr = s·f`.
- Squirrel-cage: simple, rugged, cheap, fixed characteristics. Slip-ring: external rotor resistance gives high starting torque and speed control, but more maintenance.

**Exam tip:** Compute Ns and slip from a simple data set (e.g. 4 poles, 50 Hz, 1440 rpm → Ns = 1500, s = 4%) - very common numerical.

## Quick self-check
1. What is back EMF? - The EMF induced in a motor armature that opposes the applied voltage, proportional to speed.
2. State the transformer EMF equation. - `E = 4.44 f N Φm`.
3. Synchronous speed of a 6-pole, 50 Hz induction motor? - `120 × 50 / 6 = 1000 rpm`.
