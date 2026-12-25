# Foundations Of Computer Science (221TCS002) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
The mathematical language used throughout computer science: logic for precise statements, proof techniques, and the basic structures of sets and functions.
## Propositional and predicate logic
Connectives (not, and, or, implies, iff) are defined by truth tables; a tautology is true for every assignment and a contradiction for none. Standard equivalences include De Morgan's laws and the equivalence of an implication with its contrapositive. Satisfiability (SAT) is the classic NP-complete problem.
Predicate logic adds quantifiers: for all and there exists. Negation swaps them: not (for all x P) is equivalent to exists x not P. Practise translating English statements into formulas and back.
## Proof techniques
- **Direct proof** from assumptions to conclusion.
- **Proof by contrapositive:** prove not Q implies not P.
- **Proof by contradiction:** assume the negation, derive a falsehood (for example the classic proof that sqrt(2) is irrational).
- **Mathematical induction:** base case plus the step P(k) implies P(k + 1); strong induction assumes all smaller cases; structural induction works over recursively defined objects such as strings and trees.
- **Counterexample** disproves a universal claim.
**Exam tip:** In an induction write-up, state P(n) explicitly, prove the base case, assume P(k), and show exactly where the hypothesis is used in proving P(k + 1).
## Sets, relations and functions
Set operations, power set (size 2^n for an n-element set), Cartesian product and cardinality. Cantor's diagonal argument shows that some infinite sets, such as the reals, are uncountable while the integers are countable.
Relations are reflexive, symmetric or transitive; equivalence relations (all three) partition a set, and partial orders are drawn as Hasse diagrams. Functions are injective (one-to-one), surjective (onto) or bijective (both, hence invertible); composition and the pigeonhole principle follow naturally.
## Countability and diagonalization
Two sets have the same cardinality when a bijection exists between them. The integers, the rationals and even the set of all programs are countable, while the real numbers are uncountable by Cantor's diagonal argument. This distinction is exactly what later proves that some functions cannot be computed: there are countably many programs but uncountably many functions. A set with a surjection from the integers is at most countable, the standard tool for such arguments.

## Quick self-check
1. Contrapositive of "if x is even then x^2 is even"? - If x^2 is odd then x is odd.
2. Why does an n-element set have 2^n subsets? - Each element independently is included or not.
3. What defines an equivalence relation? - It is reflexive, symmetric and transitive, which partitions the set into disjoint classes.
