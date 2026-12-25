# Discrete Mathematical Structures (MAT203) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces formal logic as the basis for mathematical argument. It covers propositional logic, truth tables, equivalence and duality, resolution proofs, and then extends reasoning to predicates and quantifiers.

## Propositional logic and truth tables
A proposition is a declarative statement with a truth value; connectives ¬, ∧, ∨, →, ↔ build compound propositions.
- Truth tables list all valuations: p→q is false only when p is true and q is false.
- Classification: tautology (all true), contradiction (all false), contingency.
- Example: (p→q) ↔ (¬p∨q) is a tautology, showing the two forms are equivalent.
**Exam tip:** Build the truth table systematically (one row per valuation) and label the final column - partial tables lose marks.

## Conditional propositions and logical equivalence
p→q (implication) has converse q→p, inverse ¬p→¬q and contrapositive ¬q→¬p.
- Only the contrapositive is equivalent to the original: p→q ≡ ¬q→¬p.
- Equivalence p ⇔ q when p↔q is a tautology.
- Useful equivalences: p→q ≡ ¬p∨q; ¬(p→q) ≡ p∧¬q.
**Exam tip:** Distinguish "if" from "only if": "p only if q" translates as p→q.

## The laws of logic
Core laws for manipulating propositions:
- Identity: p∧T ≡ p, p∨F ≡ p; Domination: p∨T ≡ T, p∧F ≡ F.
- Idempotent, commutative, associative, distributive laws.
- De Morgan: ¬(p∧q) ≡ ¬p∨¬q, ¬(p∨q) ≡ ¬p∧¬q.
- Absorption: p∨(p∧q) ≡ p; Negation: p∨¬p ≡ T.
**Exam tip:** Simplify step by step and name each law - examiners give marks for justification.

## The Principle of Duality
In Boolean logic, dual of a statement is obtained by swapping ∧↔∨ and T↔F, leaving variables and negations unchanged.
- If an identity holds, its dual also holds - no separate proof needed.
- Example: dual of p∨(p∧q) ≡ p is p∧(p∨q) ≡ p.
**Exam tip:** State the principle, then apply it to a proved identity - a quick 3-mark question.

## Resolution proofs
Resolution uses the rule (p∨q), (¬p∨r) ⊢ (q∨r) to derive empty clause □.
- Convert premises to clause form (CNF), negate the conclusion, and resolve until □ appears - then the argument is valid.
- Unit resolution (one clause is a literal) is a common special case.
**Exam tip:** Show the clause set, each resolution step with its parent clauses, and the final empty clause.

## Predicates and quantifiers
A predicate P(x) is a statement depending on variables; quantifiers bind them: ∀ (universal) and ∃ (existential).
- Negation rules: ¬∀x P(x) ≡ ∃x ¬P(x); ¬∃x P(x) ≡ ∀x ¬P(x).
- Bounded forms: ∀x (A(x) → B(x)) versus ∃x (A(x) ∧ B(x)) - using → with ∃ is a classic error.
- Quantifier order matters: ∀x∃y differs from ∃y∀x.
**Exam tip:** Translate "all/some/no" sentences into quantified formulas and negate them - very common.

## Rules of Universal Specification and Generalization
- **Universal specification (instantiation):** from ∀x P(x) infer P(c) for an arbitrary element c.
- **Universal generalization:** if P(c) holds for an arbitrary c (with no special assumptions), conclude ∀x P(x).
- **Existential specification:** from ∃x P(x) infer P(c) for some element c.
- **Existential generalization:** from P(c) infer ∃x P(x).
- Implication of quantifiers: ∀x P(x) → ∃x P(x) holds when the domain is non-empty; the converse fails.
**Exam tip:** When proving a quantified statement, explicitly say "let c be arbitrary" - the logic checker in the examiner is watching for it.

## Quick self-check
1. **What is the contrapositive of p→q?** ¬q→¬p.
2. **Negate ∀x (P(x) → Q(x)).** ∃x (P(x) ∧ ¬Q(x)).
3. **What is the dual of p∨(q∧F)?** p∧(q∨T).
