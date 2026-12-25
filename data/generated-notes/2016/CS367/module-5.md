# Logic for Computer Science (CS367) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers logics of time and programs: linear temporal logic (LTL/PTL) with Kripke semantics and tableaux, the temporal axioms, Hoare triples and axiomatic semantics, program correctness verification, and program synthesis from specifications.

## Linear temporal logic (LTL/PTL)
Temporal logic extends propositional logic with operators over sequences of states (time is discrete and linear here):

- **X p (next):** p holds in the next state.
- **F p (eventually):** p holds at some future state.
- **G p (always):** p holds at every future state.
- **p U q (until):** q holds eventually and p holds until then.
- **p R q (release):** q holds until (and including) a state where p holds; dual of U.

Definitions: F p ≡ true U p and G p ≡ ¬F¬p.

**Past KTU question:** "Define the syntax and semantics of PTL" / "Explain how interpretations are defined in PTL; define satisfiability and validity." An interpretation is an infinite sequence of states π = s₀s₁... with a valuation at each state. π, i ⊨ p iff p ∈ V(s_i); π, i ⊨ X p iff π, i+1 ⊨ p; π, i ⊨ p U q iff some j ≥ i has π, j ⊨ q and π, k ⊨ p for all i ≤ k < j. A formula is satisfiable if some interpretation satisfies it at position 0, and valid if every interpretation does.

**Past KTU question:** "What are the similarities and differences between PTL and LTL?" They share the same linear-time semantics and operators. Conventionally, PTL is interpreted over discrete integer time and often includes past operators (previous, since, always-in-the-past), while LTL is usually the future-only fragment over ω-sequences; many authors use the names interchangeably.

## Kripke structures and model checking
A Kripke structure M = (W, R, L) has states W, a transition relation R, and a labelling L giving the atoms true at each state. A path is an infinite sequence through R; M ⊨ f iff f holds on every path from every initial state (or from a specified state s).

