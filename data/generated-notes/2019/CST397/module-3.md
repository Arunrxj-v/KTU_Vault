# Principles of Model Checking (CST397) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module generalises safety checking with automata: regular safety properties are recognised by finite automata over bad prefixes, and ω-regular properties are recognised by automata over infinite words. It then presents the product construction and the nested depth-first search algorithm used to verify them.

## Regular safety properties
- A **regular safety property** is a safety property whose set of bad prefixes (finite words that already violate it) forms a regular language.
- Such a property can be represented by a finite automaton A over 2^AP that accepts exactly the bad prefixes.
- Example: "between every request and the next grant there is no second request" can be encoded by a small DFA with a trap accepting state.

## Verifying regular safety properties
1. Build a DFA A for the bad prefixes (accepting states mark violations).
2. Construct the product TS ⊗ A: states (s, q), transitions follow both TS transitions and A on L(s).
3. Search the product for a reachable state (s, q) with q accepting.
4. If found, the path to it is a counterexample; if not, the property holds.
**Exam tip:** The product with the automaton turns a property check into a reachability check.

## Automata on infinite words
- **ω-regular languages and properties:** languages of infinite words recognised by ω-automata, closed under union, intersection and complementation (the latter is non-trivial for Büchi automata).
- **Nondeterministic Büchi automaton (NBA):** an automaton over infinite words with a set F of accepting states; a run is accepting if some state in F occurs infinitely often.
- **Deterministic Büchi automaton (DBA):** the same with a deterministic transition function – DBAs are strictly weaker than NBAs for expressiveness.
- **Generalised Büchi automata (definitions only):** several accepting sets F₁…Fₖ, where each must be visited infinitely often.
**Exam tip:** Büchi acceptance = "visit an accepting state infinitely often", not "reach it once".

## Model checking ω-regular properties
- A persistence property says that from some point on a condition always holds: ◇□p. Its complement is "p fails infinitely often", which is a Büchi acceptance condition on the product.
- The product TS ⊗ A reduces the question to whether it has an accepting run – i.e. a reachable cycle through an accepting state.
- **Nested depth-first search (nested DFS):** a first DFS identifies accepting states; a second (nested) DFS from each accepting state searches for a cycle returning to it. If the nested search reaches the start state again, a counterexample lasso is reported.
- Nested DFS runs in linear time in the product size and needs little memory.
**Exam tip:** Be able to sketch nested DFS: outer DFS for accepting states, inner DFS for a cycle back to the accepting state.

## Quick self-check
1. What language does the automaton for a regular safety property recognise? *The bad prefixes that already violate the property.*
2. What is Büchi acceptance? *An accepting state is visited infinitely often.*
3. What does nested DFS search for? *A reachable cycle through an accepting state.*
