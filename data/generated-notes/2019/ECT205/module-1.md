# NETWORK THEORY (ECT205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews mesh and node analysis and extends both methods to circuits with dependent sources. It then develops the standard network theorems - Thevenin, Norton, superposition, reciprocity and maximum power transfer - and shows how the same ideas carry over to steady-state AC circuits expressed with phasors and complex impedances.

## Mesh and Node Analysis
Mesh analysis applies KVL around each independent loop and solves for the mesh currents; node analysis applies KCL at each non-reference node and solves for node voltages.
- Use mesh analysis when the circuit has few windows and mostly voltage sources; use node analysis when there are many parallel branches and current sources.
- In matrix form the mesh equations are \([R][I]=[V]\) and the node equations are \([G][V]=[I]\).
- A dependent source adds a constraint equation that links its controlling variable to the mesh currents or node voltages.
**Exam tip:** Count the independent loops (\(b-n+1\)) before writing mesh equations - one equation per loop only.

## Super Mesh and Super Node
A super mesh is formed when a current source is shared by two meshes: write one KVL equation around the outer path and add the current-source equation. A super node is formed when a voltage source connects two non-reference nodes: write one KCL equation for the combined node and add the voltage-source equation.

## Network Theorems
**Thevenin's theorem:** any linear two-terminal network can be replaced by a single voltage source \(V_{th}\) in series with \(R_{th}\). \(V_{th}\) is the open-circuit voltage and \(R_{th}\) is the resistance seen from the terminals with all independent sources killed (voltage sources shorted, current sources opened).
**Norton's theorem:** the same network is equivalent to a current source \(I_N=V_{th}/R_{th}\) in parallel with \(R_{th}\).
**Superposition theorem:** in a linear circuit the response is the sum of the responses to each independent source acting alone, the others being killed. It does not apply to power.
**Reciprocity theorem:** in a linear passive network, the ratio of excitation to response is unchanged when the source and the response branch are interchanged.
**Maximum power transfer:** the load receives maximum power when \(R_L=R_{th}\), and then \(P_{max}=V_{th}^2/(4R_{th})\).
**Exam tip:** Find the Thevenin equivalent first, then apply maximum power transfer - it avoids differentiating the power expression.

## Steady-State AC Analysis
In sinusoidal steady state each element is represented by its impedance: \(Z_R=R\), \(Z_L=j\omega L\), \(Z_C=1/(j\omega C)\). Sources become phasors, and KVL, KCL, mesh analysis, node analysis and all the network theorems apply exactly as in DC circuits, but with complex arithmetic. The final phasor is converted back to the time domain using \(\mathbf{V}=V_m\angle\theta\).

## Quick self-check
1. What resistance is seen by the load when finding a Thevenin equivalent?
   *The resistance looking into the terminals with all independent sources killed.*
2. Why does superposition not apply to power?
   *Power depends on the square of the response, so it is not a linear quantity.*
3. Under what load condition is maximum power transferred?
   *When the load resistance equals the Thevenin resistance.*
