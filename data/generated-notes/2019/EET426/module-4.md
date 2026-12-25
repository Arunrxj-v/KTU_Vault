# Special Electric Machines (EET426) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A servo motor is a motor plus feedback used for precise control of position, velocity or torque. This module treats DC and AC servomotors, their transfer functions, damping methods and the criteria that matter in selection.

## Servo fundamentals
- A servo system = motor + sensor + controller; it tracks a reference with low error and fast response.
- Requirements of a good servomotor: high torque-to-inertia ratio, linear torque-control characteristic, fast response, low inertia, low cogging, high reliability and a small time constant.

**Past KTU question:** What are the requirements of a good servomotor?

## DC servomotors
- Armature-controlled: the armature voltage controls speed. With Va = Ea + IaRa + La(dIa/dt), Ea = Kbω, T = KtIa and J(dω/dt) = T − TL, the transfer function (neglecting La and friction B) is θ(s)/Va(s) = Km/[s(τm s + 1)], with Km = Kt/(RaB + KtKb) and τm = RaJ/(RaB + KtKb).
- Field-controlled: the field voltage sets the flux and hence the torque; θ(s)/Vf(s) = Km/[s(τm s + 1)(τf s + 1)], with the field time constant τf = Lf/Rf making it slower.
- Comparison: field control needs little control power but is slow and less efficient; armature control is faster and preferred for servos, at the cost of a higher control power.

**Past KTU question:** Derive the transfer function of the field-controlled DC servomotor.

**Past KTU question:** Compare field-controlled and armature-controlled DC servomotor.

- Permanent-magnet armature-controlled servo: magnets replace the field winding, so the flux is constant; speed is controlled by armature voltage. It is compact and efficient.

**Past KTU question:** With diagram explain the working of permanent magnet armature-controlled DC servo motor.

## AC servomotors
- Two-phase induction motor: a reference winding at fixed voltage and a control winding with variable magnitude and phase; a drag-cup rotor gives low inertia.
- Torque depends on the control voltage and its phase; reversing the control phase reverses the direction.
- Drag-cup rotor: a thin hollow aluminium cup rotates in the magnetic field - very low inertia, fast response, no cogging.

**Past KTU question:** Explain the principle of operation of AC servomotor with a neat diagram.

**Past KTU question:** With diagram explain the working of drag cup AC servo motor.

- Damped servo motor: a damper (often a drag cup or an inertial damper on the shaft) suppresses oscillation and improves stability.

**Past KTU question:** With diagram explain the construction of damped servo motor.

- Damping types in AC servomotors: inherent (friction and windage), electromagnetic (eddy currents in the cup) and viscous/inertial damping.

**Past KTU question:** What are the different types of damping in AC servomotors?

## AC versus DC servomotors
- AC: brushless, rugged, low maintenance, low inertia (drag cup), but non-linear torque control and lower efficiency at small sizes.
- DC: linear control, high torque, simple drive, but brushes wear and need maintenance.

**Past KTU question:** Compare AC servomotor and DC servomotor.

## Applications
Robotics, CNC positioning, antenna drives, tape drives and process control.

## Quick self-check
1. Transfer function of an armature-controlled DC servo (neglecting La)? - θ(s)/Va(s) = Km/[s(τm s + 1)].
2. Why is a drag-cup rotor used? - Very low inertia gives a fast response.
3. Why is an AC servo preferred for maintenance-free operation? - No brushes or commutator.
