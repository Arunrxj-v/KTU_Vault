# Logic for Computer Science (CS367) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module moves from propositional to first-order logic (FOL): clausal form and Skolemisation, unification, the resolution refutation procedure, Herbrand theory, and semantic tableaux for quantified formulas. It also states the Hilbert axiomatisation of FOL.

## First-order logic syntax and semantics
FOL adds predicate symbols, function symbols, variables, constants and quantifiers ∀ (for all) and ∃ (exists). A formula is interpreted in a structure with a domain, an assignment to predicates and functions, and a variable assignment.

**Past KTU question:** "Define validity and satisfiability of first-order logic." A formula is **valid** if it is true in every interpretation (⊨ A); **satisfiable** if true in at least one interpretation; **unsatisfiable** if true in none. A is valid iff ¬A is unsatisfiable. Unlike propositional logic, there is no finite truth-table method; semi-decidability holds (validity is recursively enumerable), but validity is undecidable (Church-Turing).

## Clausal form and Skolemisation
Conversion algorithm:
1. Eliminate ↔ and →.
2. Move ¬ inwards (De Morgan, ¬∀x A → ∃x ¬A).
3. Standardise variables apart.
4. Move quantifiers left (prenex form).
5. Skolemise: an existential quantifier is replaced by a Skolem constant if it is outermost, otherwise by a Skolem function of the universally quantified variables to its left.
6. Drop the universal quantifiers.
7. Distribute ∨ over ∧ to obtain clauses.

**Past KTU question:** "Transform ∀x(P(x) → ∃y Q(y)) into clausal form." Eliminate →: ∀x(¬P(x) ∨ ∃y Q(y)). Skolemise ∃y under x: Q(f(x)). Clause: **¬P(x) ∨ Q(f(x))**.

**Past KTU question:** "Transform ∃x(¬∃y(p(y) → ∀z(q(z) → r(x)))) into clausal form using Skolem's algorithm." Push negations: ∃x∀y(p(y) ∧ ∃z(q(z) ∧ ¬r(x))). Skolemise x as constant a, z as f(y): **p(y)**, **q(f(y))**, **¬r(a)**.

**Exam tip:** Skolem functions capture the dependency of an existential choice on the universals that precede it.

## Unification
A substitution σ is a unifier of two atoms if they become identical; the most general unifier (mgu) is the simplest one.

**Unification algorithm (disagreement set):**
1. Set σ = empty.
2. Find the first position where the two expressions differ - the disagreement set.
3. If it contains a variable x and a term t not containing x, set x := t, apply it, and repeat.
4. If it contains two different function symbols or x occurs in t, fail.
5. Stop when no disagreement remains; the accumulated substitution is the mgu.

**Past KTU question:** "Write the unification algorithm" and "Check whether {p(a, x, y, z), ¬p(x, (y, a, g(b)))} is unifiable; if so find the mgu." Comparing arguments: a vs x → x := a; then x (= a) vs y → y := a; then y (= a) vs a → OK; z vs g(b) → z := g(b). Result: **mgu = {x/a, y/a, z/g(b)}** (the second term's nested structure is matched argument by argument).

## Resolution and Herbrand theory
The resolution rule: from clauses (C ∨ L) and (D ∨ ¬L′) with L and L′ unifiable by σ, infer (C ∨ D)σ. A refutation derives the empty clause □ from the negation of the formula.

**Ground resolution:** all clauses are ground; resolve on a literal and its complement. Example: {p ∨ q, ¬p, ¬q} → resolve p ∨ q with ¬p to get q; q with ¬q gives □ → unsatisfiable.

**Herbrand universe and base:** for a clause set, the Herbrand universe is the set of all ground terms built from constants and functions (a constant is added if none exists); the Herbrand base is the set of all ground atoms formed from the predicates over that universe.

**Past KTU question:** "What are Herbrand bases? Give an example for a set of clauses." For S = {p(x), ¬q(f(x))} with constant a: U = {a, f(a), f(f(a)), ...}, B = {p(a), q(a), p(f(a)), q(f(a)), ...}.

**Herbrand's theorem:** a set of clauses is unsatisfiable iff some finite set of ground instances is propositionally unsatisfiable. It justifies lifting ground resolution to the general level through unification.

**Past KTU question:** "State Herbrand's theorem. Prove the validity of ∃x∀y p(x,y) → ∀y∃x p(x,y)." Proof: assume the antecedent ∃x∀y p(x,y), so there is c with p(c,y) for all y. To refute the consequent ¬∀y∃x p(x,y), i.e. ∃y∀x ¬p(x,y), take y₀ with ¬p(x,y₀) for all x - in particular ¬p(c,y₀), contradicting p(c,y₀). Hence the implication is valid (it is a classic quantifier-swap valid formula).

**Past KTU question:** "Explain the concept of ground resolution with an example." - as above: propositional resolution on ground clauses, the level at which Herbrand's theorem is applied.

## Semantic tableaux for FOL
Add quantifier rules: a γ-formula (∀x A or ¬∃x A) may be instantiated with any ground term t already used or a fresh one; a δ-formula (∃x A or ¬∀x A) introduces a fresh constant c. A branch closes on a contradiction.

**Past KTU question:** "Construct the semantic tableaux for the negation of A: ∀x(p(x) ∨ q(x)) → (∀x p(x) ∨ ∀x q(x)); check whether A is satisfiable or valid." Negate: ∀x(p(x)∨q(x)), ¬∀x p(x), ¬∀x q(x); from the negations get ∃x ¬p(x) → ¬p(a) and ∃x ¬q(x) → ¬q(b) with fresh a, b; from the universal: p(a) ∨ q(a) and p(b) ∨ q(b). Branch on p(a) ∨ q(a): p(a) closes with ¬p(a); q(a) stays open (no ¬q(a)), and q(b) ∨ p(b) - q(b) closes with ¬q(b), p(b) open. Open branches remain, so the negation of A is satisfiable, and **A is not valid** (though it is satisfiable). The open branch gives a counter-model: p true at b only, q true at a only.

## Hilbert system for first-order logic
Axioms: A1-A3 from propositional logic, plus
- (A4) ∀x A(x) → A(t) for any term t free for x in A;
- (A5) ∀x(A → B) → (A → ∀x B) if x is not free in A.
Rules: MP and generalisation (from A infer ∀x A).

**Past KTU question:** "What are the axioms and rules of inference used in Hilbert system of first-order logic?" - as listed above.

## Quick self-check
1. **Why is Skolemisation needed?** Answer: to remove existential quantifiers so the formula becomes a set of clauses for resolution.
2. **What is an mgu?** Answer: the most general substitution that makes two expressions identical.
3. **State Herbrand's theorem.** Answer: a clause set is unsatisfiable iff a finite set of ground instances is propositionally unsatisfiable.
