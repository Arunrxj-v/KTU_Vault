# Automated Verification (CST342) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces system verification and the formal model used throughout the course: transition systems. It defines states, transitions, predecessors and successors, deterministic systems, and the executions and reachable states that describe a system's behaviour.

## System Verification: Hardware and Software
Verification establishes that a system meets its specification. Two broad families:
- **Hardware verification** - checking circuits and protocols; exhaustive state exploration is feasible for many designs and equivalence checking is common.
- **Software verification** - checking programs and concurrent code; state spaces are far larger, so abstraction and testing complement formal methods.
Verification answers "did we build the system right?", as opposed to validation ("did we build the right system?").

## Model Checking
Model checking is an automated verification technique:
1. Model the system as a finite-state transition system.
2. Express the requirement as a property (temporal logic or automaton).
3. Algorithmically check whether the model satisfies the property.
- Pros: fully automatic, produces a counterexample when the property fails.
- Cons: the state-space explosion problem, and the need to build an accurate model.
**Exam tip:** Be able to state the three ingredients - model, property, decision procedure - and the counterexample output.

## Characteristics of Model Checking
Key characteristics: it is automatic, exhaustive (considers all behaviours), applicable to finite-state systems, and it returns a diagnostic trace (counterexample) on failure. Its main limitation is state-space explosion, mitigated by symbolic representation (BDD/SAT), partial-order reduction, abstraction and compositional reasoning. It is used in hardware design, protocol verification and embedded control.

## Transition Systems
A transition system TS = (S, Act, →, I, AP, L) where:
- S is a set of states,
- Act a set of actions,
- → ⊆ S × Act × S the transition relation (s --α--> s'),
- I ⊆ S the initial states,
- AP a set of atomic propositions,
- L : S → 2^AP the labelling function.
A **terminal state** has no outgoing transitions. A **deterministic** transition system has at most one initial state and, for each state and action, at most one successor; otherwise it is non-deterministic.

## Direct Predecessors and Successors
For a state s:
- **Direct successors:** Post(s) = {s' | s --α--> s' for some α}. For a set C: Post(C) = ∪_{s∈C} Post(s).
- **Direct predecessors:** Pre(s) = {s' | s' --α--> s}. For a set C: Pre(C) = ∪_{s∈C} Pre(s).
These operations are the building blocks of reachability, deadlock detection and the model-checking algorithms in later modules.

## Executions and Reachable States
- **Execution fragment:** a finite or infinite alternating sequence s₀ α₁ s₁ α₂ s₂ ... with s_{i-1} --α_i--> sᵢ.
- **Maximal fragment:** ends in a terminal state (finite) or is infinite.
- **Initial fragment:** starts in an initial state s₀ ∈ I.
- **Execution:** an initial, maximal execution fragment - a complete behaviour of the system.
- **Reachable states:** Reach(TS) = {s | s is the last state of some initial execution fragment}, computable by a breadth-first traversal from I. A state is reachable if some execution visits it; unreachable states can be ignored during verification.

## Quick self-check
1. What are the components of a transition system? - (S, Act, →, I, AP, L).
2. When is a transition system deterministic? - At most one initial state and at most one successor per state-action pair.
3. What is a maximal execution fragment? - One that is infinite or ends in a terminal state.
