# Synchronous & Induction Machines (EE202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the 3-phase induction motor: principle, construction, torque-slip characteristics, equivalent circuit, power flow, no-load and blocked-rotor tests, the circle diagram, and starting methods with their numerical treatment.

## Principle and construction
A rotating magnetic field (RMF) at N_s = 120f/P from the stator induces currents in the short-circuited rotor; the interaction produces torque, and the rotor runs below synchronous speed. Slip s = (N_s − N_r)/N_s.

Classification: squirrel-cage (robust, simple, no external rotor resistance) and wound-rotor (slip rings, external rotor resistance for starting and speed control). Stator: 3-phase distributed winding; rotor: bars in slots with end rings (cage) or 3-phase winding (wound).

## Torque equation and torque-slip characteristics
Rotor frequency f_r = s f; rotor EMF per phase at slip E_2s = sE_2; rotor reactance X_2s = sX_2.

Torque: T = (3/ω_s) · (s E_2² R_2)/(R_2² + (sX_2)²)

where ω_s is synchronous angular speed in rad/s.

- At small s, T ≈ k s (stable region).
- Maximum torque at s_m = R_2/X_2, with T_max = (3/2ω_s)(E_2²/X_2) independent of R_2.
- Starting torque (s = 1): T_st = (3/ω_s)(E_2² R_2)/(R_2² + X_2²).
- Ratio T_st/T_max = 2 s_m/(1 + s_m²); T_max/T_fl = 1/(2 s_fl s_m) approximately, with s_fl(s_m² + 1)/s_m... use the standard result T/T_max = 2/(s/s_m + s_m/s).

**Exam tip:** Adding rotor resistance shifts s_m toward 1, increasing starting torque without changing T_max.

## Equivalent circuit and phasor diagram
Per phase referred to stator: R_c (core loss) and X_m in parallel, then R_1 + jX_1 in series with R_2' + jX_2' plus the load term R_2'(1−s)/s.

I_2' = V_1/√[(R_1 + R_2'/s)² + (X_1 + X_2')²]

The phasor diagram shows V_1, I_1, magnetising current I_0, and I_2' lagging.

## Power flow
Air-gap power P_ag → rotor copper loss sP_ag and mechanical power (1−s)P_ag. So rotor copper loss = s × air-gap power, a key relation. Efficiency η = P_out/P_in = (1−s)(P_ag − P_mech losses...)/... Practical formula: η = (1 − s) × P_ag/(P_ag + stator losses + core losses) if mechanical losses are neglected.

## No-load and blocked-rotor tests
- No-load test (V, I0, P0): gives magnetising branch, core + friction + windage losses, R_c and X_m.
- Blocked-rotor test (reduced V, I_sc, P_sc): gives R_1+R_2' and X_1+X_2'.

Circle diagram: from these tests, draw the semicircle of stator current; it gives line current, power factor, input, output, torque, and slip graphically. Numerical problems often ask for maximum power output and efficiency at a given slip.

## Starting of induction motors
DOL: simplest, high inrush current (5–8 times rated), moderate starting torque.

Autotransformer (tap T): line current and motor voltage reduced by T; torque proportional to T².

Star-delta: starting current and torque reduced to one third of DOL values.

Rotor resistance starter (wound rotor, no design asked): external resistance limits starting current and raises starting torque.

**Exam tip:** Compare starters by their starting torque and line current ratios; star-delta is only for machines designed to run in delta.

## Quick self-check
1. Relation between rotor copper loss and air-gap power? P_cu,rotor = s P_ag.
2. Slip at maximum torque? s_m = R_2/X_2.
3. Starting current and torque with star-delta vs DOL? Both are one third.
