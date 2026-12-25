# Principles of Model Checking (CST397) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from system models to the properties they must satisfy. It defines linear-time behaviour through paths and traces, introduces linear-time (LT) properties, and classifies them into safety and liveness properties. It ends with the fairness assumptions needed to rule out unrealistic executions.

## Deadlock
- A deadlock is a state where a process set cannot continue because each waits for another – in the TS, a terminal state reached in a situation where further progress was expected.
- Detecting deadlocks reduces to searching for reachable terminal states.
**Exam tip:** Deadlock freedom is a safety-like property expressible as "no reachable terminal state".

## Linear-time behaviour
- **Path:** an infinite sequence s₀s₁s₂… of states with sᵢ → sᵢ₊₁.
- **Path fragment:** a finite or infinite sequence of states connected by transitions; a maximal fragment is infinite or ends in a terminal state; an initial fragment starts in an initial state.
- The **state graph** is the TS viewed as a directed graph; a path is a walk in it.
- Linear-time behaviour looks only at the sequence of states (and labels), ignoring branching choices.

## Traces
- A **trace** is the sequence of atomic-proposition sets along a path: L(s₀)L(s₁)…
- A **trace fragment** is the corresponding finite sequence.
- Two states are trace-equivalent if they produce the same set of traces.

## Linear-time properties
- An **LT property** is a set of infinite traces over AP.
- **Satisfaction relation:** TS ⊨ P if every trace of TS (from initial states) belongs to P.
- Trace equivalence respects LT properties: if TS₁ and TS₂ have the same traces, they satisfy the same LT properties.
**Exam tip:** LT properties cannot distinguish deadlocks that branch differently – they only see traces.

## Safety properties and invariants
- **Safety property:** "nothing bad happens" – every violating trace has a finite prefix that already violates it.
- **Invariant:** a condition that holds in all reachable states (e.g. mutual exclusion). Invariants are a special case of safety properties.
- Safety properties are verified by checking reachable states for the bad condition; trace equivalence preserves them.

## Liveness properties
- **Liveness property:** "something good eventually happens" – every finite prefix can be extended to a trace satisfying it.
- **Safety vs liveness:** safety forbids a finite bad prefix; liveness requires eventual progress and cannot be violated by a finite execution. Every LT property is an intersection of a safety and a liveness property.
**Exam tip:** Classic examples: "no two processes in the critical section" (safety), "every request is eventually served" (liveness).

## Fairness
Fairness rules out executions where a process is forever enabled but never runs.
- **Unconditional fairness:** every process is executed infinitely often.
- **Weak fairness:** a process continuously enabled from some point is executed infinitely often.
- **Strong fairness:** a process enabled infinitely often is executed infinitely often.
- **Fairness strategies:** assumptions imposed on the executions considered (e.g. only fair paths).
- **Fairness and safety:** adding fairness can only remove executions, so safety properties that hold remain valid; fairness mainly matters for liveness.
**Exam tip:** Compare weak (always enabled) with strong (infinitely often enabled) fairness – a standard definition question.

## Quick self-check
1. What is a trace? *The sequence of sets of atomic propositions along an execution path.*
2. Give an example of a safety property. *Mutual exclusion – no two processes are in the critical section at once.*
3. What is the difference between weak and strong fairness? *Weak requires continuous enablement, strong only requires enablement infinitely often.*
