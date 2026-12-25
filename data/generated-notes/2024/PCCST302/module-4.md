# Theory of Computation (PCCST302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces Turing machines as the most general computational model, relates them to recursive and recursively enumerable languages and the Chomsky hierarchy, and turns to computability: the Church-Turing thesis, universal machines and diagonalization, reductions, the halting problem and the Post Correspondence Problem.

## Turing machines
A Turing machine is a 7-tuple M = (Q, Σ, Γ, δ, q0, q_accept, q_reject): finite states, input alphabet Σ, tape alphabet Γ ⊇ Σ with blank ⊔, transition function δ : Q × Γ → Q × Γ × {L, R}, start and halting states.
- The tape is infinite in both directions (or one), and the head reads/writes one cell per move; a move changes state, writes a symbol and moves left or right.
- Configuration = (state, tape contents, head position); the machine halts when it reaches q_accept or q_reject.
- **Language acceptor:** L(M) = {w | M halts in q_accept on input w}.
- **Computer of functions:** a TM may also halt with an output string on the tape, computing f : Σ* → Σ*.
- Examples: recognizing a^n b^n c^n, adding unary or binary numbers, copying strings.
- **Variants:** multi-tape, nondeterministic, one-way-infinite tape and multi-head machines are all equivalent in power to the basic model (proofs of equivalence are standard but not expected here).
- **Recursive vs recursively enumerable:** a language is recursive (decidable) if some TM always halts deciding it; it is recursively enumerable if some TM accepts it (may loop on non-members). Every recursive language is RE.
- **Chomsky hierarchy:** regular ⊂ context-free ⊂ context-sensitive ⊂ recursively enumerable, matching finite automata, PDAs, linear bounded automata (a TM restricted to the input region) and general TMs.

## Computability
- **Church-Turing thesis:** the intuitive notion of an effectively computable function equals what a Turing machine can compute; equivalently λ-calculus, recursive functions and RAM programs.
- **Encoding of TMs:** machines can be represented as strings, so machines can be input to other machines (a machine is data).
- **Universal machine:** a TM U that simulates any encoded machine M on input w; it exists because simulation is mechanical.
- **Diagonalization:** Cantor's argument shows there are more languages than TMs, so some languages are not RE. It also proves that the language A_TM = {⟨M, w⟩ | M accepts w} is not decidable: assuming a decider, build a machine that on its own description does the opposite, a contradiction.
- **Reductions:** if problem A reduces to B (A ≤ B) and B is decidable, then A is decidable; contrapositively, if A is undecidable, B is undecidable. Mapping reductions must be computable functions preserving yes/no answers.
- **Halting problem:** HALT = {⟨M, w⟩ | M halts on w} is undecidable; proof by reduction from A_TM, or by a diagonal machine that loops if the hypothetical decider says halt.
- **Post Correspondence Problem (PCP):** given pairs of strings (u_i, v_i), decide whether some sequence of indices gives equal concatenations. PCP is undecidable, proved by simulating TM computations with dominoes; it is a convenient reduction source for showing many other problems undecidable.

**Exam tip:** For any undecidability proof, state the assumed decider, construct the reduction explicitly, and show both directions (yes → yes, no → no) before concluding.

## Quick self-check
1. What distinguishes recursive from RE languages? Recursive languages are decided by a TM that always halts; RE languages are only accepted, so the machine may not halt on non-members.
2. Why is the halting problem undecidable? A supposed decider could be diagonalized by a machine that halts exactly when the decider says it loops.
3. What does a reduction A ≤ B give you? If B were decidable then A would be, so undecidability of A implies undecidability of B.
