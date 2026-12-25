# CIRCUITS & NETWORKS (EET201) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module reviews mesh and nodal analysis and extends them to supermesh and supernode situations. It then develops superposition, source transformation and the major network theorems - Thevenin, Norton, maximum power transfer and reciprocity - for DC and sinusoidal AC circuits with independent and dependent sources.

## Mesh and nodal analysis (supermesh, supernode)
Mesh analysis applies KVL around each closed loop with loop currents as unknowns; nodal analysis applies KCL at each node with node voltages as unknowns.
- A current source shared by two meshes is handled by a **supermesh**: remove the shared branch, write one KVL equation around the combined loop, and add the constraint equation for the source current.
- A voltage source between two nodes is handled by a **supernode**: enclose both nodes, write one KCL equation for the enclosure, and add the voltage constraint equation.
- Choose mesh analysis for series-heavy networks with voltage sources, and nodal analysis for parallel-heavy networks with current sources.
**Exam tip:** State the supermesh/supernode constraint equation explicitly - it is usually worth marks on its own.

## Superposition principle and source transformation
Superposition states that in a linear network the response to several independent sources equals the sum of the responses to each source acting alone, with the others deactivated (voltage sources short-circuited, current sources open-circuited).
- It applies to voltage and current, never directly to power; calculate power from the total voltage or current.
- Source transformation converts a voltage source V in series with R into a current source I = V/R in parallel with R, and vice versa.
- Transformations simplify a circuit before mesh/nodal analysis or a theorem is applied.
**Example:** 12 V in series with 4 Ω is equivalent to 3 A in parallel with 4 Ω.
**Exam tip:** Dependent sources are never deactivated during superposition.

## Thevenin's and Norton's theorems
Any linear two-terminal network can be replaced by a single voltage source Vth in series with Rth (Thevenin) or a current source Isc in parallel with Rth (Norton).
- Vth is the open-circuit terminal voltage, Isc the short-circuit terminal current, and Rth = Vth/Isc.
- With independent sources only, deactivate all sources and compute the resistance looking into the terminals.
- With dependent sources present, keep them active and apply a test source: Rth = Vtest/Itest, or determine Vth and Isc.
- In AC circuits voltages and currents become phasors and Rth becomes Zth.
**Exam tip:** Never deactivate dependent sources - a very common mistake when finding Rth.

## Maximum power transfer theorem
A source delivers maximum power to a load when the load resistance equals the Thevenin resistance, RL = Rth; in AC circuits ZL = Zth* (complex conjugate).
- Maximum power: Pmax = Vth²/(4Rth).
- The theorem concerns load power only; with a resistive source the efficiency at maximum transfer is 50%.
**Exam tip:** Derive the condition by setting dP/dRL = 0 in P = Vth²RL/(Rth + RL)².

## Reciprocity theorem
In a linear, passive, bilateral network excited by a single independent source, the ratio of response to source is unchanged when source and response positions are interchanged.
- It applies to DC circuits in this module.
- The network must be reciprocal - it must not contain dependent sources.
- It is useful for checking equations or avoiding a fresh solution after swapping source and meter positions.
**Exam tip:** State the conditions - one source and a linear bilateral network - before applying the theorem.

## Quick self-check
1. Why is superposition not applied to power? - Power depends on the square of the response, so it is not a linear quantity.
2. What is Rth when a dependent source is present? - The terminal resistance measured with a test source while dependent sources stay active.
3. What load receives maximum power from a 10 V source with Rth = 5 Ω? - RL = 5 Ω, giving Pmax = 100/(4×5) = 5 W.
