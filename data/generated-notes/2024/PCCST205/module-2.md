# Discrete Mathematics (PCCST205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module formalises mathematical reasoning. It covers propositional logic and equivalences, predicates and quantifiers, rules of inference, standard proof techniques and the pigeonhole principle - the toolkit used to justify everything that follows.

## Propositional logic and its applications
A proposition is a statement that is either true or false; compound propositions are built with ¬, ∧, ∨, →, ↔.
- Truth tables enumerate all combinations: p→q is false only when p is true and q is false.
- Applications: formalising specifications, circuit design, and checking the consistency of system requirements.
- Tautology (always true), contradiction (always false), contingency (depends on values).
**Exam tip:** Translate an English sentence into symbols carefully - "only if" means q→p, "unless" means ¬p→q.

## Propositional equivalences
Two propositions are equivalent when their truth tables coincide (p ⇔ q when p↔q is a tautology).
- Key laws: p→q ≡ ¬p∨q; ¬(p∧q) ≡ ¬p∨¬q; De Morgan, distributive, absorption, implication and double negation laws.
- p↔q ≡ (p→q)∧(q→p).
- Equivalences let you simplify formulas without truth tables.
**Exam tip:** Show each simplification step by naming the law used - marks are usually for the steps, not the result.

## Predicates, quantifiers and nested quantifiers
A predicate P(x) becomes a proposition when x is bound or replaced by a value; quantifiers express scope: ∀x P(x) (all) and ∃x P(x) (some).
- Domain (universe) matters: the same formula can change truth value with the domain.
- Negation: ¬∀x P(x) ≡ ∃x ¬P(x); ¬∃x P(x) ≡ ∀x ¬P(x).
- Nested quantifiers: ∀x∃y P(x,y) is generally different from ∃y∀x P(x,y) - order changes meaning ("every student has some advisor" vs "some advisor serves every student").
**Exam tip:** Practise negating nested statements; it is a very common short question.

## Rules of inference
Valid argument forms derive conclusions from premises:
- Modus ponens: p→q, p ⊢ q; modus tollens: p→q, ¬q ⊢ ¬p.
- Hypothetical syllogism, disjunctive syllogism, addition, simplification, conjunction, resolution.
- A fallacious argument may use the converse (affirming the consequent) - invalid.
**Exam tip:** When checking validity, name the rule used for each step or give a truth-table counterexample.

## Introduction to proofs and methods of proof
A theorem is a statement proved true; proofs are chains of valid deductions.
- **Direct proof:** assume p, derive q (e.g., if n is odd, n² is odd: n = 2k+1 ⇒ n² = 2(2k²+2k)+1).
- **Indirect proof (contraposition):** prove ¬q → ¬p to establish p→q.
- **Proof by contradiction:** assume the negation and derive a falsehood (e.g., √2 is irrational).
- **Proof by counterexample:** disprove a universal claim with one case.
**Exam tip:** State the assumption, the derivation and the conclusion explicitly - graders look for the logical skeleton.

## The Pigeonhole Principle
If n items are placed in k containers, at least one container holds ⌈n/k⌉ items (n > k guarantees a repeat).
- Example: among 13 people, two share a birth month (13 into 12 months).
- Extended form: with n objects in k boxes, some box has at least ⌈n/k⌉.
- Used to prove existence, not to find the object.
**Exam tip:** Identify the "pigeons" and the "holes" - most of the marks lie in that modelling step.

## Quick self-check
1. **What is p→q equivalent to?** ¬p∨q.
2. **Negate ∀x∃y P(x,y).** ∃x∀y ¬P(x,y).
3. **State the pigeonhole principle.** Placing n items into k boxes forces some box to contain at least ⌈n/k⌉ items.
