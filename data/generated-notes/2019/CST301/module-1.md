# Formal Languages And Automata Theory (CST301) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the mathematical foundation for the course: alphabets, strings and languages, then the simplest machine model, finite automata. It defines deterministic and nondeterministic finite automata, shows they are equally powerful, and connects them with regular grammars.

## Alphabets, Strings and Languages
- An **alphabet** Σ is a finite nonempty set of symbols, e.g. Σ = {a, b}.
- A **string** is a finite sequence of symbols from Σ; ε is the empty string.
- **Concatenation** joins strings: if x = ab and y = ba then xy = abba. It is associative but not commutative, with identity ε.
- |w| denotes length; w^R the reversal; w^n the n-fold repetition.
- **Languages:** a language L over Σ is any set of strings, L ⊆ Σ*. Σ* is the set of all finite strings (including ε), Σ+ excludes ε.
- Operations on languages: union, intersection, complement, concatenation (L1L2 = {xy | x∈L1, y∈L2}), Kleene star L* (zero or more repetitions), L+ (one or more).

## Deterministic Finite State Automata (DFA)
A DFA is a 5-tuple M = (Q, Σ, δ, q0, F):
- Q finite set of states, Σ input alphabet, δ: Q × Σ → Q the transition function, q0 the start state, F ⊆ Q accepting states.
- It reads input left to right, one symbol per move, deterministically; a string is accepted if the run ends in F.
- The **language accepted** L(M) = {w | δ*(q0, w) ∈ F}, where δ* extends δ to strings.
- Transition diagrams (states as circles, arrows for δ, double circle for F) and transition tables express the same machine.
- A DFA is **complete** when δ is defined for every state-symbol pair; a dead/trap state can complete a partial automaton.

**Exam tip:** Always state the 5-tuple and define δ* (δ̂) before arguing L(M) - examiners award structure marks for a correct formal definition.

## Nondeterministic Finite Automata (NFA)
An NFA is also (Q, Σ, δ, q0, F), but δ: Q × Σ → 2^Q (a set of states), and ε-transitions may be allowed.
- Several moves are possible for one input; the machine accepts if *some* path leads to F.
- It is a pure specification device - easier to build for patterns like "ends with ab" or "contains abb".
- Acceptance means there exists a run q0 → ... → qf with qf ∈ F consuming the whole string.

## Equivalence of DFA and NFA
Every NFA has an equivalent DFA (same language) - proved by **subset construction**:
- States of the DFA are subsets of NFA states (or ε-closures of subsets when ε-transitions exist).
- Start state is {q0} (its ε-closure); a subset is accepting if it contains any NFA accepting state.
- δ_D(S, a) = ∪_{q∈S} δ_N(q, a), with ε-closure applied after each move.
- The DFA may have up to 2^|Q| states; many are unreachable and can be pruned.
- DFA → NFA direction is trivial since a DFA is an NFA whose transition sets are singletons.
**Exam tip:** For a 2-3 state NFA, do the full subset construction and mark reachable subsets; unreachable subsets should be omitted.

## Regular Grammar and Equivalence of RG and DFA
A **regular grammar** is a right-linear (or left-linear) grammar where every production has the form A → aB, A → a, or A → ε (right-linear: at most one nonterminal, at the right end).
- Right-linear grammars generate exactly the regular languages.
- **RG → DFA:** nonterminals become states, terminals are the alphabet, A → aB gives δ(A, a) = B, A → a gives δ(A, a) to an accepting state, and A → ε makes A accepting; add a start symbol's state as q0.
- **DFA → RG:** state q becomes nonterminal; δ(q, a) = p gives q → ap; q ∈ F adds q → ε.
- Left-linear grammars are equivalent too (reverse the language argument).

## Quick self-check
1. **Is every NFA language also a DFA language?** - Yes - subset construction converts any NFA to an equivalent DFA.
2. **What is L* for L = {a}?** - {ε, a, aa, aaa, ...} - all strings of a's, including the empty string.
3. **What production forms define a right-linear grammar?** - A → aB, A → a, A → ε - at most one nonterminal, always at the right end.
