# Advanced Topics in Machine Learning (CST396) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module asks what it means to "learn" in a rigorous sense: learning in the limit and PAC learning, how many examples are needed (sample complexity), how hard training is computationally, and how hypothesis-space size and the VC dimension control generalisation.

## Models of learnability
- **Learning in the limit:** an algorithm sees an infinite sequence of labelled examples and must eventually output a hypothesis consistent with all of them. It identifies the target if it converges to it after finitely many examples, without a bound on how many. It is a weak criterion: no confidence or error guarantee.
- **Probably Approximately Correct (PAC) learning:** a hypothesis class H is PAC-learnable if an algorithm, given ε (accuracy) and δ (confidence), outputs h with error ≤ ε with probability ≥ 1 − δ from a polynomial number of i.i.d. examples.
**Exam tip:** PAC = "approximately correct" (error ≤ ε) with high probability (≥ 1 − δ).

## Sample complexity
Sample complexity is the number of examples needed to PAC-learn a class.
- For a finite hypothesis class H with a consistent learner: m ≥ (1/ε)(ln|H| + ln(1/δ)).
- For the agnostic (noise-tolerant) case: m ≥ (1/(2ε²))(ln|H| + ln(1/δ)).
- Intuition: more accurate and more confident learning needs more examples; a bigger hypothesis class needs more examples.

## Computational complexity of training
- Even when sample complexity is small, finding the best hypothesis can be computationally hard.
- Empirical risk minimisation over some classes is NP-hard (e.g. general neural networks, some combinatorial classes).
- When exact optimisation is intractable, efficient algorithms may still exist for restricted classes, or we accept approximations (convex surrogates, local search).
**Exam tip:** Separate the statistical question (how many examples) from the computational one (how long to train).

## Sample complexity for finite hypothesis spaces
Using the union bound over |H| hypotheses:
- Consistent case: with m examples, Pr[error > ε] ≤ |H|(1 − ε)^m ≤ |H|e^(−εm); requiring this ≤ δ gives m ≥ (1/ε)(ln|H| + ln(1/δ)).
- The bound is loose but shows the dependence on ln|H| rather than |H|.

## PAC results for learning conjunctions
- Conjunctions of n Boolean literals: a simple algorithm starts with all literals and removes any literal contradicted by a positive example.
- The number of removal steps is at most n, and each needs a positive example, so O((n + log(1/δ))/ε) examples suffice for PAC learning.
- Monotone conjunctions have VC dimension n, which gives the same order of sample complexity.

## Sample complexity for infinite hypothesis spaces and VC dimension
For infinite classes, |H| is replaced by the VC dimension.
- **VC dimension:** the size of the largest set that H can shatter (label in all 2^m possible ways). If H can shatter some set of size d but none of size d+1, VCdim(H) = d.
- Examples: linear classifiers in R^d have VC dimension d + 1; intervals on the real line have VC dimension 2.
- Fundamental theorem: m = O((d + log(1/δ))/ε) examples suffice to PAC-learn a class with VC dimension d, and Ω(d/ε) are necessary.
**Exam tip:** VC dimension measures capacity; a finite VC dimension is the standard condition for learnability.

## Quick self-check
1. What does the ε in PAC learning bound? *The generalisation error of the output hypothesis.*
2. What is the sample-complexity bound for a consistent learner over finite H? *m ≥ (1/ε)(ln|H| + ln(1/δ)).*
3. What is the VC dimension of linear classifiers in R²? *3 (d + 1 with d = 2).*
