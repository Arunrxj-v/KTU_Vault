# Logic for Computer Science (CS367) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers propositional logic: the syntax of formulas, ambiguity and parse trees, semantics through truth tables, the notions of validity and satisfiability, and normal forms (CNF and 3CNF). It closes with the properties that a logical system is expected to have.

## Syntax and ambiguity
Formulas are built from atoms p, q, r, ... using ¬ (not), ∧ (and), ∨ (or), → (implies), ↔ (iff). The grammar is:

fml ::= p | q | ¬ fml | fml op fml, op ::= ∧ | ∨ | → | ↔

**Past KTU question:** "What is ambiguity of formulas? Explain with examples." A string such as p ∨ q ∧ r is ambiguous without precedence rules, because it could mean (p ∨ q) ∧ r or p ∨ (q ∧ r). Conventions (¬ highest, then ∧, then ∨, then →, ↔ right-associative) resolve ambiguity, and parentheses are always safe.

## Parse trees
A parse tree shows how a formula is built from the grammar: each internal node is an operator and leaves are atoms.

**Past KTU question:** "Draw the tree representation of the formula (p → (q → r)) → ((p → q) → (p → r))." Root is the main →; its left child is p → (q → r), whose right child is q → r; the right subtree is (p → q) → (p → r) with p → q and p → r as children, and each implication node has its two atom leaves.

**Past KTU question:** "Construct a derivation tree for ((p → q) → p) → p" using the production rules - the tree follows the grammar with the outer implication at the root.

## Semantics and truth tables
An interpretation v assigns T or F to each atom; it extends to formulas by the truth tables: ¬T = F; A ∧ B true only if both true; A ∨ B false only if both false; A → B false only if A true and B false; A ↔ B true when they agree.

**Past KTU question:** "Compute the truth value of (p → q) ↔ (¬q → ¬p) for I(p) = T, I(q) = F." Then p → q is F (T implies F), while ¬q → ¬p is T → F, also F. The biconditional of F and F is **T** - the formula is the contrapositive equivalence and is valid.

**Past KTU question:** "The interpretation v where v(p) = F, v(q) = T, v(r) = T. Does v satisfy (p → ¬q) ∨ ¬(r ∧ q), ((¬p ∨ ¬q) → (p ∨ r)), and ¬(¬p → ¬q) ∧ r?" Evaluate each bottom-up with the tables; the first is (F → F) ∨ ¬(T ∧ T) = T ∨ F = **T**. The second is (T ∨ F) → (F ∨ T) = T → T = **T**. The third is ¬(T → F) ∧ T = ¬F ∧ T = **T**.

**Exam tip:** to test a formula with n atoms, a 2ⁿ-row truth table decides validity and satisfiability mechanically.

## Validity and satisfiability
- **Tautology (valid):** true under every interpretation, written ⊨ A.
- **Satisfiable:** true under at least one interpretation.
- **Contradiction (unsatisfiable):** false under every interpretation.
- A is valid iff ¬A is unsatisfiable; A and B are equivalent iff A ↔ B is valid.

## Conjunctive normal form (CNF) and 3CNF
A literal is an atom or its negation; a clause is a disjunction of literals; CNF is a conjunction of clauses; 3CNF requires exactly three literals per clause.

**Past KTU question:** "Compare CNF and 3CNF representations in propositional logic." CNF is a general normal form (any formula can be converted by distributing), while 3CNF is a restricted form usable in SAT solvers and reductions: each clause has exactly three literals, achieved by padding with dummy variables (a ∨ b) ≡ (a ∨ b ∨ z) ∧ (a ∨ b ∨ ¬z). Not every CNF is 3CNF, but every CNF can be converted to an equisatisfiable 3CNF in polynomial time.

**Past KTU question:** "Convert the formula into CNF: p ∨ (¬q ∧ (r → ¬p))." Eliminate →: p ∨ (¬q ∧ (¬r ∨ ¬p)). Distribute: (p ∨ ¬q) ∧ (p ∨ ¬r ∨ ¬p). The second clause contains ¬r ∨ True and is a tautology, so the CNF is simply **(p ∨ ¬q)**.

**Past KTU question:** "Convert [(a ∨ b) ∧ (d)] into 3CNF." Pad each short clause with a dummy variable: (a ∨ b ∨ z) ∧ (a ∨ b ∨ ¬z) ∧ (d ∨ z₁ ∨ z₂) ∧ (d ∨ z₁ ∨ ¬z₂) ∧ (d ∨ ¬z₁ ∨ z₂) ∧ (d ∨ ¬z₁ ∨ ¬z₂).

**Past KTU question:** "Prove A ∧ (B ∨ C) ≡ (A ∧ B) ∨ (A ∧ C)." Either distribute and compare truth tables row by row, or note both sides are T exactly when A is true and at least one of B, C is true - proving distributivity of ∧ over ∨.

## Properties of logical systems
**Past KTU question:** "State the different properties of logical systems."
- **Soundness:** every provable formula is valid (⊢ A ⇒ ⊨ A).
- **Completeness:** every valid formula is provable (⊨ A ⇒ ⊢ A).
- **Consistency:** no formula and its negation are both provable.
- **Decidability:** an effective procedure decides theoremhood (propositional logic is decidable; first-order logic is only semi-decidable).
- **Compactness:** a set of formulas is satisfiable iff every finite subset is.

**Exam tip:** soundness and completeness are always stated as a pair; know which direction is which.

## Quick self-check
1. **Distinguish valid and satisfiable.** Answer: valid is true in every interpretation; satisfiable is true in at least one (valid implies satisfiable).
2. **What is a 3CNF clause?** Answer: a disjunction of exactly three literals.
3. **Name two properties of logical systems.** Answer: soundness and completeness (also consistency and compactness).
