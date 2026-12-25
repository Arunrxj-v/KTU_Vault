# SPECIAL ELECTRICAL MACHINES (EE402) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 deals with permanent-magnet AC machines: the PM brushless DC motor (BLDC), driven by six-step commutation, and the permanent-magnet synchronous motor (PMSM), driven by sinusoidal vector control. Magnet materials and demagnetisation are common to both.

## Permanent magnets
Common materials: **ferrite** (cheap, low energy product), **alnico** (high remanence, low coercivity), **SmCo** (good high-temperature performance), and **NdFeB** (highest energy product, but more temperature-sensitive). Key parameters are remanence B_r, coercivity H_c and maximum energy product (BH)max.

**Demagnetization characteristics:** the second quadrant of the B-H loop shows operating points. If the applied field pushes the magnet past the knee, it demagnetises irreversibly. High temperature and high armature current weaken the magnet, so current must be limited at high temperature.

**Arrangement of magnets:** surface-mounted (magnets on the rotor surface), inset, and interior/buried (flux barriers, used for IPM). **Magnetisation** can be axial (through the stack) or parallel (across the width), which shapes the flux distribution.

## PM Brushless DC Motor (BLDC)
**Constructional details:** a three-phase stator with concentrated windings, a permanent-magnet rotor, and rotor position sensors (often three Hall sensors). The back EMF is approximately trapezoidal.

**Principle of operation:** position feedback selects the phase pair to energise, so the stator field stays about 90° ahead of the rotor field. Each phase conducts for 120° electrical; the inverter performs electronic commutation in place of brushes and a commutator.

**Control:** six-step commutation, PWM for voltage/speed control, current limiting, and sensorless operation by detecting back-EMF zero crossings.

**Applications:** fans, pumps, drones, electric vehicles, computer drives, appliances and power tools.

## Permanent Magnet Synchronous Motor (PMSM)
**Construction:** three-phase stator with (usually sinusoidal) distributed windings and a PM rotor, either surface-mounted (SPM) or interior (IPM). It runs at synchronous speed `n_s = 120 f / P`.

**Principle of operation:** the rotor field locks with the rotating stator field; the sinusoidal back EMF gives smooth torque. Torque is `T = (3/2)(P/2)[λ_m i_q + (L_d − L_q) i_d i_q]`, where λ_m is the magnet flux linkage.

**Control:**

- **Vector control (field oriented control):** transform currents to d-q axes, control i_d and i_q; `i_d = 0` maximises torque per ampere for SPM while MTPA is used for IPM.
- **Self-control:** the inverter switching is synchronised with rotor position so the machine behaves like a DC machine with a commutator replaced by electronics.
- **Sensor-less control:** estimate rotor position from back EMF observers, flux estimators or high-frequency injection (IPM).

**Applications:** servo drives, machine tools, robotics, compressors, electric vehicles and marine propulsion.

**Comparison with BLDC:** BLDC has concentrated windings, trapezoidal EMF and six-step current, with modest torque ripple; PMSM has sinusoidal EMF and currents, smoother torque and better efficiency but requires rotor position information and more complex control.

## Quick self-check
1. *Why can a magnet be permanently demagnetised?* If the operating point passes the knee of the demagnetisation curve, e.g. at high current or high temperature.
2. *How does a BLDC motor commutate without brushes?* Hall sensors (or back EMF) tell the inverter which phase pair to energise.
3. *Give one advantage of PMSM over BLDC.* Smoother torque and lower ripple because of sinusoidal currents and EMF.
