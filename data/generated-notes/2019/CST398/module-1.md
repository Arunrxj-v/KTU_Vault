# Theory of Computability and Complexity (CST398) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the hierarchy of computational models from finite automata up to Turing machines, and classifies languages as recursive or recursively enumerable. It also introduces the universal Turing machine and two unusual but equivalent models, the enumeration machine and the two-counter machine.

## The Chomsky-style machine hierarchy
- **Finite state automata (FSA):** finite memory; recognise exactly the regular languages. No auxiliary storage.
- **Pushdown automata (PDA):** an FSA plus an unbounded stack; recognise context-free languages. The stack gives LIFO access only.
- **Linear bounded automata (LBA):** a Turing machine restricted to the input's own cells (linear tape); recognise context-sensitive languages.
- **Turing machines (TM):** an FSA plus an unbounded read/write tape; define the recursively enumerable languages and, when they always halt, the decidable ones.
**Exam tip:** The hierarchy FSA ⊊ PDA ⊊ LBA ⊊ TM is defined by increasing storage power – a common short-answer question.

## Recursive and recursively enumerable languages
- **Recursive language (decidable):** some Turing machine halts on every input, accepting exactly the strings in the language.
- **Recursively enumerable (r.e., semi-decidable):** some TM accepts exactly the strings in the language but may loop forever on strings not in it.
- Every recursive language is r.e.; the converse is false (the halting problem's language is r.e. but not recursive).
**Exam tip:** Decidable = always halts; r.e. = accepts correctly but may not halt on rejection.

## Universal Turing machine
- A Turing machine that takes the encoding of any TM M and an input w, and simulates M on w.
- Existence shows that a single machine can compute anything any TM can – the basis for the concept of a general-purpose computer.
- Its code ⟨M, w⟩ is the standard input for reductions in Module 2.

## Enumeration machine
- A machine that lists the strings of a language one after another (with an output tape).
- A language is r.e. iff it can be enumerated by some machine; this links the recogniser and generator views.
- Enumeration can repeat strings, which is why it corresponds to r.e. rather than recursive.

## Two counter machine
- A TM-like model with only two counters (each can be incremented, decremented and tested for zero) instead of a full tape.
- Two counters are enough to simulate a Turing machine, so the model is Turing-complete; with one counter it is not.
- It demonstrates that complex storage can be encoded in simple integer counters, a neat example of computational equivalence.
**Exam tip:** "Equivalence" here means equal computing power, not equal speed – complexity can differ.

## Quick self-check
1. Which languages do pushdown automata recognise? *Context-free languages.*
2. What is the difference between recursive and r.e. languages? *Recursive languages are always decided (halting) by some TM; r.e. languages are only accepted, possibly looping on non-members.*
3. Why is the two-counter machine interesting? *Two counters suffice to simulate a TM, so it is Turing-complete.*
