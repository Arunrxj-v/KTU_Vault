# Theory of Computation (PCCST302) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module motivates computability through simple machines, fixes the vocabulary of formal languages (alphabets, strings, languages), and develops finite automata: determinism, nondeterminism, epsilon transitions, subset construction, minimization and applications.

## Why study computability
- Some problems have no algorithmic solution; automata theory gives the precise language to separate solvable from unsolvable.
- Informal notions such as "machine" or "computes" must be replaced by mathematical models (automata, grammars) before anything can be proved about them.
- Even tiny devices show the idea: a switch has two states, and a vending machine moves between idle, coin-inserted and dispensing states on inputs.
- The models form a hierarchy of increasing power: finite automata, pushdown automata, linear bounded automata, Turing machines.

## Alphabets, strings and languages
- An **alphabet** Σ is a finite, non-empty set of symbols, e.g. Σ = {a, b}. A **string** is a finite sequence of symbols from Σ; ε is the empty string.
- Σ* is the set of all finite strings including ε, and Σ+ = Σ* - {ε}. Length is |w|, reversal is w^R, and w^n is n-fold concatenation.
- Operations: concatenation (associative, identity ε, not commutative), union, intersection, complement, and the Kleene star L* (zero or more copies) and L+ (one or more copies).
- A **language** L over Σ is any subset L ⊆ Σ*. Most computational problems can be encoded as the language of positive instances.

**Exam tip:** Be fluent with set notation Σ*, Σ+, L* and L+; many later proofs are short set manipulations.

## Deterministic finite automata (DFA)
A DFA is a 5-tuple M = (Q, Σ, δ, q0, F): Q a finite set of states, Σ the input alphabet, δ : Q × Σ → Q the transition function, q0 ∈ Q the start state and F ⊆ Q the accepting states.
- It reads input left to right, one symbol per move, with exactly one move available; a string is accepted when the run ends in F.
- The extended transition function δ* : Q × Σ* → Q is defined by δ*(q, ε) = q and δ*(q, wa) = δ(δ*(q, w), a).
- The language accepted is L(M) = {w ∈ Σ* | δ*(q0, w) ∈ F}.
- Transition diagrams (double circle for F) and transition tables are equivalent presentations.
- A language is **regular** iff it is accepted by some DFA.

## Nondeterministic finite automata (NFA)
An NFA is also (Q, Σ, δ, q0, F), but δ : Q × Σ → 2^Q returns a set of states; an **ε-NFA** additionally allows δ : Q × (Σ ∪ {ε}) → 2^Q.
- Several moves may be possible for one input; the machine accepts if *some* path consumes the whole string and ends in F (guess-and-verify paradigm).
- NFAs are easier to design for patterns such as "contains abb".
- The ε-closure of a state is the set of states reachable using ε-transitions only; ε-transitions are eliminated by replacing each move by the closure of its targets.
- **Subset construction:** each state of the equivalent DFA is a subset of NFA states. With n NFA states this gives at most 2^n DFA states, proving NFA and DFA are equally powerful.

## DFA state minimization
- Two states are distinguishable if some string leads one to an accepting and the other to a non-accepting state; indistinguishable states can be merged.
- Table-filling or partition refinement computes the equivalence classes; the minimal DFA is unique up to renaming.

## Applications of finite automata
- **Text search:** build an automaton for a pattern and scan the document in one pass.
- **Keyword recognition:** a single automaton recognizes a finite set of keywords, the core of lexical analysis in compilers.

## Quick self-check
1. How many DFA states can an NFA with n states require at most? At most 2^n, by the subset construction.
2. What does δ* mean in a DFA? It extends δ from single symbols to whole strings.
3. Why keep ε-transitions at all? They simplify construction of NFAs; they can always be eliminated afterwards.
