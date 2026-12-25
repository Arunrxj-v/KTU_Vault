# NETWORK THEORY (EC201) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module revisits mesh and node analysis and extends them to circuits with dependent sources, then develops the key network theorems used to simplify linear circuits. The theorems are applied to DC and steady-state AC circuits, where impedances replace resistances.

## Mesh and node analysis
Mesh analysis writes KVL around each window (mesh); node analysis writes KCL at each essential node.
- Mesh: assign mesh currents, sum impedances per mesh; a shared branch impedance appears with a negative sign.
- Node: choose a reference node, express branch currents as (V_i - V_j)/Z.
- Matrix form: **[Z][I] = [V]** for mesh, **[Y][V] = [I]** for nodes.
- A *supermesh* arises when a current source is shared by two meshes: write one KVL around the combined loop plus the current-source constraint. A *supernode* joins two nodes across a voltage source: write one KCL plus the voltage constraint.
- Dependent sources add controlled terms such as rI_x or gV_x to these equations.
**Exam tip:** supermesh/supernode questions almost always need the combined equation *and* the source constraint equation.

## Thevenin's and Norton's theorems
Any linear two-terminal network can be replaced by a voltage source V_Th in series with R_Th, or by a current source I_N in parallel with R_N.
- V_Th = open-circuit voltage; R_Th = resistance seen with independent sources killed (voltage sources shorted, current sources opened); I_N = short-circuit current.
- R_Th = V_Th / I_N.
- With dependent sources, apply a test source (1 V or 1 A) and compute R_Th = V_test / I_test; dependent sources are never "killed".
- In AC, use the complex Thevenin impedance Z_Th and phasor source.
**Exam tip:** maximum power transfer reuses the same equivalent: P_max = |V_Th|²/(4R_Th) when R_L = R_Th.

## Superposition, reciprocity and maximum power transfer
- Superposition: in a linear circuit with several independent sources, the response equals the sum of responses to each source acting alone (others killed). It is **not** valid for power.
- Reciprocity: in a linear, passive, bilateral network, a source in branch 1 producing a current in branch 2 gives the same current when the source is moved to branch 2.
- Maximum power transfer: for DC, R_L = R_Th gives P_max = V_Th²/(4R_Th); for AC, Z_L = Z_Th* (conjugate match) gives P_max = |V_Th|²/(4R_Th).
**Exam tip:** state the conditions (linear, bilateral) when the theorem is asked; dependent sources make a circuit non-reciprocal.

## Steady-state AC analysis
Replace R, L and C by impedances, sources by phasors, and solve exactly as a resistive DC circuit.
- Z_R = R, Z_L = jωL, Z_C = 1/(jωC).
- Thevenin, superposition and maximum power theorems apply directly in the phasor domain.
- Complex power S = V I* = P + jQ, with P = V_rms I_rms cos φ and Q = V_rms I_rms sin φ.
- Example: at ω = 1000 rad/s with L = 10 mH, Z_L = j10 Ω.

## Quick self-check
1. How is R_Th found in a network with a dependent source? - Apply a test source and use R_Th = V_test/I_test, keeping dependent sources active.
2. Why is superposition invalid for power? - Power is proportional to the square of the response, so individual contributions do not add.
3. What is the condition for maximum power transfer in AC? - Z_L = Z_Th*, the conjugate of the Thevenin impedance.
