# Basics Of Electrical & Electronics Engineering (EST130) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces DC circuit concepts - voltage, current, power, resistance and emf - together with series/parallel combinations, division rules, capacitors and inductors, Ohm's and Kirchhoff's laws, star-delta conversion, and mesh and node analysis.

## Basic Terminology and Ohm's Law
- **Voltage (V):** potential difference, in volts; **current (I):** rate of charge flow, in amperes; **resistance (R):** opposition to current, in ohms; **power (P):** P = VI = I²R = V²/R; **emf:** the source's driving potential.
- **Ohm's law:** V = I R (for a linear element at constant temperature).
- **Series resistances:** R_eq = R₁ + R₂ + ... (same current through each).
- **Parallel resistances:** 1/R_eq = 1/R₁ + 1/R₂ + ... (same voltage across each).

## Current and Voltage Division
- **Current division (two branches):** I₁ = I × R₂/(R₁ + R₂) - the larger share flows through the smaller resistance.
- **Voltage division:** V₁ = V × R₁/(R₁ + R₂) for series resistors.

## Capacitors and Inductors
- **Capacitor:** Q = C V; i = C dv/dt; energy W = ½ C V². It blocks DC and passes AC; in series 1/C_eq = Σ1/C, in parallel C_eq = ΣC.
- **Inductor:** v = L di/dt; energy W = ½ L I². It opposes changes in current; series L_eq = ΣL.
- **V-I relations:** capacitor current depends on the rate of change of voltage; inductor voltage depends on the rate of change of current.

## Kirchhoff's Laws
- **KCL** (current law): the algebraic sum of currents at a node is zero - charge conservation.
- **KVL** (voltage law): the algebraic sum of voltages around a closed loop is zero - energy conservation.
Use these to set up mesh (loop) and node equations.

## Star-Delta Conversion (resistive)
For a star (Ra, Rb, Rc) to delta (Rab, Rbc, Rca):
- Rab = Ra + Rb + RaRb/Rc (and cyclic).
For delta to star:
- Ra = Rab × Rca / (Rab + Rbc + Rca) (and cyclic).

This simplifies networks that cannot be reduced by series/parallel alone (derivation not required).

## Mesh and Node Analysis
- **Mesh analysis:** assign mesh currents; write KVL for each mesh: [R] [I] = [V]. For a shared branch the net current is the difference of adjacent mesh currents.
- **Node analysis:** choose a reference node; write KCL at each node in terms of node voltages: [G] [V] = [I]. Solve the matrix equations (by elimination or Cramer's rule).
- Choose the method with fewer unknowns; both are general and apply to multi-source networks.

**Exam tip:** for star-delta and mesh problems, draw and label branches first; sign errors in shared elements are the usual mistake.

## Quick self-check
1. State KCL and KVL. → KCL: sum of currents at a node is zero; KVL: sum of voltages around a loop is zero.
2. Find the equivalent resistance of 6 Ω and 3 Ω in parallel. → 6×3/(6+3) = 2 Ω.
3. What is the current through the 4 Ω resistor when 2 A enters a 4 Ω || 4 Ω pair? → 1 A through each branch.
