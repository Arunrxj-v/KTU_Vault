# Network Analysis And Synthesis (EET292) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Circuit theory describes how voltages and currents behave in interconnected electrical elements. This module recalls the element models, applies Kirchhoff's laws, and develops the systematic node and mesh methods that can solve any linear network.

## Network elements and sources
- Passive elements: resistor (v = iR), inductor (v = L di/dt), capacitor (i = C dv/dt); inductors and capacitors store energy.
- Active elements: independent voltage and current sources, plus dependent (controlled) sources VCVS, VCCS, CCVS and CCCS.
- Ideal versus practical sources (with internal resistance).
- Linearity of the element relations is what makes superposition and matrix methods valid.

## Kirchhoff's laws
- KCL: the algebraic sum of currents at a node is zero (charge conservation).
- KVL: the algebraic sum of voltages around a loop is zero (energy conservation).
- Sign conventions matter: mark assumed current directions before writing equations.

**Exam tip:** Write KCL at the node with the most branches to reduce the number of equations.

## Node analysis
- Choose a reference node; write KCL at each other node in terms of node voltages.
- Matrix form: G·V = I, where G is the conductance matrix.
- Use a supernode for a voltage source between two non-reference nodes; express dependent sources in terms of node voltages.

## Mesh analysis
- For planar networks, assign mesh currents and write KVL for each mesh.
- Matrix form: Z·I = V.
- Use a supermesh when a current source is shared by two meshes.
- Choose node or mesh analysis by which gives fewer unknowns.

## Source transformation and duality
- A voltage source Vs in series with R is equivalent to a current source Is = Vs/R in parallel with R.
- Duality relates series/parallel, voltage/current, inductance/capacitance and resistance/conductance; a dual network swaps mesh and node equations, so a solution can be reused in its dual.

## Quick self-check
1. State KCL and KVL. - Currents into a node sum to zero; voltages around a loop sum to zero.
2. When is a supermesh used? - When a current source is shared by two meshes.
3. Equivalent of 10 V in series with 5 Ω? - 2 A in parallel with 5 Ω.
