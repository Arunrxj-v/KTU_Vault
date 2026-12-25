# Introduction to Electrical Engineering (BE101) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the two fundamental network laws - Kirchhoff's current and voltage laws - and the systematic methods built on them: mesh and supermesh analysis, node and supernode analysis, and star-delta transformation. These techniques convert any resistive network into a solvable set of algebraic equations.

## Kirchhoff's Laws
- **KCL (current law):** the algebraic sum of currents entering a node is zero, $\sum i = 0$ - a statement of conservation of charge. Sign convention: currents leaving a node are positive.
- **KVL (voltage law):** the algebraic sum of voltages around any closed loop is zero, $\sum v = 0$ - a statement of conservation of energy.
- Both laws hold for linear and non-linear elements and are the foundation of every circuit-analysis method.

## Mesh Analysis
- Assign a mesh current (clockwise) to each independent window of a planar circuit.
- Write KVL around each mesh: $\sum (\text{resistive drops}) = \sum (\text{source emfs})$.
- A resistor shared by two meshes carries the difference of the two mesh currents, e.g. $R_1(i_1 - i_2)$.
- The number of mesh equations equals the number of meshes (windows); solve the simultaneous equations by substitution, Cramer's rule or matrix inversion.

## Supermesh Analysis
When a current source is shared between two meshes, do not write KVL through the ideal current source. Instead:
- Form a **supermesh** around the two meshes, skipping the shared branch, and write one KVL equation for it.
- Add a constraint equation: the current source fixes the difference between the two mesh currents, $i_1 - i_2 = I_s$.

## Node Analysis
- Choose one node as reference (0 V); assign voltages $v_1, v_2, \dots$ to the remaining nodes.
- Apply KCL at each non-reference node and express currents in terms of node voltages through Ohm's law: $\sum (v_i - v_j)/R = \sum I_s$.
- The number of equations equals the number of independent nodes. Conductance form: $G_{11}v_1 + G_{12}v_2 + \cdots = I_1$.

## Supernode Analysis
When an ideal voltage source connects two non-reference nodes:
- Treat the two nodes as a **supernode** and write one KCL equation for the combined region.
- Add the constraint $v_1 - v_2 = V_s$ imposed by the source.
- A voltage source connected to the reference node directly fixes that node's voltage.

## Star-Delta Transformation
Used to simplify networks that are neither series nor parallel:
- **Star (Y) to delta (Δ):** $R_{ab} = (R_aR_b + R_bR_c + R_cR_a)/R_c$, with cyclic permutations.
- **Delta to star:** $R_a = R_{ab}R_{ca}/(R_{ab} + R_{bc} + R_{ca})$.
- Balanced case: a Y network of three equal $R$ is equivalent to a Δ network of $3R$.

**Exam tip:** Prefer node analysis when the circuit has many current sources, and mesh analysis when it has many voltage sources; examiners often award marks for choosing the method that yields fewer equations.

## Quick self-check
1. How many independent node equations does a circuit with 5 nodes have? - Four (one node is the reference).
2. What constraint accompanies a supermesh containing a 3 A source? - $i_1 - i_2 = 3$ A (with the sign set by the source direction).
3. Convert a delta of three $30\,\Omega$ resistors to its star equivalent. - Each star arm is $10\,\Omega$.
