# Formal Languages And Automata Theory (CST301) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module characterises regular languages through Myhill-Nerode relations and then moves to context-free grammars: their representation of languages, derivation trees, ambiguity, and normal forms. The Myhill-Nerode theorem gives an exact criterion for regularity; CFGs start the study of the next class in the Chomsky hierarchy.

## Myhill-Nerode Relations (MNR)
For a language L ⊆ Σ* and states of a DFA, define strings x, y as **indistinguishable** (x ≡_L y) when for every z ∈ Σ*: xz ∈ L ⇔ yz ∈ L. This relation is:
- **Right-invariant:** x ≡_L y implies xa ≡_L ya for every a.
- **Refining:** it distinguishes final from non-final situations - ε ∈ L separates all x ∈ L from x ∉ L.
- An MNR for L is any equivalence relation ≡ that is right-invariant with respect to L, like the DFA-state relation p ~ q.

The equivalence classes of ≡_L are exactly the states of the minimal DFA: [x] leads to [y] under a when xa ≡_L y. Membership is well-defined: xz ∈ L depends only on the class of x.

## Myhill-Nerode Theorem (MNT)
**Statement:** L is regular iff ≡_L has finitely many equivalence classes. In that case the number of classes equals the number of states of the minimal DFA.

(Proof not required for the exam, but the idea: finitely many classes → build the class automaton; a DFA with n states → at most n classes.)

**Applications of MNT:**
- **Proving non-regularity:** exhibit infinitely many pairwise distinguishable strings. For L = {a^n b^n}, the strings a^i are pairwise distinguishable (a^i b^i ∈ L but a^j b^i ∉ L for j ≠ i), so ≡_L has infinitely many classes and L is not regular.
- **Minimisation:** the minimal DFA is the quotient of any DFA by ≡_L.
- **Uniqueness:** the minimal DFA is unique up to isomorphism.

**Exam tip:** The clean non-regularity proof via MNT: choose an infinite family {w_i}, show for i ≠ j some z separates them, conclude infinitely many classes.

## Context-Free Grammar (CFG)
A CFG is a 4-tuple G = (V, T, P, S): variables (nonterminals), terminals, productions A → α with A ∈ V and α ∈ (V ∪ T)*, and start symbol S ∈ V.
- **Derivations:** S ⇒ α1 ⇒ α2 ⇒ ... ⇒ w, using one production at each step; w is generated if S ⇒* w.
- The language is L(G) = {w ∈ T* | S ⇒* w}.
- **Conventions:** capital letters for variables, lowercase for terminals.
- **Example:** S → aSb | ε generates {a^n b^n | n ≥ 0}.
- A language is context-free if some CFG generates it.

**Representation (with correctness proof):** to show a grammar G represents L, prove L(G) ⊆ L (every generated string has the property, usually by induction on derivation length) and L ⊆ L(G) (every string of L is derivable, usually by constructing a derivation).

## Derivation Trees and Ambiguity
A **derivation tree** (parse tree) pictures a derivation: internal nodes are variables, leaves are terminals, and each node's children spell the right side of a production.
- **Leftmost/rightmost derivations** expand the leftmost (rightmost) variable first; each derivation tree corresponds to exactly one leftmost and one rightmost derivation.
- **Ambiguous grammar:** some string has two distinct derivation trees (equivalently, two distinct leftmost derivations).
- Ambiguity is a property of the grammar, not necessarily the language - an inherently ambiguous CFL has every CFG ambiguous.
- **Example:** E → E + E | E * E | id is ambiguous for 2 + 3 * 4; precedence levels remove the ambiguity.
- Ambiguity matters for compilers because a parse tree should determine meaning uniquely.

## Normal Forms for CFGs
Normal forms restrict production shapes without changing the generated language.
- **Chomsky Normal Form (CNF):** every production is A → BC (two variables) or A → a (one terminal); ε allowed only if S → ε and S never appears on a right side.
  - Conversion: eliminate ε-productions, unit productions A → B, and useless symbols; introduce new variables for long right sides and terminals.
- **Greibach Normal Form (GNF):** every production A → aα - a terminal first, followed by any number of variables. GNF implies each derivation consumes exactly one input symbol per step and is used to convert CFGs to PDAs.
- Both are equivalent to the original grammar (same language), and both are prerequisites for standard parsing algorithms (e.g. CYK needs CNF).

## Quick self-check
1. **When is a CFG ambiguous?** - When some string in its language has two or more distinct parse trees.
2. **What does MNT say about the minimal DFA?** - Its states are exactly the equivalence classes of ≡_L, so it is unique up to renaming.
3. **What is the shape of every CNF production?** - A → BC or A → a, with at most one ε-production for the start symbol.
