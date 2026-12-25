# Automated Verification (CST342) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the Symbolic Analysis Laboratory (SAL), a toolset for specifying concurrent systems and verifying them with model checkers. It covers the SAL expression, transition and module languages, contexts, and classic specification examples.

## Introduction to SAL
SAL is a framework for formal specification and verification, developed at SRI International. Its components include the SAL specification language and several model checkers (symbolic, bounded, infinite-state) that check temporal properties over SAL specifications. SAL models systems as collections of modules with guarded transitions, supports composition and parameterization, and can be interfaced with theorem provers. It is used to verify protocols, controllers and concurrent algorithms.

## The Expression Language
Expressions are typed terms over Booleans, naturals, integers, reals and enumerated types.
- Literals, variables, arithmetic (+ - * div mod), comparisons (< <= = /= >= >), Boolean connectives (and or not => <=>), and conditionals (if ... then ... else ...).
- Functions and predicates can be declared and applied; arrays and records give structured data.
- Types can be declared explicitly or inferred (type : type).
**Exam tip:** In SAL, `=` is equality and `:=` is assignment; guard expressions in transitions must be Boolean.

## The Transition Language
A transition describes how a module's state variables change in one step:
- Guarded commands: `guard --> assignment`, where the guard is a Boolean expression over the current state and the assignment updates state variables.
- Several guarded commands may be listed; one whose guard is true is chosen nondeterministically.
- `[]` combines alternative commands; `;` composes updates sequentially.
- Frame conditions: variables not assigned keep their value.

## The Module Language
A module encapsulates state variables, initializations and transitions:
```
module counter
  input reset : BOOLEAN
  output count : NATURAL
  initialization count = 0
  transition [
    reset --> count' = 0
    [] NOT reset --> count' = count + 1
  ]
```
Modules can be composed (e.g. with `synchronous` or `asynchronous` composition), instantiated with parameters, and combined into a context. Primed variables (`count'`) refer to the next state.

## SAL Contexts
A context is the top-level container: it declares types, constants, module instances and the assertions to verify. A typical context instantiates the modules, composes them, and states properties in temporal logic (e.g. `safety: LTL G(NOT(busy1 AND busy2));`). The model checker is invoked on a context with a chosen property.

## SAL Examples
- **Mutual Exclusion:** two processes sharing a critical section, specified with a lock or turn variable, verified for the invariant that both are never inside simultaneously.
- **Peterson's Protocol:** a classic two-process mutual-exclusion algorithm using flag[] and turn; SAL can verify mutual exclusion and (under fairness) eventual entry.
- **Synchronous Bus Arbiter:** multiple masters request a shared bus and an arbiter grants it to one at a time; the key property is at most one grant per cycle plus eventual service.
- **Bounded Bakery Protocol:** the bakery algorithm with a bounded ticket range; the bound can break the algorithm, which is exactly what verification reveals.
- **Bakery Protocol:** Lamport's ticket-based mutual-exclusion protocol for n processes; unbounded numbers make it correct but harder to model finitely.
- **Traffic Signalling System:** a controller for traffic lights; properties include "never both directions green".
**Exam tip:** For each example be able to state the model's state variables, the safety invariant and the liveness property under fairness.

## Quick self-check
1. What are the three SAL languages? - Expression, transition and module languages.
2. What is a SAL context? - The top-level container declaring types, module instances and properties.
3. Which property is central for mutual exclusion examples? - Safety: never both processes in the critical section; liveness: a waiting process eventually enters (under fairness).
