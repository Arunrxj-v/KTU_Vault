# Formal Languages And Automata Theory (CST301) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces pushdown automata - finite automata equipped with a stack - in both nondeterministic and deterministic forms, states their equivalence with context-free grammars, and provides the pumping lemma and closure properties used to analyse context-free languages.

## Nondeterministic Pushdown Automata (PDA)
A PDA is a 6-tuple M = (Q, Σ, Γ, δ, q0, Z0, F) where Γ is the stack alphabet and Z0 the initial stack symbol:
- δ: Q × (Σ ∪ {ε}) × Γ → 2^(Q × Γ*) - from a state, input symbol (or ε) and stack top, it may move to many (state, stack string) pairs.
- One move: read input (or not), pop the top symbol, push a string (possibly ε) onto the stack.
- **Acceptance by final state:** a run ends in F (stack irrelevant). **Acceptance by empty stack:** the stack empties. The two modes can be converted into each other.
- Configuration: (state, remaining input, stack contents); the initial one is (q0, w, Z0).
- A PDA recognises exactly the context-free languages - deterministic PDAs are weaker.

**Exam tip:** For "design a PDA for a^n b^n", push one symbol for each a, pop for each b, accept when the stack returns to Z0.

## Deterministic Pushdown Automata (DPDA)
A DPDA has at most one possible move at every step: δ(q, a, Z) is a singleton, and the ε-move is allowed only when no input-consuming move exists (so no choice between them).
- DPDAs accept the **deterministic context-free languages** - a proper subset of the CFLs (e.g. {ww^R} is not deterministic).
- Deterministic CFLs are exactly those with LR(k) grammars, which is why practical compilers use deterministic parsing (LL/LR) rather than full nondeterminism.
- DPDAs are closed under complement in the acceptance-by-final-state model, unlike general CFGs.

## Equivalence of PDAs and CFGs
**CFG → PDA:** simulate leftmost derivations on the stack - initialise the stack with S; when a variable is on top, nondeterministically replace it by the right side of one of its productions; when a terminal is on top, match it against the input and pop.
- Formally: Q = {q0, qf}, stack alphabet V ∪ T ∪ {Z0}, and productions A → α become δ(q, ε, A) ∋ (q, α).

**PDA → CFG:** the informal construction defines variables [p A q] meaning "from state p with A on top, reach state q with A popped", and productions mirror stack operations.

(Full proof is not required; know the direction CFG → PDA well.)

## Pumping Lemma for Context-Free Languages
If L is context-free, there is a pumping length p such that every w ∈ L with |w| ≥ p can be written w = uvxyz with:
- |vxy| ≤ p,
- |vx| ≥ 1,
- uv^i x y^i z ∈ L for every i ≥ 0.

The idea: a long derivation must repeat a variable, and that subtree can be repeated or cut. Use it to prove non-context-freeness - e.g. L = {a^n b^n c^n}: take w = a^p b^p c^p and check that all possible split positions produce some i where counts differ.
- The lemma is necessary, not sufficient; failure of the pumping property proves non-CF, satisfaction proves nothing.

## Closure Properties of Context-Free Languages
CFLs are closed under:
- **union, concatenation, Kleene star** (combine grammars with a new start symbol),
- **homomorphism** (substitute strings for terminals),
- **reversal** (reverse all productions).

CFLs are **not** closed under:
- **intersection** ({a^n b^n c^m} ∩ {a^n b^m c^m} = {a^n b^n c^n} is not CF),
- **complement** (if closed under both, intersection would be closed, by De Morgan),
- **difference**.

They *are* closed under intersection with a regular language (run the DFA alongside the grammar) - a very useful trick in proofs.

## Quick self-check
1. **What does a PDA add to a finite automaton?** - A stack - unbounded last-in-first-out memory, which is what makes context-free recognition possible.
2. **Are all CFLs accepted by a DPDA?** - No - DPDAs accept only the deterministic CFLs, a proper subset.
3. **In the CFL pumping lemma, which piece of w is bounded?** - |vxy| ≤ p, with |vx| ≥ 1.
