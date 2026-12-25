# Circuits & Networks (PCEET302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats networks as ports: the Z, Y, h and T parameter sets, their symmetry and reciprocity conditions, and how ports combine. It then analyses magnetically coupled circuits with the dot convention and their sinusoidal steady-state equivalent.

## Two-port parameters
A two-port network is described by relationships between (V1, I1) and (V2, I2). For Z parameters: V1 = Z11I1 + Z12I2 and V2 = Z21I1 + Z22I2. Y parameters are the inverse description: I1 = Y11V1 + Y12V2 and I2 = Y21V1 + Y22V2. Hybrid (h) parameters mix variables: V1 = h11I1 + h12V2 and I2 = h21I1 + h22V2; they are natural for transistor data. Transmission (ABCD or T) parameters relate input to output: V1 = AV2 − BI2 and I1 = CV2 − DI2, with I2 taken as leaving the port. Each set is measured by open-circuiting or short-circuiting the appropriate port.

**Exam tip:** Know which port is opened or shorted for each parameter; the definitions are the fastest route in derivations.

## Symmetry, reciprocity and interconnections
A two-port is symmetric if its ports are interchangeable: Z11 = Z22 (also Y11 = Y22, h11h22 − h12h21 = 1, A = D). It is reciprocal if Z12 = Z21 (also Y12 = Y21, h12 = −h21, AD − BC = 1). These conditions are useful checks on measured parameters and simplify equivalent circuits.

Interconnection rules: series connection adds Z matrices, parallel connection adds Y matrices, and cascade multiplies T matrices. The individual networks must satisfy port-validity conditions (no circulating currents in the series or parallel connection) for simple addition to hold.

**Exam tip:** For a cascade of stages, multiply the ABCD matrices in signal order; this is the standard way to analyse filters and transmission lines.

## Coupled circuits and dot convention
Mutual inductance M couples two coils: v1 = L1 di1/dt + M di2/dt and v2 = M di1/dt + L2 di2/dt. The dot marks the terminal at which currents entering both dots produce aiding fluxes. Whether M adds or subtracts depends on the assumed current directions and the dots; fixing the dots from winding geometry (or experimentally) removes the ambiguity. The coefficient of coupling is k = M/√(L1L2), 0 ≤ k ≤ 1, where k = 1 is perfect coupling.

A conductively coupled equivalent (T-equivalent) replaces the coupled pair by three inductances: L1 − M, L2 − M and M, valid in the sinusoidal steady state (or s-domain) when the dot convention matches. For sinusoidal analysis replace d/dt by jω: V1 = jωL1I1 + jωMI2, and similarly for V2.

**Exam tip:** Assume a current direction, write the equations with the dot rule, and the sign of M takes care of itself; do not guess the sign.

## Sinusoidal steady-state analysis of coupled circuits
Coupled circuits are analysed in the phasor domain with self-impedances jωL and mutual impedance jωM. Mesh equations include the mutual term with its sign fixed by the dots, and the circuit is solved like any linear AC network. Power transfer between coupled coils, as in a transformer, depends on k and the load; the reflected impedance in the primary is Zref = ω²M²/Z22.

**Exam tip:** Reflected impedance is a quick way to analyse a coupled load; use Zref = ω²M²/Z22.

## Quick self-check
1. What condition defines a reciprocal two-port? Z12 = Z21 (or AD − BC = 1).
2. How are ABCD matrices combined in cascade? By multiplication in signal order.
3. What is the coefficient of coupling? k = M/√(L1L2), between 0 and 1.
