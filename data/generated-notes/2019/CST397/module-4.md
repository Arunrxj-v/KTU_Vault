# Principles of Model Checking (CST397) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces Linear Temporal Logic (LTL), the standard language for expressing linear-time properties, and the automata-based algorithm for model checking it. It covers syntax and semantics, equivalences, normal forms, fairness, and the classification of LTL formulae into safety and liveness.

## LTL syntax
LTL formulae over atomic propositions AP:
- φ ::= true | a (a ∈ AP) | φ₁ ∧ φ₂ | ¬φ | ○φ (next) | φ₁ U φ₂ (until)
- Derived operators: ◇φ ≡ true U φ (eventually), □φ ≡ ¬◇¬φ (always).
**Exam tip:** Every LTL formula can be built from ∧, ¬, ○ and U.

## LTL semantics
For a trace σ = A₀A₁… (a word of sets of atomic propositions):
- σ ⊨ a iff a ∈ A₀.
- σ ⊨ ○φ iff the suffix σ[1..] satisfies φ.
- σ ⊨ φ₁ U φ₂ iff there is j ≥ 0 with σ[j..] ⊨ φ₂ and for all 0 ≤ i < j, σ[i..] ⊨ φ₁.
- σ ⊨ ◇φ iff φ holds at some position; σ ⊨ □φ iff it holds at every position.
- TS ⊨ φ iff every trace of TS satisfies φ.

## Equivalence, weak until, release and positive normal form
- Two formulae are equivalent if they hold for exactly the same traces: φ ≡ ψ iff □(φ ↔ ψ) holds, or semantically σ ⊨ φ ⇔ σ ⊨ ψ for all σ.
- **Weak until:** φ W ψ ≡ (φ U ψ) ∨ □φ – φ holds until ψ, but ψ need not occur.
- **Release:** φ R ψ ≡ ¬(¬φ U ¬ψ) – ψ holds until (and including) the point where φ holds; dual to U.
- **Positive normal form (PNF):** negations pushed to atomic propositions using ¬(φ U ψ) ≡ ¬φ R ¬ψ and ¬○φ ≡ ○¬φ.
**Exam tip:** Know the dualities: U/R, ◇/□, W/R.

## Fairness
- LTL can express fairness assumptions: e.g. strong fairness of process i: □◇enabledᵢ → □◇executedᵢ.
- A model satisfies φ under a fairness assumption F if all fair traces satisfy φ – practically TS ⊨ F → φ.
- Fairness is needed for liveness, since unfair executions can starve a process forever.

## Safety and liveness in LTL
- Safety LTL formulae (expressible with □ and ∧) describe "nothing bad happens"; formally, every violating trace has a finite bad prefix.
- Liveness LTL formulae describe "something good eventually happens"; every finite prefix can be extended to satisfy them.
- Many LTL formulae combine both, e.g. □(req → ◇ack).

## Automata-based LTL model checking
1. Negate the property: we check whether TS ⊨ φ by testing TS ⊗ A¬φ for an accepting run.
2. Translate ¬φ into a nondeterministic Büchi automaton A¬φ (via tableau construction).
3. Build the product TS ⊗ A¬φ.
4. Check emptiness (accepting cycle) with nested DFS.
5. If a cycle exists, the lasso gives a counterexample. Otherwise TS ⊨ φ.
**Exam tip:** The algorithm is for ¬φ – emptiness of the product means the original property holds.

## Quick self-check
1. What is ◇φ equivalent to in terms of U? *true U φ.*
2. Which operator is the dual of U? *Release (R).*
3. Why does LTL model checking use the negation of the property? *To reduce verification to emptiness checking of a Büchi automaton – a counterexample exists iff the negated property is satisfiable on some trace.*
