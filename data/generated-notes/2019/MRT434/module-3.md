# Special Electrical Machines And Application (MRT434) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module studies brushless DC (BLDC) and permanent-magnet synchronous motors (PMSM), the workhorses of modern high-efficiency drives. It covers construction, principles, commutation, control methods, torque production and applications.

## Permanent magnet materials
Rare-earth magnets (NdFeB, SmCo) give high energy density; ferrite magnets are cheaper and weaker. Demagnetization temperature and field limits must be respected. Magnet placement can be surface-mounted (SPM), inset or buried (interior, IPM).

Key points:
- IPM rotors exploit reluctance torque in addition to magnet torque.
- Magnet temperature affects the back-emf constant.

## BLDC motor
A BLDC motor has a trapezoidal back-emf and is commutated in six steps using rotor position (Hall sensors or sensorless estimation).

Torque: T = k * I, with two phases conducting at a time.

Key points:
- Simple, low-cost inverter control (six-step).
- Torque ripple exists at commutation instants.
- Widely used in fans, pumps, appliances and drones.

**Exam tip:** draw the six-step commutation table for Hall states.

## PMSM motor
A PMSM has sinusoidal back-emf and is controlled with field-oriented control (FOC) using Park and Clarke transformations.

- Clarke: i(alpha), i(beta) from three-phase currents.
- Park: i(d), i(q) in the rotor frame.
- Torque: T = 1.5 * p * (psi(f)*i(q) + (L(d)-L(q))*i(d)*i(q)).

Key points:
- Surface-mount PMSM: L(d) = L(q), torque is proportional to i(q).
- Interior PMSM: reluctance torque allows i(d) < 0 for extra torque.
- Field weakening extends speed above base speed by applying negative i(d).

## Control of PM machines
- **Six-step (BLDC):** Hall-based, simple.
- **FOC (PMSM):** smooth torque, accurate speed and position control.
- **Direct torque control (DTC):** hysteresis control of flux and torque.
- **Sensorless control:** estimates rotor angle from back-emf or saliency at low speed.

Key points:
- FOC requires rotor position; at standstill this comes from an encoder or high-frequency injection.
- Dead-time compensation improves low-speed performance.
- Maximum torque per ampere (MTPA) optimizes i(d), i(q).

## Losses and efficiency
Loss components: copper (I^2R), iron (hysteresis and eddy), magnet eddy, mechanical and stray. Efficiency is high because there is no rotor excitation loss and no brushes.

Key points:
- Iron losses rise with speed; copper losses with torque.
- Temperature rise limits continuous torque.

## Applications
Electric vehicles and traction, CNC spindles, servo axes, HVAC fans and compressors, household appliances, robotics, aerospace actuators and renewable energy generation.

**Exam tip:** compare BLDC and PMSM in a table: back-emf shape, sensor type, control scheme, torque ripple.

## Quick self-check
1. What is the difference between BLDC and PMSM? Answer: trapezoidal versus sinusoidal back-emf and six-step versus FOC control.
2. Write the torque expression for a PMSM. Answer: T = 1.5p(psi(f)i(q) + (L(d)-L(q))i(d)i(q)).
3. What does field weakening do? Answer: applies negative i(d) to extend speed above base speed.
