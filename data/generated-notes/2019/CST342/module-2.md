# Automated Verification (CST342) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module formalises system requirements as linear-time (LT) properties over paths and traces. It covers deadlock, traces and the satisfaction relation, then the three classical property classes - safety, liveness and fairness - with definitions and examples.

## Deadlock
A **deadlock** occurs when a state has no outgoing transitions but is not intended to be final - the system can no longer proceed. In a transition system, a state s ≠ terminal-designated with Post(s) = ∅ is a deadlock.
- Detect by searching the reachable states for such states.
- In concurrent systems, deadlock often arises from circular resource waits (each process holds one resource and waits for another).
**Exam tip:** A deadlock is a reachability question - find a reachable state with no successors - so it can be checked with a simple graph search.

## Linear-Time Behavior: Paths and Path Fragments
A **path** is an infinite sequence of states s₀ s₁ s₂ ... such that sᵢ → s_{i+1} for some action.
- **Path fragment:** a finite or infinite sequence where consecutive states are connected by transitions.
- **Maximal path fragment:** infinite, or finite and ending in a terminal state.
- **Initial path fragment:** starts in s₀ ∈ I.
- A path is an initial, maximal path fragment - one complete run of the system.

## Traces and Trace Equivalence
The **trace** of a path is the sequence of observable labels: trace(s₀ s₁ ...) = L(s₀) L(s₁) ....
- **Trace fragment:** a trace of a path fragment.
- The set of traces of TS is Traces(TS) = {trace(π) | π is an initial maximal path}.
- **Trace equivalence:** two systems are trace-equivalent if they have the same set of traces. Trace equivalence abstracts away internal actions and state identity; it is coarser than bisimulation.

## LT Properties and Satisfaction
An **LT property** is a set of infinite words over 2^AP - i.e. a set of traces.
- TS satisfies P, written TS ⊨ P, iff Traces(TS) ⊆ P: every trace of the system belongs to the property.
- A **satisfaction relation** is defined accordingly, and the property is violated by any trace in Traces(TS) \ P - that trace is the counterexample.
- LT properties can be classified by the shape of their word set: safety, liveness, fairness.

## Safety Properties and Invariants
A **safety property** states that "nothing bad ever happens": every violating infinite word has a finite prefix all of whose continuations also violate the property. Equivalently, safety properties are closed under taking prefixes of bad behaviour.
- An **invariant** is a state property that holds in all reachable states.
- Checking TS ⊨ "invariant φ" reduces to verifying φ holds in every reachable state - a graph search.
- Trace equivalence preserves safety properties: trace-equivalent systems satisfy the same safety properties.
**Exam tip:** Examples - "the system never enters a critical section with two processes" is safety; "the process eventually terminates" is not.

## Liveness Properties
A **liveness property** states that "something good eventually happens": every finite word can be extended to an infinite word satisfying the property. Formally, every finite prefix has a continuation in P.
- Intuition: a violation can never be detected in finite time, since the good event might still occur later.
- Examples: "every request is eventually answered", "the algorithm eventually terminates".
**Safety vs liveness:** safety properties constrain finite prefixes (bad only if already happened); liveness properties constrain the infinite future. Every property can be decomposed as the intersection of a safety and a liveness property.

## Fairness
**Fairness** assumptions exclude unrealistic executions - those in which an action or process is enabled forever but never taken.
- **Unconditional fairness:** if an action is enabled infinitely often, it is executed infinitely often.
- **Weak fairness:** if an action is continuously enabled from some point on, it is executed infinitely often.
- **Strong fairness:** if an action is enabled infinitely often, it is executed infinitely often.
- **Fairness strategies:** how a scheduler resolves nondeterminism fairly.
- **Fairness and safety:** fairness only rules out executions; it can make a liveness property hold but never changes reachability of a state, so it does not affect safety properties.

## Quick self-check
1. What is the difference between a path and an execution? - A path need not start in an initial state; an execution is an initial, maximal path.
2. Is "never two processes in the critical section" a safety or liveness property? - Safety (an invariant).
3. State weak fairness for an action. - If it is continuously enabled from some point on, it must be executed infinitely often.
