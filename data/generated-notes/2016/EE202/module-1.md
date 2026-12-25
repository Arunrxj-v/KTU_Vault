# Synchronous & Induction Machines (EE202) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the 3-phase alternator: construction, armature windings, EMF equation, no-load and load operation, armature reaction, synchronous impedance, and voltage regulation determined from OC/SC tests, the EMF and MMF methods, and the ZPF (Potier) method.

## 3-phase alternator: construction and windings
The synchronous generator (alternator) has a field winding on the rotor (DC excitation) and a 3-phase armature winding on the stator. Classification: salient-pole (hydro, low speed, many poles) and cylindrical-rotor (turbo, high speed, 2 or 4 poles).

Armature winding types: single-layer or double-layer, full-pitched or short-pitched, concentrated or distributed, lap or wave. A 3-phase, 12-slot, 2-pole single-layer full-pitched winding has 4 slots per pole, one slot per pole per phase (q = 4/3... check: 12 slots / 2 poles = 6 slots per pole, 3 phases → 2 slots per phase per pole). Coil pitch = 180° electrical, with 6 slots per pole.

- Coil-span (pitch) factor: k_p = cos(α/2), where α is the angle by which the coil is short of a full pitch.
- Distribution factor: k_d = sin(mγ/2)/(m sin(γ/2)) for m slots per pole per phase with slot angle γ.

**EMF equation:** E_ph = 4.44 f Φ T_ph k_p k_d (sinusoidal flux distribution), where f = PN/120, Φ is the flux per pole, and T_ph is turns per phase.

**Exam tip:** Numerical questions usually give slots, poles, conductors, flux and speed; compute f, T_ph and the factors carefully.

## Alternator on no-load and on load
No-load: driven at rated speed with open armature, the terminal voltage equals EMF; the open-circuit characteristic (OCC) is the magnetisation curve (E vs field current) and is initially linear then saturates.

On load: armature current creates an armature reaction field. Its effect depends on load power factor:
- Unity pf: cross-magnetising (distortional).
- Zero pf lagging: demagnetising.
- Zero pf leading: magnetising.

Synchronous impedance Z_s = R_a + jX_s, where X_s = X_l + X_ar (leakage plus armature reaction). Equivalent circuit: E = V + I_a(R_a + jX_s). The phasor diagram relates E, V and I_a at angle δ (load angle).

## Voltage regulation
Regulation = (|E| − |V|)/|V| × 100% at constant speed and excitation.

- OC and SC tests: Z_s = V_oc/I_sc (per phase, at the same field current); R_a is measured; X_s = √(Z_s² − R_a²).
- EMF method: uses the saturated OCC with Z_s, generally pessimistic (over-estimates regulation) because Z_s is taken from the saturated region.
- MMF method: treats the machine magnetically, combining field mmf for V and for I_aX_l vectorially; optimistic.
- ZPF test and Potier method: draw the potier triangle from the ZPF characteristic, giving leakage reactance X_p and armature reaction mmf; the most accurate of the classical methods.

**Exam tip:** Potier triangle sides: vertical side = armature-reaction mmf equivalent field current; horizontal side = leakage reactance drop.

## Quick self-check
1. EMF equation of an alternator? E_ph = 4.44 f Φ T_ph k_p k_d.
2. Why is the EMF method pessimistic? It uses synchronous impedance measured on the saturated OCC, overestimating the internal drop.
3. What is armature reaction at zero-power-factor lagging? Demagnetising.
