# Formal Languages And Automata Theory (CST301) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends regular-language theory: regular expressions and their equivalence with finite automata, homomorphisms, necessary conditions (the pumping lemma), closure properties, and the minimisation of DFAs. Together these give both a notation for regular languages and tools to prove that a language is *not* regular.

## Regular Expressions (RE)
A regular expression over Σ denotes a language:
- Base: ∅ (empty language), ε, and every a ∈ Σ.
- Operators: union R ∪ S (or R|S), concatenation RS, Kleene closure R*.
- Precedence: closure > concatenation > union; parentheses override.
- Extensions: R+ = RR*, R? = R ∪ ε, and [abc] as shorthand for a|b|c.

**Examples:** (a|b)* - all strings over {a,b}; a(a|b)*b - strings starting with a, ending with b; (ab)* - even repetitions of ab.

## Equivalence of REs and DFA
Regular expressions and DFAs recognise exactly the same class of languages.

**RE → NFA (Thompson's construction):** build small ε-NFAs for each base case and combine them with ε-transitions for union, concatenation and star. Each operator adds at most a few states, yielding an NFA with ε-moves that subset construction turns into a DFA.

**DFA → RE (state elimination / Arden's theorem):**
- Label edges with regular expressions, add a new start and final state.
- Repeatedly eliminate an interior state q, replacing every path through q with a regular expression: for edges s → q labelled R1, q → q labelled R2, q → t labelled R3, add s → t labelled R1R2*R3.
- Arden's lemma: if X = AX ∪ B (A not containing ε) then X = A*B.

**Exam tip:** Both directions can be asked - practise Thompson's construction on a small expression and state elimination on a 2-3 state DFA.

## Homomorphisms
A **homomorphism** h: Σ* → Γ* maps each symbol to a string and is extended to strings by h(xy) = h(x)h(y), h(ε) = ε.
- Regular languages are closed under homomorphism: apply the substitution to an RE or replace each DFA edge label a by h(a) (an NFA with ε-moves results).
- **Inverse homomorphism** h⁻¹(L) = {w | h(w) ∈ L} also preserves regularity - feed h(a) to the DFA for each symbol a.
- Example: h(a) = 0, h(b) = 11 maps {ab} to {011}.

## Necessary Conditions for Regular Languages
The **pumping lemma** gives a property every regular language satisfies:
- If L is regular, there is a pumping length p such that every w ∈ L with |w| ≥ p can be split w = xyz with |xy| ≤ p, |y| ≥ 1, and xy^i z ∈ L for all i ≥ 0.
- It works because a DFA with p states must repeat a state on a long input; the loop can be pumped.
- **Use:** to prove L is *not* regular, pick w (usually depending on p), show every valid split fails for some i. Example: L = {a^n b^n} - take w = a^p b^p, then y consists of a's only, so xy^0z has unequal counts.
- The lemma is necessary, not sufficient - some non-regular languages satisfy it, so it can never prove regularity.

## Closure Properties of Regular Languages
Regular languages are closed under:
- union, intersection, complement, difference, symmetric difference;
- concatenation, Kleene star, reversal, homomorphism and inverse homomorphism.

Proofs use product constructions (intersection/complement with DFAs) or RE manipulations. Closure is useful in both directions: if L1 is regular and L1 ∩ L2 is known non-regular, then L2 cannot be regular (a proof by contradiction shortcut).

## DFA State Minimization
A minimal DFA is the smallest complete DFA for a language; it is unique up to renaming.
- **Equivalence of states:** p ~ q iff for every w, δ*(p, w) ∈ F ⇔ δ*(q, w) ∈ F (no string distinguishes them).
- **Partition refinement (Hopcroft/Moore):** start from {F, Q − F}; repeatedly split blocks whose states go to different blocks on some symbol; stop when stable.
- Remove unreachable states first; the quotient automaton over the final partitions is minimal.
- A language is regular iff its minimal DFA has finitely many states - the link to Myhill-Nerode.

## Quick self-check
1. **What language does (aa)* denote?** - All strings of an even number of a's, including ε.
2. **What does the pumping lemma prove?** - Only non-regularity: if L is regular the condition must hold, so its failure certifies L is not regular.
3. **Why must unreachable states be removed before minimisation?** - They are not part of the language's behaviour and would otherwise distort equivalence classes.
