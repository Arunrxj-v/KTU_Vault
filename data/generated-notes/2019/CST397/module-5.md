# Principles of Model Checking (CST397) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the earlier theory to a concrete tool: the Symbolic Analysis Laboratory (SAL). It introduces SAL's language – expressions, transitions, modules and contexts – and then walks through classic protocol examples that are specified and verified in SAL.

## Introduction to SAL
- SAL (Symbolic Analysis Laboratory) is a framework for specifying concurrent and reactive systems and verifying them with a range of back-end checkers.
- The workflow is: write a SAL specification, state properties (invariants, temporal claims), and run a model checker (e.g. symbolic or bounded) or a simulator against it.
- SAL is based on a rich typed expression language, with modules for state machines and contexts for composing specifications.
**Exam tip:** Understand SAL as a specification language plus a tool set, not a single algorithm.

## The expression language
- Typed functional expressions: booleans, naturals, integers, enumerations, records, tuples, arrays and functions.
- Operators include arithmetic, comparison, logical connectives, conditionals (IF … THEN … ELSE), and quantifiers.
- Expressions are side-effect free; the state of a system is described by values of declared variables.

## The transition language
- Describes how state changes: guarded commands ([] guard --> update), assignments, and the initial-state predicate (INITIALIZATION).
- A transition relation is written as a set of guarded commands, exactly like the "data-dependent systems" of Module 1.

## The module language
- Modules encapsulate state variables, initialisation, transitions, and can be composed in parallel (synchronous or asynchronous composition).
- A module can be instantiated and reused; the composition of modules defines the global state space as the product of the components' states.

## SAL contexts
- A context collects type declarations, constants, modules and the properties to be checked.
- It is the unit of compilation for the checker, allowing the same module to be verified under different assumptions or with different checkers.

## SAL examples
- **Mutual exclusion:** a generic protocol ensuring at most one process is in its critical section – the archetypal safety property, checked as an invariant.
- **Peterson's protocol:** a two-process mutual-exclusion algorithm using flag and turn variables; both safety (exclusion) and liveness (starvation freedom) are checked.
- **Synchronous bus arbiter:** a hardware-style arbiter that grants the bus to one requester at a time – modelled as a finite-state machine, checked for mutual exclusion and grant correctness.
- **Bounded Bakery protocol:** a simplified version of Lamport's bakery algorithm with a bounded ticket counter, where the bound can break the algorithm – a good demonstration of how abstraction interacts with correctness.
- **Bakery protocol:** the full ticket-based mutual exclusion algorithm, correct for unbounded tickets; verified for exclusion and eventual progress.
- **Simpson's protocol:** a four-slot data-sharing protocol; examples of invariants and liveness checks.
- **Stack:** a data-structure example showing that SAL handles data-dependent systems with arrays and pointers.

**Exam tip:** For each example, know which property it illustrates: safety (mutual exclusion) vs liveness (starvation freedom), and how the model is expressed with modules and guarded commands.

## Quick self-check
1. What are the two main parts of a SAL specification? *Modules (state and transitions) collected in a context, plus properties to verify.*
2. How is a transition relation written in SAL? *As a set of guarded commands.*
3. Why is the bounded bakery protocol interesting? *The bound can invalidate the algorithm, illustrating the danger of unverified abstraction.*
