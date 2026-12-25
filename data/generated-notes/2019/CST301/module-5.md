# Formal Languages And Automata Theory (CST301) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module climbs to the top of the Chomsky hierarchy: context-sensitive grammars and linear bounded automata, then Turing machines - the standard model, its robustness, the universal machine and the halting problem - ending with recursive and recursively enumerable languages and the full Chomsky classification.

## Context Sensitive Languages and Grammars
A **context-sensitive grammar (CSG)** allows productions α → β with |β| ≥ |α| (noncontracting), typically written as context rules xAy → xαy where A → α in the context x _ y.
- No production may erase a symbol; ε is allowed only for the start symbol.
- Languages generated: context-sensitive languages (CSL), sitting between CFLs and recursive languages.
- **Example:** {a^n b^n c^n} is CSL but not CFL - the context enforces matching counts.
- Noncontracting grammars (every right side at least as long) generate exactly the same class.

## Linear Bounded Automata (LBA)
An LBA is a nondeterministic Turing machine whose tape is confined to the input region (plus endmarkers).
- The head cannot move beyond the end of the input, so at most k·n tape cells are used for input of length n.
- **Equivalence:** LBAs accept exactly the context-sensitive languages. The forward direction is clear (one cell per generated symbol); the converse needs the standard construction.
- Membership for LBAs is decidable (space n^k bounds the configurations), but whether the LBA class is closed under complement was the famous open question - proved yes by Immerman-Szelepcsényi.
- LBAs represent the next power level: DFA (nothing) → PDA (stack) → LBA (input-bounded tape) → TM (unbounded tape).

## Turing Machines
A **standard Turing machine** is a 7-tuple M = (Q, Σ, Γ, δ, q0, q_accept, q_reject):
- Q finite states; Γ tape alphabet containing Σ and blank ⊔; δ: Q × Γ → Q × Γ × {L, R} (deterministic form).
- It has an unbounded tape, a head that reads/writes and moves left or right, and halts on accept/reject.
- It accepts w if the computation starting on w (with w on the tape) halts in q_accept.
- Turing machines recognise the recursively enumerable languages and decide the recursive ones.

## Robustness of Turing Machines
The class of TM-recognisable languages is unchanged by many apparent extensions:
- multiple tapes, multiple heads, two-way infinite tape;
- nondeterminism (NDTM - same language class, at the cost of simulation time);
- larger alphabets, or allowing the machine to stay in place;
- variants such as random access machines (within polynomial overhead).
This robustness supports the **Church-Turing thesis**: any effective procedure can be computed by a TM.

## Universal Turing Machine and the Halting Problem
A **universal Turing machine (UTM)** takes as input the encoding of any TM M plus an input w, and simulates M on w - "a program that runs programs".
- Existence of the UTM shows computation can be programmed, the theoretical basis of stored-program computers.
- **Halting problem:** decide, given M and w, whether M halts on w. It is **undecidable**.
  - Proof sketch: assume a decider H; build D that runs H(D, D) and does the opposite (loops if H says halts, halts if H says loops); D(D) then contradicts itself.
- Even "does M halt on the empty string" is undecidable.

## Recursive and Recursively Enumerable Languages
- **Recursive (decidable):** L is accepted by some TM that always halts - membership can be decided for every string. Closed under complement.
- **Recursively enumerable (r.e.):** L = L(M) for some TM M - accepted when w ∈ L, but M may loop forever on strings outside L.
- Every recursive language is r.e. (and the converse fails). The halting language is r.e. but not recursive.
- L is r.e. iff it is the range of a computable function; L is r.e. and has r.e. complement iff it is recursive.
- Non-r.e. languages exist because TMs are countable but languages are not.

## Chomsky Classification of Formal Languages
| Type | Grammar | Machine | Language class |
|---|---|---|---|
| 0 | Unrestricted (α→β, α contains a nonterminal) | Turing machine | Recursively enumerable |
| 1 | Context-sensitive (αAβ→αγβ, γ ≠ ε) | Linear bounded automaton | Context-sensitive |
| 2 | Context-free (A→γ) | Pushdown automaton | Context-free |
| 3 | Regular (A→aB, A→a) | Finite automaton | Regular |

Each level is a proper subset of the one above: regular ⊂ context-free ⊂ context-sensitive ⊂ recursive ⊂ r.e.

**Exam tip:** Learn the table as a unit - grammar restriction, recognising machine and language class for each type is a guaranteed short-answer question.

## Quick self-check
1. **What restricts a linear bounded automaton?** - Its tape is limited to the input region, giving linear space.
2. **Why is the halting problem undecidable?** - A decider would let us build a machine that contradicts itself on its own description.
3. **What is the difference between recursive and r.e.?** - Recursive languages have a TM that always halts with a correct yes/no; r.e. languages have a TM that accepts members but may loop on non-members.
