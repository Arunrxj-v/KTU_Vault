# Circuits & Networks (PCEET302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module consolidates DC and AC network analysis: mesh and nodal methods with their special cases, superposition, source transformation, the Thevenin-Norton family, maximum power transfer and reciprocity. These tools are applied to networks with both independent and dependent sources.

## Mesh and nodal analysis
Mesh analysis applies KVL to each independent loop, writing the sum of voltage drops around it as zero. A current source shared by two meshes creates a supermesh: the mesh currents are related by the source current, and one KVL equation is written around the combined boundary. Nodal analysis applies KCL at each node, summing currents leaving through admittances. A voltage source between two non-reference nodes forms a supernode, with a constraint equation on the node voltages.

- Network equations are linear in mesh currents or node voltages.
- Dependent sources remain in the equations; their control variables are expressed through the unknowns.
- Choose the method that minimises unknowns: fewer meshes for many parallel branches, fewer nodes for many series elements.

**Exam tip:** With a dependent source, always solve symbolically first; substituting numbers early often hides the correct relation.

## Superposition and source transformation
Superposition applies to linear circuits: the response is the sum of responses to each independent source acting alone, with other independent voltage sources short-circuited and current sources open-circuited. Dependent sources are never switched off. Source transformation converts a voltage source in series with R into a current source in parallel with R (I = V/R), and vice versa; repeated transformations reduce a network to a single source and resistance.

**Exam tip:** Superposition is valid for voltage and current but not for power; compute power after combining the responses.

## Network theorems
Thevenin's theorem replaces a linear network by Vth (open-circuit voltage) in series with Rth (resistance seen from the terminals with independent sources killed). Norton's equivalent is IN (short-circuit current) in parallel with RN = Rth, with IN = Vth/Rth. When dependent sources are present, Rth is found by applying a test source and taking Vtest/Itest, since the network cannot simply be reduced by killing independent sources.

Maximum power transfer: for a DC network the load RL = Rth delivers Pmax = Vth²/(4Rth). For a sinusoidal source with complex impedance Zth, the load ZL = Zth* (conjugate match) gives Pmax = |Vth|²/(8 Re(Zth)); if ZL is restricted to a pure resistance, RL = |Zth|.

**Exam tip:** Check whether the problem allows a complex load; the optimum differs between conjugate and resistive matching.

## Application with DC and AC excitation
Every theorem applies separately to DC and AC sources. For sinusoidal excitation, work with phasors and complex impedances exactly as with DC resistances, then convert the phasor result back to the time domain. With both DC and AC sources present, use superposition: solve the DC circuit for the operating point, then the AC circuit for the phasor response, and add in the time domain.

**Exam tip:** Keep source frequencies separate; phasor impedances are valid only at one frequency.

## Reciprocity theorem
In a linear, bilateral network, the ratio of response (current in one branch) to excitation (voltage source in another branch) is unchanged when the source and response positions are interchanged. It applies to DC circuits and single-source networks; it does not apply with dependent sources or nonlinear elements. It is useful for checking an analysis or deriving a transfer relation without re-solving the circuit.

**Exam tip:** Verify that the network is linear and bilateral before invoking reciprocity; a dependent source invalidates it.

## Quick self-check
1. What is a supermesh? A loop around two meshes sharing a current source, with a current constraint.
2. When do you use a test source for Rth? When the network contains dependent sources.
3. What is the maximum-power condition for a complex source? ZL = Zth*.
