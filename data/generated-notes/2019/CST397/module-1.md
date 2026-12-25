# Principles of Model Checking (CST397) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces model checking as an automated verification technique and defines the central semantic object, the transition system. It then formalises executions and reachable states, and shows how hardware circuits and data-dependent software systems are modelled as transition systems.

## System verification and model checking
Verification asks whether a system satisfies a specification. Hardware verification checks circuits and controllers; software verification checks programs and communication protocols.
- **Model checking:** an automated technique that builds a finite model of the system, explores its state space exhaustively, and checks whether a temporal property holds, returning either confirmation or a counterexample.
- **Characteristics:** fully automatic, exhaustive (checks every reachable state), produces diagnostic counterexamples, and supports both hardware and software. Its main limitation is state-space explosion – the model must be finite and small enough to explore.
**Exam tip:** Remember the three distinguishing features: automatic, exhaustive, counterexample-generating.

## Transition systems
A transition system (TS) is a tuple (S, Act, →, I, AP, L):
- S is a set of states, Act a set of actions, → ⊆ S × Act × S the transition relation, I ⊆ S the initial states, AP a set of atomic propositions, and L : S → 2^AP the labelling function.
- **Direct successors:** Post(s) = {s′ | s → s′}; **direct predecessors:** Pred(s) = {s′ | s′ → s}.
- **Terminal state:** a state with no outgoing transitions, i.e. Post(s) = ∅.
- **Deterministic transition system:** for every state and action there is at most one successor state.
**Exam tip:** Know the tuple definition and be able to draw the TS for a small circuit or protocol.

## Executions
- **Execution fragment:** a finite or infinite alternating sequence s₀ α₀ s₁ α₁ s₂ … of states and actions where each step is a transition.
- **Initial fragment:** starts in an initial state (s₀ ∈ I).
- **Maximal fragment:** an infinite fragment, or a finite one that ends in a terminal state.
- **Execution:** an initial, maximal execution fragment – the complete behaviour of the system.
- **Reachable states:** all states occurring in some execution, equivalently those reachable from I by following → repeatedly.
**Exam tip:** A deadlock is exactly a maximal finite execution ending in a terminal state that is not intended to terminate.

## Modeling hardware and software systems
- **Sequential hardware circuits:** the state is the valuation of the registers; the transition relation is determined by the combinational logic (gates) feeding the registers; a state has at most one successor, so circuits give deterministic transition systems (up to the action labels).
- **Data-dependent systems:** programs with variables are modelled by control locations plus valuations of all variables. Transitions correspond to statements guarded by conditions, so the TS is often infinite unless the data domain is bounded or abstracted.
- Abstraction (e.g. ignoring irrelevant variable values) keeps the model finite, which model checking requires.

## Quick self-check
1. What are the six components of a transition system? *States, actions, transition relation, initial states, atomic propositions and labelling.*
2. What is a maximal execution fragment? *A fragment that is infinite or ends in a terminal state.*
3. What makes a transition system deterministic? *Each state–action pair has at most one successor.*

