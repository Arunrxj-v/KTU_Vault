# Design of Machine Elements (MET401) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Shafts transmit power and support rotating parts, so they are designed for strength under bending, torsion and axial loads, and for rigidity so that deflection does not disturb bearings, gears or seals. This module develops the standard design equations and the equivalent-moment approach.

## Design of shafts based on bending moment
A shaft carrying a transverse load (gear, pulley, belt pull) behaves as a beam. For a solid circular shaft the bending stress is σ_b = M y/I = 32M/(πd³), so the required diameter is d = [32M/(π σ_b)]^(1/3). For a hollow shaft, with ratio k = d_i/d_o: σ_b = 32M/[π d_o³(1 − k⁴)]. The bending moment diagram is drawn from bearing reactions, then the maximum M is used.

## Design based on twisting moment
Torque T causes shear stress τ = T r/J = 16T/(πd³) for a solid shaft, giving d = [16T/(π τ)]^(1/3); for hollow shafts d_o = [16T/(π τ(1 − k⁴))]^(1/3). Standard shaft diameters are then selected.

## Combined bending and twisting
Using the maximum shear-stress theory, the equivalent twisting moment is
T_e = √(M² + T²),  d = [16 T_e/(π τ_max)]^(1/3),
and using the maximum principal-stress theory the equivalent bending moment is
M_e = ½(M + √(M² + T²)),  d = [32 M_e/(π σ_b)]^(1/3).
**Exam tip:** for a shaft with two or more loads in different planes, resolve into vertical and horizontal planes, compute M_v and M_h separately, then combine M = √(M_v² + M_h²).

## Axial loads in addition to combined torsional and bending loads
An axial load P (from propellers, worm gears or helical gears) adds a direct stress σ_a = 4P/(πd²) to the bending stress. The equivalent torque can then be written with the axial contribution: T_e = √[(M + P d/8)² + T²] (a common textbook form). Equivalent bending: M_e = ½[(M + P d/8) + √((M + P d/8)² + T²)]. Remember that axial compression increases the equivalent bending moment while axial tension reduces it.

## Rigidity and stiffness
Strength alone is not enough - deflection limits protect bearings, gears and seals.
- **Torsional rigidity:** angle of twist θ = T l/(G J), J = π d⁴/32. Limit θ to about 1° per metre for machine shafts to avoid misalignment.
- **Lateral (bending) rigidity:** deflection δ from beam formulas (e.g., δ = P l³/(48 E I) for a simply supported shaft with a central load); gears usually allow a small fraction of a millimetre, and belt pulleys about (0.06-0.1) mm per metre of span.

Shafts are often stepped, with shoulders for mounting gears and bearings, keyways for torque transmission, and fillets to reduce stress concentration. A keyway reduces the effective diameter by roughly 10% in strength calculations.

## Quick self-check
1. Give the equivalent torque formula. - T_e = √(M² + T²).
2. Why check torsional rigidity? - Excessive twist misaligns gears and bearings and can cause vibration.
3. How does a keyway affect shaft strength? - It cuts a stress-raising groove, so the diameter is increased (or strength reduced about 10-25%).
