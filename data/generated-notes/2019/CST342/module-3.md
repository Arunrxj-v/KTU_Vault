# Automated Verification (CST342) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats regular and ⍵-regular properties: model checking regular safety properties with finite automata, Büchi automata on infinite words, and the model checking of persistence properties by a product construction with the nested depth-first search algorithm.

## Regular Safety Properties
A **regular safety property** is a safety property whose set of bad finite prefixes forms a regular language, recognisable by a finite automaton (NFA/DFA).
- Idea: "nothing bad happens" means no finite prefix of a trace belongs to the bad-prefix language.
- Examples: "the lock is never acquired twice" (bad prefix = a word containing acquire-acquire), "a message is never sent before it is prepared".
- Because safety properties are prefix-closed in their good words, a finite automaton that accepts bad prefixes fully captures the property.
**Exam tip:** To prove a property is regular safety, give the bad-prefix automaton - that is usually the whole answer.

## Verifying Regular Safety Properties
Algorithm:
1. Build a DFA A for the bad prefixes (A accepts exactly the violating prefixes).
2. Form the product TS ⊗ A, tracking system state and automaton state.
3. Search the product's reachable states for one whose automaton state is accepting.
4. If an accepting state is reachable, the path to it is a counterexample; otherwise TS satisfies the property.
Complexity is linear in the size of the product: O(|TS| · |A|). This is the standard invariant-checking pattern from Module 2, with an automaton replacing a simple state predicate.

## Automata on Infinite Words: ⍵-Regular Languages
An **⍵-regular language** is a set of infinite words accepted by a finite automaton with an acceptance condition that refers to states visited infinitely often.
- **⍵-regular properties** are those expressible as ⍵-regular languages over 2^AP; they include safety, liveness, persistence and fairness properties.
- Regular languages on finite words are recognised by NFAs/DFAs; on infinite words the acceptance condition must handle the fact that a run never ends.

## Nondeterministic Büchi Automata (NBA)
An NBA is a tuple (Q, Σ, δ, Q₀, F) with a transition relation δ and accepting set F.
- A run is accepting iff some state in F occurs infinitely often.
- NBAs are closed under union and intersection, and recognise exactly the ⍵-regular languages.
- Nonemptiness: "is there an accepting run?" reduces to finding a reachable accepting state that can reach itself through a cycle - a graph search.

## Deterministic Büchi Automata (DBA)
A DBA has a deterministic transition function. Its accepting runs must visit F infinitely often.
- DBAs are strictly less expressive than NBAs: some ⍵-regular languages have no DBA.
- Deterministic automata with more expressive acceptance conditions (Rabin, parity) are used instead in practice.
**Exam tip:** Know that every DBA is an NBA but not conversely; determinisation on infinite words needs more than Büchi acceptance.

## Generalised Büchi Automata (Definitions Only)
A generalised Büchi automaton (GBA) has several accepting sets F₁, ..., Fₖ; a run is accepting iff each Fᵢ is visited infinitely often. Any GBA can be converted to an NBA (e.g. by a counter construction tracking which Fᵢ is currently satisfied), which is why they are convenient for translating LTL and ⍵-regular expressions.

## Model Checking ⍵-Regular Properties: Persistence and Product
- A **persistence property** says "eventually forever ¬φ" - once a condition ceases to hold, it never holds again. It is a common liveness pattern (e.g. "once the process terminates, it stays terminated").
- Model checking: construct the product TS ⊗ A of the system with an automaton for the property, then check for accepting runs (a reachable accepting state lying on a cycle).
- Equivalently, look for a reachable state from which the "bad" condition can recur forever.

## Nested Depth-First Search (NDFS)
An efficient algorithm for emptiness of the product with a Büchi automaton, avoiding explicit SCC computation:
1. Run a first DFS from the initial states, pushing states on a stack and marking them visited; when an accepting state is found, start a nested DFS from it.
2. The nested DFS searches for a cycle back to that accepting state, staying within states already visited in the outer DFS; if it reaches the accepting state again, an accepting run exists.
3. If the nested search fails, resume the outer DFS.
NDFS runs in linear time O(|V| + |E|) and produces a counterexample (lasso-shaped path) when a cycle is found.

## Quick self-check
1. How is a regular safety property verified? - Build the bad-prefix automaton, take the product with the system, and search for a reachable accepting state.
2. What is the acceptance condition of an NBA? - Some accepting state is visited infinitely often.
3. What does nested DFS decide? - Emptiness of a Büchi automaton, i.e. whether an accepting run exists.
