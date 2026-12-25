# Digital System Design (ECT312) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Testing a digital circuit means applying inputs and observing outputs to detect manufacturing faults. This module defines fault models and test terminology, then develops the Boolean-difference and path-sensitisation methods for deriving test vectors, including the restrictions of Kohavi's algorithm.

## Faults and their classification
A fault is a physical defect (stuck-at, bridging, open, delay) or a modeled deviation from the specification.
- **Stuck-at fault:** a line permanently 0 (SA0) or 1 (SA1).
- **Bridging fault:** two lines shorted.
- **Open fault:** a broken connection.
- **Transient/intermittent faults:** temporary, often environment-driven.
- **Permanent faults:** reproducible.

**Past KTU question:** What is a fault? How are faults classified? Define fault detection, fault location, test vector, essential test vector, selective test vector and minimal complete test set. Explain the steps involved in the testing process.

Definitions to remember:
- **Fault detection:** deciding whether the circuit is faulty.
- **Fault location:** identifying which fault is present.
- **Test vector:** an input combination applied to the circuit.
- **Essential test vector:** the only vector that detects a particular fault.
- **Selective test vector:** a vector that detects one chosen fault.
- **Minimal complete test set:** the smallest set of vectors detecting all modelled faults.

**Exam tip:** Model faults → derive vectors → apply (ATE) → compare with good-machine response → diagnose.

## Boolean difference method
The Boolean difference of f with respect to xi is:

∂f/∂xi = f(xi=1) ⊕ f(xi=0)

It is 1 exactly when the output depends on xi, i.e. when the value of xi is observable at the output. A test for a SA0 fault at xi requires the condition:

xi · ∂f/∂xi = 1  → set xi = 1 and the difference = 1

For SA1: xi' · ∂f/∂xi = 1.

**Past KTU question:** Draw the logic diagram for f = (x1x2 + x1')(x3 + x2) and find the test vectors for faults at input line x1 using the Boolean difference method.

**Exam tip:** XOR f(x1=1) with f(x1=0), then AND with x1 (SA0) or x1' (SA1) and solve.

## Path sensitisation
**Past KTU question:** Explain the principle of the path sensitisation method and its advantages.

The idea: choose a path from the fault site to a primary output and set the side inputs so that the effect of the fault propagates ("sensitises") along it.
1. Exercise the fault: set the fault line to the opposite of the fault value.
2. Propagate: for each gate on the path, set side inputs to the sensitising values (AND gate: 1s; OR gate: 0s).
3. Justify: assign primary inputs to satisfy all these conditions, resolving conflicts.

Advantages: it works directly on the circuit structure and is intuitive for manual analysis; it may need backtracking and does not guarantee a test for every fault.

**Past KTU question:** For a given circuit find the test vectors for SA0/SA1 at a line using path sensitisation.

## Kohavi's algorithm
Kohavi's algorithm formalises test generation with a set of rules; it is applied to networks with restrictions, typically:
- Fan-out-free networks (or limited reconvergent fan-out).
- The network uses only AND, OR, NOT (and NAND/NOR) gates.
- The fault is a single stuck-at fault on a line.
- The faulty line must be sensitised along a unique path to the output without conflicting assignments.

**Past KTU question:** List the three restrictions imposed on networks for applying Kohavi's algorithm.

**Exam tip:** Kohavi's algorithm builds line-justification tables: for each gate output, list assignments that make it 0 or 1.

## Test set minimisation
Choosing the smallest vector set covering all faults is a set-covering problem. Design for testability adds scan chains and built-in self-test (BIST) to make testing tractable.

## Quick self-check
1. Define a test vector.
   A: An input assignment applied to a circuit to detect a fault.
2. State the Boolean difference test condition for a SA0 fault at xi.
   A: xi · ∂f/∂xi = 1.
3. What is the first step of path sensitisation?
   A: Set the faulty line to the value opposite to the stuck-at value (activate the fault), then propagate it to an output and justify the side-input values.
