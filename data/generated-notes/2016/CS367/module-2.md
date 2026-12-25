# Logic for Computer Science (CS367) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module presents deductive systems for propositional logic: the Hilbert-style axiom system with its single inference rule, the deduction theorem, and semantic tableaux as a tree-based refutation procedure.

## Hilbert system H for propositional logic
Axioms:
- (A1) A → (B → A)
- (A2) (A → (B → C)) → ((A → B) → (A → C))
- (A3) (¬B → ¬A) → (A → B)

Inference rule: **modus ponens (MP)** - from A and A → B infer B.

A proof is a finite sequence of formulas, each an axiom, a hypothesis, or the result of MP on earlier formulas; ⊢ A means A is a theorem.

**Past KTU question:** "Explain the deduction rules in Hilbert system." MP is the only primitive rule. The deduction theorem (if Γ, A ⊢ B then Γ ⊢ A → B) is the key derived rule, and hypothetical syllogism, contraposition and others are derived from A1-A3 with it.

**Past KTU question:** "Prove in Hilbert system F (A → B) → [(B → C) → (A → C)]." Sketch:
1. A → B (assumption)
2. B → C (assumption)
3. (B → C) → (A → (B → C)) (A1)
4. A → (B → C) (2, 3 MP)
5. (A → (B → C)) → ((A → B) → (A → C)) (A2)
6. (A → B) → (A → C) (4, 5 MP)
7. A → C (1, 6 MP)
8. (B → C) → (A → C) (2-7, deduction theorem)
9. (A → B) → ((B → C) → (A → C)) (1-8, deduction theorem)

**Past KTU question:** "Prove ((A → B) → A) → A in Hilbert system." This is Peirce's law. Strategy: assume (A → B) → A and derive A by contradiction. From ¬A one obtains A → B (since A → B ≡ ¬A ∨ B), then A by MP with the assumption, contradicting ¬A. Using A3 twice gives (¬A → A) → A, which closes the argument. The full formal derivation is long; the key is that A3 is exactly the classical step.

**Past KTU question:** "Prove A → B ≡ ¬(A ∧ ¬B)." Both directions use the deduction theorem: assume A and ¬B - from A → B get B by MP, contradicting ¬B, so ¬(A ∧ ¬B). Conversely assume ¬(A ∧ ¬B) and A; if ¬B then A ∧ ¬B, contradiction, so ¬¬B and hence B.

**Past KTU question:** "Prove (A → B) ∨ (B → C)." Case on B: if B holds, A → B by A1 (B → (A → B)); if ¬B, then B → C (from ¬B → (B → C), which follows from A1 and A3). Excluded middle B ∨ ¬B is a theorem, so the disjunction follows by ∨-elimination.

**Exam tip:** in Hilbert proofs, always work backwards: what is the last formula, and which MP or deduction-theorem step produces it?

## Semantic tableaux for propositional logic
A tableau expands a formula into a tree of branches; a closed branch contains a contradiction.

Expansion rules:
- A ∧ B → add both A and B to the branch.
- A ∨ B → split into branch A and branch B.
- A → B → split into ¬A and B.
- A ↔ B → split into (A ∧ B) and (¬A ∧ ¬B).
- ¬¬A → add A.
- ¬(A ∧ B) → split into ¬A and ¬B.
- ¬(A ∨ B) → add ¬A and ¬B.
- ¬(A → B) → add A and ¬B.

**Algorithm:**
1. To test satisfiability of F, start the tree with the single formula F.
2. Choose an unexpanded non-literal formula and apply its rule.
3. Close a branch (mark ×) when it contains both X and ¬X.
4. If every branch closes, F is unsatisfiable. If a branch is complete and open, F is satisfiable, and its literals define a model.
5. To test validity, apply the algorithm to ¬F: a closed tree proves validity.

**Past KTU question:** "Give an algorithm to construct semantic tableaux for Propositional Logic formula." - the procedure above is the standard answer.

**Past KTU question:** "Check the satisfiability of F = (p ∨ q) ∧ (¬p ∧ ¬q) using semantic tableaux and truth table." Tableaux: add p ∨ q, ¬p and ¬q; splitting p ∨ q gives branch p (closes with ¬p) and branch q (closes with ¬q) - all branches closed, so **unsatisfiable**. Truth table: whenever (p ∨ q) is T, at least one of p, q is T, so ¬p ∧ ¬q is F; no row makes both conjuncts T.

**Past KTU question:** "Prove the satisfiability of A = p ∧ (¬q ∨ r) using semantic tableaux method." Expand to p, ¬q ∨ r; branch 1 has p, ¬q (open: p = T, q = F, r = F); branch 2 has p, r (open: p = T, r = T). An open branch gives a model, so A is **satisfiable**.

**Exam tip:** a closed tableau for ¬F is a validity proof; an open branch is a counter-model - always read the literals of the open branch to exhibit it.

## Quick self-check
1. **State the three axioms of H.** Answer: A → (B → A); (A → (B → C)) → ((A → B) → (A → C)); (¬B → ¬A) → (A → B).
2. **What closes a tableau branch?** Answer: the presence of both a formula X and its negation ¬X.
3. **How is validity tested with tableaux?** Answer: build the tableau of the negated formula; if every branch closes, the original formula is valid.
