# Ee 100 Basics Of Electrical Engineering (EE100) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module establishes the fundamental laws of electric circuits: Kirchhoff's voltage and current laws, ideal voltage and current sources, and two systematic solution techniques - mesh current analysis and node voltage analysis - expressed in matrix form. It closes with star-delta conversion for resistive networks, a simplification tool for circuits that are not simple series-parallel combinations.

## Kirchhoff's laws and sources
All circuit analysis rests on two conservation laws.

- KCL (Kirchhoff's Current Law): the algebraic sum of currents at any node is zero - `Σ I = 0`. Equivalent to conservation of charge: current in = current out.
- KVL (Kirchhoff's Voltage Law): the algebraic sum of voltages around any closed loop is zero - `Σ V = 0`. Equivalent to conservation of energy.
- Ideal voltage source: fixed terminal voltage independent of current (zero internal resistance); ideal current source: fixed current independent of voltage (infinite internal resistance).
- Practical sources are modelled as an ideal source plus internal resistance; source transformation converts a voltage source `Vs` with series `Rs` into a current source `Is = Vs/Rs` with parallel `Rs`.
- Sign convention: rises and drops must be assigned consistently around a loop.

**Exam tip:** Apply KVL/KCL to a two-loop circuit and solve for branch currents - the base of nearly every numerical.

## Mesh and node analysis, matrix representation
Systematic methods reduce a circuit to linear equations.

- Mesh analysis: assign a clockwise current to each independent mesh. For each mesh, write KVL: sum of resistance drops minus shared drops = source voltages. In matrix form `[R][I] = [V]`, where diagonal entries are mesh resistance sums and off-diagonal entries are negative of shared resistances.
- Node analysis: choose a reference node (0 V), assign node voltages, apply KCL at each non-reference node. Matrix form `[G][V] = [I]`, where G entries are conductances.
- Example (2 meshes): `R11 I1 - R12 I2 = V1`, `-R12 I1 + R22 I2 = V2`.
- Solve with Cramer's rule or elimination.
- Choice: mesh for many series elements/voltage sources; node for many parallel elements/current sources.

**Exam tip:** Set up the matrix carefully - most marks come from writing the equations correctly with consistent signs.

## Star-delta conversion (resistive networks)
Not every network is reducible by series/parallel rules.

- Star (Y) to delta (Δ) for resistances Ra, Rb, Rc from star arms:
  `R_ab = (Ra·Rb + Rb·Rc + Rc·Ra) / Rc` (the delta arm opposite to Rc), and cyclically.
- Delta to star:
  `Ra = (R_ab·R_ac) / (R_ab + R_bc + R_ac)`, and cyclically.
- Balanced case: if all star arms equal R, each delta arm is 3R; conversely, delta arm R converts to star arm R/3.
- Use when a bridge-like network has no series-parallel simplification.

**Exam tip:** Memorize the delta-to-star formula - it is compact and frequently applied to a balanced bridge.

## Quick self-check
1. State KVL in words. - The algebraic sum of voltages around any closed loop is zero.
2. In `[R][I] = [V]`, what does the off-diagonal term represent? - The negative of the resistance shared between two meshes.
3. Convert a star of three equal 6 Ω resistors to delta. - Each delta arm is 18 Ω (3 × 6).
