# Digital System Design (ECT312) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Asynchronous sequential circuits have no global clock: the next state depends on input changes and on feedback delays. This module covers flow tables, races, state assignment, fundamental and mixed-mode operation, and the design procedure for asynchronous machines.

## Flow tables and modes of operation
An asynchronous circuit is described by a flow table: rows are states, columns are input combinations, and entries are next states (with outputs in a Mealy table).

- **Primitive flow table:** one row per stable state, at most one stable state per row; it is the raw description obtained from the specification.
- **Ordinary flow table:** obtained by merging compatible rows of a primitive table; a row may contain several stable states.
- **Fundamental mode:** inputs change one at a time and the circuit settles before the next change.
- **Mixed mode:** some inputs are level signals (fundamental) and others are pulses; the circuit must handle both.

**Past KTU question:** Differentiate a primitive flow table from an ordinary flow table. Describe the operation of mixed operating mode (MOM) asynchronous sequential circuit with the aid of a standard model.

**Exam tip:** In a primitive table every row has exactly one stable state; merging reduces rows but preserves the external behaviour.

## Races
A race occurs when two or more state variables must change simultaneously and the outcome depends on which changes first.
- **Critical race:** the final state depends on the order of change and may end in the wrong stable state. It must be avoided.
- **Non-critical race:** all possible orders lead to the same final state; it is harmless.
- **Cycle:** a race that ends in an unstable loop.

Race-free assignment can be ensured by making only one variable change per transition (Gray-type adjacency), by using a higher row code, or by the shared-row method.

**Past KTU question:** What is a race in asynchronous sequential circuits? Briefly explain the two types of races.

**Exam tip:** Races arise only from multiple simultaneous state-variable changes; adjacency assignments avoid them.

## State assignment and race-free methods
Methods include:
- **Adjacency (transition) diagram:** each transition corresponds to an edge; assign codes so that transition pairs are adjacent.
- **One-hot / non-adjacency methods:** more variables but no race.
- **Shared-row method:** a row is shared by two states so that a transition only changes one secondary variable.

**Past KTU question:** Explain any one race-free state assignment method in an asynchronous sequential network with an example.

## Fundamental-mode design
Design steps:
1. Construct a primitive flow table from the specification.
2. Reduce merged rows (compatibility).
3. Perform race-free state assignment.
4. Derive the excitation and output equations (K-maps), treating unstable states as don't-cares where appropriate.
5. Check for hazards and add covers if needed.

**Past KTU question:** Design a fundamental mode asynchronous sequential circuit with two inputs x1 and x2 and one output z: whenever x2 = 1, input x1 is transferred to z; when x2 = 0, the output does not change for any change in x1.

**Exam tip:** For the above, the stable states are (x1x2, z): z follows x1 while x2 = 1; with x2 = 0 the state is held.

## Mixed operating mode
In a mixed-mode circuit some inputs are fundamental-mode levels and others are pulse inputs. In a standard model, pulse inputs pass through edge detectors (latches) while level inputs feed the excitation logic directly.

**Exam tip:** Draw the general model: pulse inputs → transition detector → excitation logic → memory → outputs, with level inputs feeding the excitation logic.

## Quick self-check
1. What is a critical race?
   A: A race in which the final state depends on the order of state-variable changes and may be incorrect.
2. How does a primitive flow table differ from an ordinary one?
   A: A primitive table has one stable state per row; an ordinary table is its reduced merged form and can have several stable states per row.
3. Why must asynchronous designs be hazard-free?
   A: A momentary glitch can be interpreted as a valid state change and drive the circuit to the wrong stable state.
