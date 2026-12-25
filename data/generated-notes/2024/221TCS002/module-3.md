# Foundations Of Computer Science (221TCS002) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
What can be computed automatically, with which machine models, and at what cost - from finite automata to NP-completeness.
## Finite automata and regular languages
A DFA is a 5-tuple (states, alphabet, transition function, start state, accepting states). NFAs allow several moves and epsilon transitions; subset construction converts an NFA to an equivalent DFA. Regular expressions denote exactly the regular languages, which are closed under union, intersection and complementation.
The pumping lemma proves non-regularity: {a^n b^n | n >= 0} is not regular because pumping the a's cannot keep the counts balanced. Applications include lexical analysis and pattern matching.
## Grammars and pushdown automata
Context-free grammars (V, T, P, S) generate languages through derivations and parse trees; ambiguity means two distinct parse trees for one string. Chomsky normal form enables the CYK parsing algorithm. Pushdown automata recognise exactly the context-free languages, and a pumping lemma exists for CFLs too. These models underlie compilers and parsers.
## Turing machines and computability
A Turing machine has a tape, a head and a transition function; multi-tape and nondeterministic variants have the same power. The Church-Turing thesis states that every effectively computable function is Turing computable.
Some languages are undecidable: the halting problem is undecidable by diagonalization, and Rice's theorem says any non-trivial semantic property of programs is undecidable. Reductions transfer undecidability between problems.
**Exam tip:** To prove a new problem undecidable, reduce a known undecidable problem (usually halting) *to* it - if you could solve the new problem you could solve the old one. The direction is the most common mistake.
## Complexity theory
Time and space classes are defined with asymptotic notation. P contains problems solvable in polynomial time; NP contains those with polynomial-time verifiable witnesses. The Cook-Levin theorem shows SAT is NP-complete. NP-hardness is shown by polynomial-time reduction from a known NP-complete problem (3-SAT, clique, vertex cover, travelling salesman). Also co-NP, PSPACE, and approximation for intractable problems.
## Quick self-check
1. Why is {a^n b^n} not regular? - The pumping lemma: repeating part of the a-block breaks the balance with b's.
2. State the Church-Turing thesis. - Every effectively computable function can be computed by a Turing machine.
3. What does NP-complete mean? - It belongs to NP and every NP problem reduces to it in polynomial time.