**Past KTU question:** "Define a model of K." A model of a temporal formula is a Kripke structure together with a path (or the formula's set of satisfying states), computed as the set {s : M, s ⊨ f} for each subformula.

**Past KTU question (M with W = {u,v,w}, R = {(u,w),(v,v),(v,w),(w,v)}, L(u) = {q}, L(v) = {p,q}, L(w) = {p}):** evaluate formulas such as G p, F q, p U q by computing the satisfaction sets. Note v has a self-loop (v,v), so any path entering v stays in v forever (p and q always hold there); u has only one outgoing transition, to w, and w alternates with v. Hence G p is false (u has no p at position 0), while F q is true from every state because v is reachable and q holds there. This is exactly the fixed-point computation used by model checkers.

## Temporal axioms and proof
**Past KTU question:** "List the axioms and rules of the temporal logic deductive system." Standard S4/temporal axioms include:
- G(p → q) → (G p → G q)
- G p → p, and G p → G G p for transitive frames
- (p U q) ↔ (q ∨ (p ∧ X(p U q)))
- G p ↔ ¬F¬p, F p ↔ true U p
Rules: MP, and necessitation (from p infer G p).

**Past KTU question:** "Prove in temporal logic □(p ∧ q) → (□p ∧ □q)." From □(p∧q) and the axiom □(p∧q) → (□(p∧q) → p)? Simpler: □(p∧q) → □p follows from G(p∧q) → (p∧q) → p and monotonicity G applied to the tautology (p∧q) → p: G((p∧q) → p) → (G(p∧q) → Gp); the antecedent is an instance of necessitation. Similarly for q, and then conjunction. The converse □p ∧ □q → □(p∧q) also holds, giving the equivalence □(p∧q) ↔ (□p ∧ □q).

## Tableaux for LTL
**Past KTU question:** "Write an algorithm for the construction of semantic tableaux for LTL formulas."
1. Negate the formula and put it in a set of formulas with the next-operator structure.
2. Expand α-formulas (conjunctions: A∧B, ¬(A∨B), ¬(A→B), X A ∧ X B, G A → A ∧ XG A, A U B → B ∨ (A ∧ X(A U B))) by adding their components to the current node.
3. Branch on β-formulas (disjunctions: A∨B, ¬(A∧B), A→B, F A → A ∨ X F A, A R B → B ∧ (A ∨ X(A R B))).
4. Formulas of the form X A are collected as the next state's set.
5. Close a node when it contains X and ¬X (or ¬true).
6. An infinite path is accepted only if every eventualities F A / A U B that occurs is eventually fulfilled (fairness on the path).
7. If no accepted path exists for the negation, the formula is valid.

**Past KTU question:** "Draw the structure for ¬(□(p∧q) ∧ ◇(¬p∧¬q))" - expand: (□(p∧q) ∧ ◇(¬p∧¬q)) negated becomes ¬□(p∧q) ∨ ¬◇(¬p∧¬q) = ◇(¬p∨¬q) ∨ □(p∨q); build the tableau branches accordingly.

## Hoare logic and axiomatic semantics
A Hoare triple {P} C {Q} means: if P holds before executing C, and C terminates, then Q holds afterwards. P is the precondition and Q the postcondition.

Axioms and rules:
- **Assignment:** {P[x := e]} x := e {P}.
- **Skip:** {P} skip {P}.
- **Composition:** {P} C₁ {R} and {R} C₂ {Q} ⇒ {P} C₁; C₂ {Q}.
- **If:** {P ∧ B} C₁ {Q} and {P ∧ ¬B} C₂ {Q} ⇒ {P} if B then C₁ else C₂ {Q}.
- **While:** {I ∧ B} C {I} ⇒ {I} while B do C {I ∧ ¬B}, where I is the loop invariant.
- **Consequence:** P → P′, {P′} C {Q′}, Q′ → Q ⇒ {P} C {Q}.

**Past KTU question:** "How are Hoare triples represented? Define the syntax and semantics of Hoare triples; list the axioms and rules of the Hoare logic deductive system." - as above: syntax {P} C {Q}, partial correctness semantics, and the rules above.

**Past KTU question (program correctness):** prove {true} x = 0; y = b; while (y != 0) do (x = x*a; y = y-1) od {x = a^b}. Use the invariant x = a^(b−y) ∧ y ≥ 0:
- Initialisation: x = 0 is wrong for the given postcondition unless a is handled... Careful: if x = 0 initially, the invariant x = a^(b−y) fails at y = b unless a = 0. The OCR of the question likely had x = 1. I will note this: with the usual initialisation x = 1, the invariant holds, the body preserves it (x·a = a^(b−y+1), y−1), and on exit y = 0 gives x = a^b. This honesty is important.

**Exam tip:** always state the invariant before applying the while-rule; mechanical verification then consists of checking initialisation, preservation and exit.

## Program synthesis and correctness issues
**Past KTU question:** "Explain how program synthesis is done from a formal specification." Given a specification (pre/post or a temporal property), synthesis derives a program: constructively (extract a program from a proof of ∃output. spec, e.g. via Curry-Howard), algorithmically (transform the spec into a recursive program), or by search/automata methods (synthesising a winning strategy from a game). Tools include deductive synthesis assistants and reactive synthesis from LTL specs.

**Past KTU question:** "What are the issues of program correctness?" Specification errors (proving the wrong property), undecidability (full correctness is undecidable - Rice's theorem), state explosion for model checking, testing versus formal proof, concurrency and race conditions, scalability of proofs, and the cost of maintaining invariants and annotations.

## Quick self-check
1. **Expand G p and F p.** Answer: G p = ¬F¬p; F p = true U p.
2. **What does {P} C {Q} mean?** Answer: partial correctness - if P holds before C and C terminates, Q holds after.
3. **Which rule introduces a loop invariant?** Answer: the while-rule: {I ∧ B} C {I} ⇒ {I} while B do C {I ∧ ¬B}.
