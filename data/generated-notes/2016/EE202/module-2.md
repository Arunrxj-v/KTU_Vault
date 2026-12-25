# Synchronous & Induction Machines (EE202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers power flow in synchronous generators, parallel operation and synchronisation on an infinite bus, V-curves, salient-pole analysis by the two-reaction theory, and the synchronous motor: operation, starting, power developed, reluctance power, power-angle characteristics, and efficiency.

## Power flow equations
For a cylindrical-rotor generator delivering power to a bus:

P = (E V / X_s) sin δ

Q = (E V / X_s) cos δ − V²/X_s

where E is the internal EMF, V the terminal voltage, X_s the synchronous reactance, and δ the load angle. Maximum power at δ = 90° is the static stability limit. Numerical problems usually give E, V, X_s and require δ and P.

**Exam tip:** P depends on δ, while Q depends mainly on excitation (E). This is the basis of the following sections.

## Parallel operation and synchronisation
Conditions for paralleling an alternator with the bus: equal voltage magnitude, equal frequency, same phase sequence, and same phase angle.

Methods of synchronisation: three lamps (dark/light), three synchronous lamps rotating, synchroscope. Once in parallel, the machine is "locked" to the bus.

- Change of mechanical input: with fixed excitation, increasing the prime-mover torque increases the load angle δ and shifts real power output; the machine remains at bus frequency (governor-less infinite bus idealisation).
- Change of excitation: with fixed real power, increasing field current raises E and hence reactive power (over-excited generates Q, underexcited absorbs Q).

**V-curves:** armature current vs field current at constant real power: minimum armature current at unity pf, rising on both sides; **inverted V-curves** show power factor vs field current, peaking at unity.

## Salient-pole generator: two-reaction theory
The salient pole has different reluctance along the direct (d) and quadrature (q) axes, so model it with X_d and X_q:

E = V + I_d X_d + I_q X_q (with I_d = I sin(δ+φ), I_q = I cos(δ+φ) for generator operation)

Power: P = (E V / X_d) sin δ + (V²/2)(1/X_q − 1/X_d) sin 2δ

The second term is the reluctance power, present even with zero excitation.

The **slip test** determines X_d and X_q: drive the machine at a speed slightly different from synchronous with field open, apply reduced 3-phase voltage, and measure V_max/I_min (X_d) and V_min/I_max (X_q).

**Exam tip:** In a salient-pole machine the excitation power and reluctance power peaks occur at δ = 90° and δ = 45° respectively.

## Synchronous motor
Operation: the stator's rotating magnetic field at synchronous speed locks the rotor (running at exactly synchronous speed, N_s = 120f/P). Starting methods: pony motor, damper (amortisseur) windings as an induction motor, or VFD starting; a synchronous motor cannot self-start from rest.

Power developed: P = (E V / X_s) sin δ for cylindrical rotor plus the reluctance term for salient pole. Mechanical power = electromagnetic power minus losses (friction, windage, core).

Losses and efficiency: η = P_out/P_in. Efficiency is computed from input powers minus copper, iron, and mechanical losses, or by the conventional separation-of-losses method.

Power-angle characteristic: P vs δ sinusoidal, maximum at δ = 90° (cylindrical). Excitation controls reactive power: overexcited motors (E > V) draw leading current and are used for power-factor correction; underexcited draw lagging current. V-curves relate armature current and field current, with minimum current at unity pf.

**Exam tip:** A synchronous motor at zero excitation still develops reluctance torque in salient machines; with cylindrical rotor, P = 0 at E = 0.

## Quick self-check
1. Conditions for synchronisation? Equal voltage, frequency, phase sequence, and phase.
2. What does the second term in the salient-pole power equation represent? Reluctance power.
3. How does overexcitation affect a synchronous motor's current? It draws leading current and supplies reactive power.
