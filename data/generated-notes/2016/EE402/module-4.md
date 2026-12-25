# SPECIAL ELECTRICAL MACHINES (EE402) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 extends machine concepts in two directions: linear electric machines, which produce straight-line motion, and single-phase special machines, small AC motors used in domestic and light industrial appliances.

## Linear electric machines
**Linear motors - different types:** linear reluctance (LSRM), linear synchronous (LSM), linear induction (LIM) and linear DC machines. They are essentially rotary machines "unrolled", producing thrust instead of torque.

- **Linear reluctance motor:** doubly salient, no magnets or rotor winding, robust; thrust from `½ i² dL/dx`; used in conveyors and positioning.
- **Linear synchronous motor:** three-phase primary and permanent-magnet or wound secondary; high thrust and precision, used in maglev and machine tools.
- **Comparison:** LSM gives high efficiency and speed (maglev) but needs a permanent magnet track; LIM is simpler and cheaper but has lower efficiency; LSRM is rugged and fault tolerant but has thrust ripple.

## Linear Induction Motor (LIM)
**Construction:** a three-phase primary winding in laminated slots (the "stator") and a secondary that is a conducting sheet or a rail (solid steel with an aluminium or copper cap). The field travels linearly at synchronous speed `v_s = 2 f τ`, where τ is pole pitch.

**Thrust equation:** from the air-gap power, `F = P_ag / v_s = (3 I_2'² R_2'/s) / v_s`, analogous to torque in a rotary induction motor. Slip is `s = (v_s − v)/v_s`.

**Transverse edge and end effects:**

- *Transverse edge effect:* currents in the secondary extend beyond the primary width, increasing effective resistance and reducing thrust.
- *End effect:* the finite length of the primary makes the field asymmetric at entry and exit, producing braking flux and extra losses, especially at high speed.

**Equivalent circuit:** similar to the rotary induction motor - stator resistance and leakage reactance in series with the magnetising branch and the referred secondary resistance `R_2'/s` - with thrust computed from air-gap power.

**Thrust-speed characteristics:** maximum thrust near zero speed, falling as speed approaches synchronous speed; like the torque-slip curve of an induction motor.

**Applications:** sliding doors, conveyors, material handling, maglev launch, pumping of liquid metals.

## Single-phase special electrical machines
- **AC series motor:** a series commutator motor adapted to AC by fully laminated magnetic circuits, a compensating winding to reduce armature reaction and improved brush material. Principle: torque from the interaction of armature and field currents, both reversing together, so torque is always in the same direction. Used in small traction and power tools.
- **Repulsion motor:** single-phase stator with a rotor carrying a commutator and short-circuited brushes set at a brush axis. The induced rotor current produces a field that repels the stator field, giving torque. Brush shift controls speed and direction. Used in older compressors and pumps.
- **Hysteresis motor:** rotor made of a hard magnetic material with a broad hysteresis loop; hysteresis loss in the rotor produces torque and the rotor pulls into synchronism. Very quiet and smooth, used in clocks, timers, tape recorders and instruments.
- **Universal motor:** a series motor that runs on AC or DC, with high speed for its size, high starting torque and compact construction. Used in mixers, vacuum cleaners, drills, sewing machines and grinders.

## Quick self-check
1. *What is the synchronous speed of a LIM?* `v_s = 2 f τ`, where τ is the pole pitch.
2. *What causes the end effect in a LIM?* The finite primary length makes the travelling field asymmetric at entry and exit, giving braking flux and losses.
3. *Why is a hysteresis motor quiet?* Torque comes from hysteresis loss in a smoothly rotating rotor without teeth or windings, so there are no slots or commutation to create vibration.
