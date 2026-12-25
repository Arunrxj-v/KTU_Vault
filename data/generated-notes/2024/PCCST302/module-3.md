# Theory of Computation (PCCST302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces pushdown automata as the machine model for context-free languages, shows NPDAs and CFGs are equivalent, and develops the standard simplifications of grammars (useless, epsilon and unit productions, Chomsky and Greibach normal forms). It ends with the properties of context-free languages, including the pumping lemma and closure results.

## Pushdown automata
A PDA is a 7-tuple M = (Q, Σ, Γ, δ, q0, z, F): states Q, input alphabet Σ, stack alphabet Γ, transition function δ, start state q0, initial stack symbol z and accepting states F.
- In one move a PDA reads the next input symbol (or ε), pops the top stack symbol, pushes a string, and changes state: δ(q, a, X) = {(p, γ)}.
- **DPDA:** at most one move for each (state, input, stack top) situation; **NPDA:** a set of moves is allowed, with nondeterministic guesses.
- Acceptance can be by final state, by empty stack, or both; the three conventions are interchangeable for NPDAs.
- Examples: a^n b^n, balanced parentheses, palindromes over {a, b} (guess the middle, then match).
- Deterministic PDAs are strictly weaker than nondeterministic ones: DPDAs accept only deterministic CFLs.

## Equivalence of NPDAs and CFGs
- **CFG to NPDA:** simulate a leftmost derivation on the stack; push the start symbol, repeatedly replace the top nonterminal by the right side of a production, and match terminals against the input.
- **NPDA to CFG:** use a grammar with nonterminals [q X r] meaning "from state q with X on top of stack, go to state r", and write productions that capture the stack behaviour of each move.
- Proofs are not expected, but the constructions should be understood and convertible both ways.

## Simplification of context-free grammars
- **Useless symbols and productions:** a symbol is useful if it is generating (derives some terminal string) and reachable from S; remove all others.
- **Eliminating ε-productions:** find nullable variables; replace A → α by all variants with some nullable symbols deleted, keeping A → ε only if A is nullable and needed (and never for S if ε ∈ L).
- **Eliminating unit productions:** replace chains A ⇒ B by A → α for every non-unit production B → α.
- **Chomsky normal form (CNF):** every production is A → BC or A → a (possibly S → ε). Convert by introducing new nonterminals for terminals and factoring long right sides in binary steps.
- **Greibach normal form (GNF):** every production is A → aα, a terminal followed by zero or more variables.

**Exam tip:** The standard conversion order is: eliminate ε-productions, then unit productions, then useless symbols. Exam questions often ask exactly this sequence.

## Properties of context-free languages
- **Pumping lemma for CFLs:** for every CFL L there is p such that every w ∈ L with |w| ≥ p can be written w = uvxyz with |vxy| ≤ p, |vx| ≥ 1 and uv^i x y^i z ∈ L for all i ≥ 0. Proof: a long path in a parse tree of a CNF grammar repeats a nonterminal; repeating the middle subtree pumps v and x.
- **Non-CFL examples:** {a^n b^n c^n | n ≥ 0}, {ww | w ∈ {a, b}*}.
- **Closure:** CFLs are closed under union, concatenation, star, reversal and homomorphism, but not under intersection or complement (closedness of their complements is false in general). Intersection with a regular language is a CFL.
- **Decision properties:** emptiness, membership and finiteness are decidable; equivalence and ambiguity are undecidable.

## Quick self-check
1. What is the stack used for in a PDA for a^n b^n? It stores one symbol per a, then matches each b by a pop.
2. Why is DPDA weaker than NPDA? DPDAs accept only deterministic context-free languages, and some CFLs have no DPDA.
3. Which conversion comes first in grammar simplification? Eliminate ε-productions, then unit productions, then useless symbols.
