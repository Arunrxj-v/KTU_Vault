# Automated Verification (CST342) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces Linear Temporal Logic (LTL) as a specification language: its syntax and semantics, equivalences, derived operators, positive normal form, fairness and the safety/liveness classification, and the automata-based algorithm for LTL model checking.

## Syntax of LTL
LTL formulae over a set AP of atomic propositions:
- φ ::= true | a | ¬φ | φ ∧ φ | φ ∨ φ | φ → φ | X φ | φ U φ | φ R φ, with derived eventually F φ ≡ true U φ and always G φ ≡ false R φ.
- **X φ** (next): φ holds in the next state.
- **φ U ψ** (until): ψ eventually holds, and φ holds until then.
Operator precedence: unary operators bind tightest, then U and R, then ∧, ∨, →.

## Semantics of LTL
Formulae are interpreted over infinite words σ = A₀ A₁ A₂ ... (a trace), with σⁱ the suffix starting at position i:
- σ ⊨ a iff a ∈ A₀.
- σ ⊨ X φ iff σ¹ ⊨ φ.
- σ ⊨ φ U ψ iff there exists j ≥ 0 with σʲ ⊨ ψ and σⁱ ⊨ φ for all 0 ≤ i < j.
- σ ⊨ φ R ψ iff ψ holds until (and including) a position where φ holds; equivalently ¬(¬φ U ¬ψ).
TS ⊨ φ iff every trace of TS satisfies φ.

## Equivalence of LTL Formulae
Two formulae φ and ψ are equivalent (φ ≡ ψ) if they are satisfied by the same words. Useful laws:
- Duality: ¬X φ ≡ X ¬φ; ¬(φ U ψ) ≡ ¬φ R ¬ψ; ¬(φ R ψ) ≡ ¬φ U ¬ψ.
- Expansion: φ U ψ ≡ ψ ∨ (φ ∧ X(φ U ψ)); φ R ψ ≡ ψ ∧ (φ ∨ X(φ R ψ)).
- Distributivity and idempotence: G G φ ≡ G φ, F F φ ≡ F φ, G φ ≡ φ ∧ X G φ, F φ ≡ φ ∨ X F φ.
Equivalence lets you rewrite a formula into a normal form before automaton construction.

## Weak Until, Release and Positive Normal Form
- **Weak until** φ W ψ: φ holds until ψ, but ψ need not ever hold: φ W ψ ≡ (φ U ψ) ∨ G φ.
- **Release** φ R ψ: ψ holds until a position where φ holds (if ever): φ R ψ ≡ ¬(¬φ U ¬ψ). It is the dual of until.
- **Positive normal form (PNF):** negations appear only in front of atomic propositions, using the dualities above (¬¬φ ≡ φ, De Morgan, and the U/R duality). Every LTL formula has an equivalent PNF formula, which simplifies the automaton construction.
**Exam tip:** Converting to PNF is a standard exam step - push all negations inward using ¬(φ U ψ) ≡ ¬φ R ¬ψ.

## Fairness, Safety and Liveness in LTL (Definitions Only)
- **Fairness in LTL:** unconditional fairness can be expressed as G F enabled → G F taken; weak fairness as G(F enabled → F taken); strong fairness as G F enabled → G F taken (with the appropriate enabled/taken predicates). Fair model checking restricts attention to fair traces.
- **Safety in LTL:** a formula defines a safety property if it is equivalent to G φ for some propositional φ (an invariant).
- **Liveness in LTL:** properties of the form F φ or more generally expressing that something happens eventually, possibly infinitely often (G F φ).

## Automata-Based LTL Model Checking
Algorithm:
1. Negate the formula: TS ⊨ φ iff no execution satisfies ¬φ.
2. Convert ¬φ into a Büchi automaton A¬φ (via closure and the generalized Büchi construction, then conversion to NBA).
3. Build the product TS ⊗ A¬φ.
4. Check nonemptiness (e.g. with nested DFS). If an accepting run exists, output its trace as a counterexample; otherwise TS ⊨ φ.
**Example:** for φ = G(request → F grant), a counterexample is a lasso in which a request occurs and grant never follows. Complexity is exponential in the formula length in the worst case and linear in the product size, dominated by the automaton.

## Quick self-check
1. What does σ ⊨ φ U ψ require? - Some position where ψ holds, with φ holding in all earlier positions.
2. Express F φ with U. - true U φ.
3. How does LTL model checking reduce to Büchi emptiness? - Negate the formula, build its automaton, take the product with the system, and search for an accepting run.
