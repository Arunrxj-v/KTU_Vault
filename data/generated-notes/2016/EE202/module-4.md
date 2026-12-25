# Synchronous & Induction Machines (EE202) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers braking and speed control of 3-phase induction motors, induction generators, the shape of the torque-slip curve across motoring, braking, and generation, and single-phase induction motors with double-revolving-field theory and their common types.

## Braking of induction motors (concepts)
- Plugging: interchange two supply phases while running; the slip becomes greater than 1 (roughly 2 − s), giving braking torque; the supply is removed at zero speed to prevent reversal.
- Dynamic braking: disconnect AC and feed DC to the stator, producing a stationary field; the spinning rotor induces currents and brakes. Alternatively, capacitor self-excitation braking.
- Regenerative braking: if the rotor runs above synchronous speed (e.g., crane lowering an overhauling load), slip is negative and the machine returns power to the supply.

**Exam tip:** Torque-slip curve regions: s between 0 and 1 motoring; s > 1 braking (plugging); s < 0 generation (regeneration).

## Speed control
- Stator voltage control: torque ∝ V², so reducing voltage reduces torque; narrow range, losses in the external controller; used for fan loads.
- V/f control: keep V/f constant to hold flux constant while varying frequency, giving wide-range speed control (as in inverters); below base speed constant torque, above it constant power (field weakening).
- Rotor resistance control: for wound-rotor machines, increasing rotor resistance increases slip for the same torque, so speed falls; simple but low efficiency due to rotor copper loss.

## Induction generator
- Line-excited: the machine is driven above synchronous speed while connected to the supply; it returns real power but absorbs lagging reactive power (needs the supply or capacitors for excitation).
- Self-excited: a capacitor bank supplies magnetising VARs, and residual magnetism builds voltage; frequency and voltage depend on speed, capacitance, and load. Used in wind and micro-hydro.

Principle: driven above N_s, slip is negative, the torque is in the opposite direction to speed, and power flows from rotor to stator to the grid.

## Single-phase induction motors
A single-phase winding produces a pulsating field, which is decomposed by the double-revolving-field theory into two equal counter-rotating fields. At standstill the forward and backward torques cancel, so the motor has no starting torque.

Equivalent circuit: forward and backward branches each with R_2'/2s and R_2'/(2(2−s)) terms; torque-slip characteristic shows a dip at standstill and net torque only once the rotor moves.

Types:
- Split-phase: auxiliary winding with higher resistance/lower reactance creates a phase difference; moderate starting torque; e.g., fans, small pumps.
- Capacitor-start, induction-run: capacitor in the auxiliary winding during starting gives high starting torque; used in compressors.
- Permanent capacitor (capacitor-run): capacitor stays in circuit, improving running power factor and torque smoothness; quiet operation.
Applications: household fans, refrigerators, washing machines, pumps, blowers.

**Exam tip:** If asked why a single-phase induction motor doesn't self-start, use the double-revolving-field explanation: equal and opposite torques at s = 1.

## Quick self-check
1. What is plugging? Reversing two stator phases so the rotor slips against the field, producing braking torque.
2. Why keep V/f constant in inverter control? To maintain constant air-gap flux and hence torque capability.
3. Why does a single-phase induction motor have no starting torque? The two counter-rotating fields produce equal and opposite torques at standstill.
