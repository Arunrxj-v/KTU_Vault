# Digital System Design (ECT312) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Hazards are unwanted momentary changes at a circuit output caused by unequal path delays. This module defines static and dynamic hazards, shows how to detect them on a K-map, and explains the design rules for hazard-free two-level and multilevel logic.

## Static hazards
A static hazard is a momentary glitch when the output should not change.
- **Static-1 hazard:** output should stay 1 but dips to 0. It occurs in two-level AND-OR (SOP) implementations when two adjacent 1-cells are covered by different product terms and the changing variable is complemented in one term and uncomplemented in the other.
- **Static-0 hazard:** output should stay 0 but spikes to 1. It occurs in two-level OR-AND (POS) implementations, in the dual situation.

Example (static-1): F = x1x2' + x2x3. With x1 = x3 = 1 and x2 changing, F = x2' + x2 = 1, but during the transition both terms can be 0, giving a 0 glitch. Adding the consensus term x1x3 removes the hazard.

**Exam tip:** Detect static-1 hazards by looking for pairs of adjacent 1s in the K-map that are covered by different terms; cover each pair with one term.

## Static-0 hazard example
**Past KTU question:** For the POS expression Y = (x1 + x2')(x2 + x3), show that a static-0 hazard exists when x1 = x3 = 0 and x2 changes from 0 to 1, and remove the hazard by adding gates.

**Past KTU question (related):** Examine the possibility of hazards in an AND-OR circuit for a given Boolean function and draw the hazard-free circuit.

At x1 = x3 = 0: Y = (x2')(x2) = 0 for all x2, so the output should remain 0. When x2 goes 0→1, x2' goes 1→0 while x2 goes 0→1. Because of inverter delay, both factors can be 1 for a short time, so Y glitches to 1. The consensus term (x1 + x3) equals 0 for this transition, so adding the OR gate (x1 + x3) and ANDing it with Y keeps the output at 0:

Y = (x1 + x2')(x2 + x3)(x1 + x3)

**Exam tip:** The added consensus term covers the adjacent 0s that the original factors do not share.

## Dynamic hazards
A dynamic hazard produces three or more output transitions when one is expected (e.g. 0→1→0→1). It occurs in multilevel circuits when the changing variable reaches the final gate along paths with different numbers of inversions (different "inversion parity"), so different paths turn on and off at different times.

Detection algorithm:
1. For each variable, trace all paths from its source to the output.
2. Count the number of inversions along each path.
3. If paths with both even and odd inversion parity exist, a dynamic hazard is possible.

Removal: redesign so each variable has a single path or equal inversion parity on all paths, or add redundant gates so only one path changes at a time.

**Exam tip:** A two-level SOP circuit can have static-1 but not dynamic hazards; dynamic hazards require at least three levels.

## Hazard-free design
- Cover every pair of adjacent 1s with at least one common product term (SOP).
- Cover every pair of adjacent 0s with at least one common sum term (POS).
- In multilevel designs, avoid reconvergent fan-out with unequal inversion parity, or add redundant consensus terms.
- Keep transitions single-input in asynchronous circuits.
- Use hazard-free state assignments and, where possible, register outputs to mask glitches.

**Exam tip:** Hazards matter most in asynchronous circuits because a glitch can latch a wrong state; synchronous circuits are usually protected by the clock period.

## Quick self-check
1. What causes a static-1 hazard?
   A: Two adjacent 1-cells covered by different product terms with a variable complemented in one and not the other, combined with unequal gate delays.
2. How do you remove a static-0 hazard in a POS circuit?
   A: Add the consensus sum term covering the adjacent 0-cells.
3. When can a dynamic hazard occur?
   A: In multilevel circuits when a variable reaches the output through paths of different inversion parity.
