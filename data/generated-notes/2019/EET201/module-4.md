# CIRCUITS & NETWORKS (EET201) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module describes two-port networks through their Z, Y, h and T parameters, the conditions for symmetry and reciprocity, and the rules for interconnecting networks. It then treats magnetically coupled circuits: the dot convention, coefficient of coupling, equivalent circuits and sinusoidal steady-state analysis.

## Two-port parameters: Z, Y, h and T
A two-port network relates port voltages and currents by a chosen pair of equations.
- Z parameters: V1 = z11I1 + z12I2 and V2 = z21I1 + z22I2 (impedance, open-circuit measurements).
- Y parameters: I1 = y11V1 + y12V2 and I2 = y21V1 + y22V2 (admittance, short-circuit measurements); Y = Z⁻¹.
- h parameters: V1 = h11I1 + h12V2 and I2 = h21I1 + h22V2 (hybrid, mixed variables, common for transistors).
- T (ABCD) parameters: [V1; I1] = [A B; C D][V2; -I2], convenient for cascaded networks.
**Exam tip:** z11 = V1/I1 with port 2 open and y11 = I1/V1 with port 2 shorted - always state the measurement condition.

## Symmetry, reciprocity and parameter relationships
- A two-port is **symmetric** when its ports are interchangeable: z11 = z22, y11 = y22, A = D.
- A two-port is **reciprocal** (linear, passive, no dependent sources) when z12 = z21, y12 = y21, h12 = -h21 and AD - BC = 1.
- Parameters convert by matrix inversion or substitution, e.g. h11 = 1/y11, h12 = -y12/y11, h21 = y21/y11, h22 = Δy/y11.
**Exam tip:** A reciprocal network has only three independent parameters - use this as a quick check on computed values.

## Interconnection of two-port networks
- **Series** connection: Z matrices add, Z = Z1 + Z2.
- **Parallel** connection: Y matrices add, Y = Y1 + Y2.
- **Cascade** connection: T matrices multiply, T = T1 × T2, with the input network first.
**Exam tip:** Interconnection formulas assume the port constraints of each network remain valid; problems normally state this.

## Coupled circuits and the dot convention
Two coils with mutual inductance M obey V1 = jωL1I1 + jωMI2 and V2 = jωMI1 + jωL2I2.
- A dot marks the terminal where current entering one coil produces flux in the same direction as current entering the dotted terminal of the other.
- When both currents enter dotted terminals (or both leave), the mutual term is positive; otherwise it is negative.
- Dots are fixed from the actual winding/flux directions or by experiment.
**Exam tip:** Decide dot polarities before writing equations - changing signs later is error-prone.

## Coefficient of coupling and equivalent circuits
- Coefficient of coupling k = M/√(L1L2), with 0 ≤ k ≤ 1; k = 1 means perfect coupling with no leakage.
- The conductively coupled T-equivalent replaces the coupled pair by La = L1 - M, Lb = L2 - M and Lc = M when the dots have the same polarity; use +M in the shared branch when polarities oppose.
- Sinusoidal steady-state analysis uses phasors with jωL and jωM terms, followed by mesh or nodal analysis.
**Exam tip:** Treat M as a shared inductance in the T-model - the mesh equations then look like ordinary inductor circuits.

## Quick self-check
1. Which condition marks a reciprocal two-port in T parameters? - AD - BC = 1.
2. How do Z parameters combine for two series-connected two-ports? - They add: Z = Z1 + Z2.
3. What is k when M = 2 H, L1 = 4 H and L2 = 4 H? - k = 2/√(4×4) = 0.5.
