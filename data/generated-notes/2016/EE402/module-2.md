# SPECIAL ELECTRICAL MACHINES (EE402) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 covers two reluctance machines: the synchronous reluctance motor (SynRM), a smooth, robust AC machine, and the switched reluctance motor (SRM), a doubly salient machine with a very simple rotor but a demanding converter and control.

## Synchronous Reluctance Motor (SynRM)
**Constructional details:** the stator is a conventional polyphase AC stator. The rotor is salient with no field winding and no magnets; flux barriers (often axial laminations) make the direct-axis inductance L_d much larger than the quadrature-axis inductance L_q. Rotor losses are low because there are no rotor currents in steady state.

**Principle of operation:** the rotor aligns with the minimum-reluctance path of the rotating stator field and runs at synchronous speed. Torque is produced by reluctance variation, not by rotor excitation.

**Phasor diagram:** for the d-q model, `V = E + I(R + jX_d)` on the d-axis and `V = E + I(R + jX_q)` on the q-axis, with E the speed voltage. At unity power factor the current has both d- and q-axis components.

**Torque equation:**

`T = (3/2)(P/2)(L_d − L_q) i_d i_q`

where P is the number of poles, i_d and i_q the axis currents. Torque is proportional to the saliency ratio `L_d/L_q`, so high-ratio designs are pursued.

**Applications:** pumps, fans, compressors, machine tools and variable-speed drives where efficiency and robustness matter.

## Switched Reluctance Motor (SRM)
**Constructional details:** doubly salient structure - salient poles on both stator and rotor, with concentrated windings on stator poles and no windings or magnets on the rotor. It is simple, rugged and can run hot at high speed.

**Principle of operation:** a phase is energised when the rotor pole approaches alignment, producing reluctance torque that pulls the rotor to the aligned position; phases are switched in sequence using rotor position. Torque is produced only while inductance is changing.

**Torque equation:**

`T = ½ i² dL/dθ`

so torque depends on the square of current and on the inductance slope with respect to position; one phase is energised at a time or in overlap.

**Characteristics:** high starting torque, wide constant-power speed range, inherently fault tolerant, but torque ripple and acoustic noise. Torque-speed characteristics show constant torque below base speed (current-limited) and constant power above it.

**Power converter circuits:** asymmetric half-bridge (two switches and two diodes per phase), Miller converter, split-bridge/split-capacitor and shared-switch topologies.

**Control of SRM:** current chopping (hysteresis) at low speed, angle control (turn-on/turn-off angles) and PWM at high speed; speed and current loops; sensorless options.

**Rotor position sensors:** encoders, Hall sensors, resolvers and sensorless estimation from flux/current.

**Torque pulsations and noise:** sources include the switching nature of torque production, radial magnetic forces and magnetostriction. Mitigation: skewing, pole shaping, current profiling, improved control and mechanical damping.

**Applications:** domestic appliances, electric vehicles, pumps, compressors, aerospace and starter-generators.

## Quick self-check
1. *What produces torque in a SynRM?* Rotor saliency: torque is proportional to `(L_d − L_q) i_d i_q`.
2. *Why is the SRM rotor so robust?* It has no windings or magnets, only salient steel poles.
3. *How is SRM torque controlled at low speed?* By chopping phase current to a reference value (hysteresis control) at the appropriate rotor position.
