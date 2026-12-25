# Electrical Machines & Drives (MRT201) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers three-phase and single-phase induction motors: construction, the rotating magnetic field, slip, torque equation, torque-slip characteristics, starting methods, double-revolving-field theory and the split-phase/capacitor types.

## Three-phase induction motor: construction
- **Stator:** three-phase distributed winding in slots, producing the rotating magnetic field.
- **Rotor:** squirrel cage (bars shorted by end rings) or wound rotor (slip rings and brushes).
- The air gap is small for good flux linkage; the cage rotor has no electrical connection to the supply.

## Operation and rotating magnetic field
Three-phase currents 120° apart create a rotating flux at synchronous speed Ns = 120f/P (rpm). The flux cuts the rotor conductors, inducing EMF and rotor currents; their interaction with the field produces torque in the direction of the field. The rotor cannot reach Ns, otherwise there would be no relative motion.

## Slip and torque equation
Slip s = (Ns - N)/Ns; rotor frequency fr = s·f; rotor speed N = Ns(1 - s).

Torque: T = (k·s·E2²·R2)/(R2² + (s·X2)²), maximum when R2 = s·X2. Starting torque is small; maximum torque occurs at the pull-out slip s = R2/X2.

**Tiny example:** Ns = 1500 rpm, N = 1440 rpm gives s = 4%.

**Exam tip:** slip computation and the "condition for maximum torque" are frequent numericals.

## Torque-slip characteristics
- At s = 0, torque is zero.
- Stable region s < smax: torque rises with slip (normal operation near low slip).
- Unstable region s > smax: torque falls as slip increases.
- Starting torque at s = 1 is moderate; added rotor resistance shifts smax and can raise starting torque (wound rotor).

## Starting methods
- **Direct on-line (DOL):** simple; high inrush current (5-8 times rated).
- **Star-delta:** starts in star (1/√3 voltage and torque), then switches to delta.
- **Autotransformer:** reduced-voltage starting.
- **Rotor resistance (wound rotor):** external resistance improves torque and limits current.
- **Soft starter/VFD:** electronic voltage ramping.

**Exam tip:** justify reduced-voltage starting - limiting starting current while trading off torque.

## Single-phase induction motor: working principle
A single-phase stator winding produces a pulsating (not rotating) field. **Double revolving field theory** resolves it into two equal fields rotating in opposite directions: the forward field has slip s and the backward field has slip (2 - s). At standstill the torques cancel, so the motor has no starting torque - hence auxiliary windings or a phase-splitting capacitor are needed. Once running, the forward torque dominates and the net torque is positive.

## Types of single-phase motors
- **Split phase:** main plus high-resistance auxiliary winding; the auxiliary is cut by a centrifugal switch; moderate starting torque (~1.5-2 times full load).
- **Capacitor start:** a capacitor in series with the auxiliary winding gives higher starting torque; the centrifugal switch removes it.
- **Capacitor start-run:** one capacitor for starting plus one for running - quieter and more efficient.
- **Permanent split capacitor (PSC):** one capacitor stays in circuit; low starting torque but simple and reliable.

**Exam tip:** compare the types by starting torque, efficiency and cost in one line each.

## Quick self-check
1. Define slip. s = (Ns - N)/Ns.
2. Why can't an induction motor run at synchronous speed? At N = Ns there is no relative motion, hence no induced rotor current or torque.
3. What is the double revolving field? The splitting of a pulsating field into two equal fields rotating in opposite directions.
