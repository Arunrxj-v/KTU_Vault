# Network Theory (PCECT205) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces network fundamentals and the two systematic analysis methods, mesh and nodal, extended to AC circuits and to circuits with dependent sources through supermesh and supernode techniques.
## Networks and circuit variables
- A network is any interconnection of elements; a circuit is a network with at least one closed path.
- Variables: voltage across elements, current through them, charge and flux; the passive sign convention matters (current enters the + terminal).
- Ideal vs practical sources: an ideal voltage source has zero internal resistance; a practical source is modelled as an ideal source plus series/parallel resistance.
- Independent sources fix their own value; dependent (controlled) sources set voltage or current as a function of another circuit variable (VCVS, VCCS, CCVS, CCCS).
## Source transformation
- A voltage source V_s in series with R can be replaced by I_s = V_s/R in parallel with R (and conversely).
- Terminal behaviour is preserved, which simplifies circuits before analysis.
## Kirchhoff's laws
- KCL: algebraic sum of currents leaving a node = 0 (charge conservation).
- KVL: algebraic sum of voltages around a closed loop = 0 (energy conservation).
**Exam tip:** mark assumed current directions; a negative answer just means the real direction is opposite.
## Mesh analysis
Assign mesh currents to each window of a planar circuit and write KVL for each mesh.
- Matrix form: [R] [I] = [V].
- A current source on the boundary fixes a mesh current.
- Supermesh: when a current source is shared by two meshes, combine them into one KVL equation plus the current-source constraint.
- Works for DC and AC (use phasors and impedances Z = R + jX).
## Node analysis
Choose a reference node and write KCL at each other node in terms of node voltages.
- Matrix form: [G] [V] = [I].
- A voltage source between a node and reference fixes that node voltage; otherwise use a supernode: a combined KCL for the two nodes plus the source constraint.
- In AC circuits, use admittances Y = 1/Z and phasor sources.
## Example with dependent sources
- Dependent sources add an extra relation: express the controlling variable in terms of mesh currents or node voltages, then substitute.
- Example: two-mesh circuit with a 10 V source, shared 2 Ω and two 1 Ω resistors gives mesh currents 10/3 A and 5/3 A.
## Quick self-check
1. State KCL. The sum of currents entering a node equals the sum leaving.
2. When do you use a supernode? When a voltage source lies between two non-reference nodes.
3. Transform a 12 V source in series with 4 Ω. A 3 A source in parallel with 4 Ω.
