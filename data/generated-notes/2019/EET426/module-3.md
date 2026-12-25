# Special Electric Machines (EET426) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers machines where the rotor field comes from permanent magnets or rotor saliency: brushless DC motors, permanent magnet synchronous motors and synchronous reluctance motors. It also extends the reluctance idea to linear machines.

## Brushless DC motors
- Construction: three-phase stator winding, rotor with permanent magnets (surface-mounted or interior), Hall sensors or sensorless position detection, and an inverter acting as electronic commutator.
- Principle: the inverter energises the phase pair appropriate to rotor position, creating a rotating field that the magnets follow. There is no brush or commutator.
- Back EMF is trapezoidal; six-step commutation conducts two phases at a time.
- Advantages: high efficiency, long life, no brush maintenance. Drawbacks: needs an inverter and position information.

**Past KTU question:** Explain the principle of operation of BLDC motor.

**Past KTU question:** What are the different types of permanent magnets used in BLDC motors? - Ferrite (ceramic), Alnico, samarium-cobalt (SmCo) and neodymium-iron-boron (NdFeB). NdFeB is strongest but temperature-sensitive; SmCo tolerates higher temperatures.

## Permanent magnet synchronous motor (PMSM)
- Three-phase stator, permanent-magnet rotor, sinusoidal back EMF.
- Driven by vector (field-oriented) control in d-q axes; for a surface PM rotor torque depends on q-axis current.
- Compared with BLDC: smoother torque and quieter operation, but needs a resolver or encoder and a more complex controller.
- Applications: electric vehicles, servo drives, compressors.

**Past KTU question:** Explain the working of Permanent Magnet Synchronous Motor.

## PM DC motors
- Permanent magnets replace the field winding; the armature is mechanically commutated.
- Advantages: compact, efficient, no field supply, simple speed control by armature voltage.
- Applications: small appliances, toys, automotive actuators, power tools, computer peripherals.

**Past KTU question:** List the applications of permanent magnet DC motors.

## Synchronous reluctance motor (SynRM)
- Construction: a rotor with flux barriers (axially laminated or multi-barrier) and no magnets or windings; Ld > Lq.
- Working: the stator field magnetises the rotor along the low-reluctance d-axis; torque comes from the tendency to align with the field.
- Torque in d-q terms: T = (3/2)(P/2)(Ld − Lq)·id·iq, with P the pole count.
- Derivation outline: ψd = Ld·id, ψq = Lq·iq; Te = (3/2)(P/2)(ψd·iq − ψq·id); substitute to obtain the result.
- Torque-speed characteristic: torque follows T ∝ sin 2δ up to the pull-out torque at δ = 45°, beyond which synchronism is lost.

**Past KTU question:** With a neat diagram explain the torque-speed characteristics of a synchronous motor. (The source question text is truncated after "Synchronous".)
- Advantages: no magnets, no rotor copper loss, high efficiency, rugged; needs an inverter and vector control.

**Past KTU question:** Explain the construction and working of Synchronous Reluctance motors.

**Past KTU question:** Derive the torque equation of synchronous reluctance motor.

## Linear reluctance motor
- Construction: a flat laminated stator with a three-phase or switched winding and a toothed iron mover; the mover aligns with the excited stator teeth.
- Produces thrust rather than torque; used for transport and reciprocating drives.

**Past KTU question:** With diagram explain the construction of linear reluctance motor.

## Quick self-check
1. BLDC versus PMSM? - Trapezoidal back EMF with six-step commutation versus sinusoidal EMF with vector control.
2. What does SynRM torque depend on? - The inductance difference (Ld − Lq) and the product id·iq.
3. Common BLDC magnet materials? - Ferrite, Alnico, SmCo and NdFeB.
