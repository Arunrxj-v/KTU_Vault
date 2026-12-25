# Special Electric Machines (EET426) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
The switched reluctance motor (SRM) creates torque by the tendency of a magnetic circuit to minimise reluctance. With no magnets or rotor windings it is robust and cheap, but it needs position information and a power converter. This module covers the principle, torque production, converters, control and noise.

## Construction and principle
- Doubly salient structure: salient poles on stator and rotor; only the stator carries windings.
- The rotor has no conductors or magnets.
- Energising a stator phase attracts the nearest rotor poles to alignment, minimising reluctance.
- Phase inductance varies with rotor position: maximum when aligned, minimum when unaligned.
- In an 8/6 SRM there are 8 stator poles (4 phases) and 6 rotor poles.

**Past KTU question:** With necessary diagram explain the principle of operation of 8/6 Switched reluctance motor.

## Reluctance torque
- Ideal instantaneous torque T = ½ i² dL/dθ.
- Torque exists only where inductance changes with position; it is positive when a phase is excited while the rotor moves toward alignment.
- Motoring: excite on rising inductance. Generating: excite on falling inductance.
- Torque ripple arises from discrete phase commutation.

**Past KTU question:** Explain how reluctance torque depends on rotor position.

## Rotor position sensing
- Excitation must be synchronised with rotor position.
- Sensors: optical encoders, Hall sensors, resolvers; sensorless estimation from flux and current is possible.
- Why sensors: to set dwell angles and commutation; misalignment reduces torque and can even produce negative torque.

**Past KTU question:** Why are rotor position sensors used in SRM?

## Power converters
- Requirements: unidirectional phase current, independent phase control, fast demagnetisation, energy recovery and minimum switch count.
- Asymmetric half-bridge: two switches and two diodes per phase - the classic choice.
- Bifilar and shared-switch converters use fewer devices.
- C-dump converter: a dump capacitor stores the energy returned by the phase, and a buck-boost stage recovers it to the supply, allowing fast demagnetisation.

**Past KTU question:** What are the requirements of power converter circuits? Explain any three power converter circuits for switched reluctance motors.

**Past KTU question:** With diagram explain the working of C-dump circuits.

## Control of SRM
- Block diagram: position sensor → speed controller → current/torque controller → commutation logic → converter → SRM.
- Closed-loop speed control uses current chopping or voltage PWM.
- Torque control uses current profiling; average torque control is common.

**Past KTU question:** With block diagram explain the control mechanism of SRM.

## Noise and vibration
- Sources: radial magnetic forces, torque ripple, phase commutation and mechanical resonance.
- Mitigation: pole shaping and skewing, current profiling, two-phase excitation, damping.

**Past KTU question:** Explain the various sources of noise in Switched Reluctance Motors.

## Advantages and applications
- Rugged and simple rotor, fault tolerance, high speed, wide temperature range.
- Applications: appliances, electric vehicles, pumps, aerospace.
- Drawbacks: torque ripple, acoustic noise, converter cost and position sensing.

## Quick self-check
1. Torque expression for the SRM? - T = ½ i² dL/dθ.
2. Step angle of an 8/6 four-phase SRM? - 360/(6×4) = 15°.
3. Why fast demagnetisation? - To end the phase current before inductance starts falling, avoiding negative torque.
