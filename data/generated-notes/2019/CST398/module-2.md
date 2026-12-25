# Theory of Computability and Complexity (CST398) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the central negative results of computability: the halting problem is undecidable, reductions transfer undecidability between problems, and Rice's theorem shows that essentially every semantic property of programs is undecidable. These results set the limits that the complexity classes of later modules refine.

## The halting problem
- **HALT = {⟨M, w⟩ : M is a TM that halts on input w}.**
- It is recursively enumerable: a universal TM can simulate M and accept when it halts.
- It is not decidable: suppose a decider H existed; build D that on ⟨M⟩ runs H(⟨M, M⟩) and does the opposite (loops if H says halts, halts if not). Then D(⟨D⟩) both halts and does not halt – a contradiction.
**Exam tip:** The proof is diagonalisation – be able to write the contradiction cleanly.

## Language representation of a problem
- A decision problem is encoded as a language: instances are strings, and the language contains exactly the positive instances.
- Encodings must be reasonable (e.g. ⟨M, w⟩ as a pair of strings), and decidability must not depend on encoding details.
- Example: graph reachability = {⟨G, s, t⟩ : there is a path from s to t in G}.

## Reductions
- **Mapping reduction A ≤m B:** there is a computable f such that x ∈ A ⇔ f(x) ∈ B.
- If A ≤m B and B is decidable, then A is decidable. Contrapositive: if A is undecidable and A ≤m B, then B is undecidable.
- Applications: prove that other problems are undecidable (e.g. does M accept ε? does M accept any string? is L(M) regular?) by reducing the halting problem or another known undecidable problem to them.
**Exam tip:** The direction is critical: to prove B undecidable, reduce a known undecidable A to B (A ≤m B).

## Rice's First Theorem
Statement: Let P be any non-trivial property of the language recognised by a Turing machine. Then the language {⟨M⟩ : L(M) has property P} is undecidable.
- Non-trivial means some r.e. language has P and some does not.
- Proof sketch: Let C be the set of r.e. languages with P. Pick L₁ ∈ C and L₀ ∉ C. Reduce from HALT: given ⟨M, w⟩, build M′ that on input x simulates M on w and, if it halts, runs a machine for L₁; otherwise L(M′) = ∅ = L₀-like. If M halts on w, L(M′) = L₁ ∈ C; otherwise L(M′) ∉ C. A decider for P would decide the halting problem – contradiction.
**Exam tip:** Rice's theorem covers properties of the *language*, not of the machine description (e.g. "M has 5 states" is decidable).

## Rice's Second Theorem
Statement (index-set form): For any non-trivial set C of r.e. languages, the index set I_C = {⟨M⟩ : L(M) ∈ C} is undecidable.
- It is the same reduction argument applied to an arbitrary class C: build M′ whose language switches between a language in C and one outside C depending on whether M halts on w.
- Consequence: properties such as "L(M) is finite", "L(M) is regular", "L(M) = Σ*" or "L(M) is empty" are all undecidable.
- Some such index sets are r.e. and some are not – undecidability says nothing about semi-decidability.

## Quick self-check
1. Why is the halting problem not decidable? *A decider would allow a diagonal machine that contradicts itself.*
2. If A ≤m B and A is undecidable, what follows about B? *B is undecidable.*
3. Does Rice's theorem apply to "M has exactly three states"? *No – that is a property of the machine, not of its language, and it is decidable.*
