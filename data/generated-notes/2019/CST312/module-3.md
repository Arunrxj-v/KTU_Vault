# F O U N D A T I O N S O F Machine Learning (CST312) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module formalises uncertainty: probability spaces, conditional probability and independence, followed by the random variables most used in machine learning - discrete (Bernoulli, binomial, geometric, Poisson) and continuous (exponential, gamma, normal, beta).

## Sample Spaces and Probability Measures
A sample space Ω is the set of all outcomes of an experiment; an event is a subset of Ω. A probability measure P assigns each event a number in [0,1] with P(Ω) = 1 and additivity over disjoint events.

- Kolmogorov axioms: P(A) ≥ 0, P(Ω) = 1, and P(A1 ∪ A2 ∪ ...) = Σ P(Ai) for pairwise disjoint events.
- Complement rule: P(Aᶜ) = 1 − P(A).

## Computing Probabilities
For equally likely outcomes, P(A) = |A| / |Ω|.

Tiny example: rolling a fair die, P(even) = 3/6 = 1/2.

- Use combinatorics (permutations, combinations) to count outcomes.
- Inclusion–exclusion: P(A ∪ B) = P(A) + P(B) − P(A ∩ B).

## Conditional Probability, Bayes' Rule and Independence
- Conditional probability: P(A|B) = P(A ∩ B) / P(B), defined for P(B) > 0.
- Multiplication rule: P(A ∩ B) = P(A|B) P(B).
- Bayes' rule: P(A|B) = P(B|A) P(A) / P(B), where P(B) = Σ P(B|Ai) P(Ai) over a partition of Ω.
- A and B are independent if P(A ∩ B) = P(A) P(B), equivalently P(A|B) = P(A).

**Exam tip:** Bayes' rule flips a conditional - it updates the prior P(A) into the posterior P(A|B) using the likelihood P(B|A).

## Discrete Random Variables
A random variable X maps outcomes to real numbers. For discrete X, the pmf is p(x) = P(X = x) with Σ p(x) = 1.

- **Bernoulli(p):** one trial; P(X = 1) = p. Mean p, variance p(1 − p).
- **Binomial(n,p):** number of successes in n independent trials; p(k) = C(n,k) p^k (1 − p)^(n−k). Mean np, variance np(1 − p).
- **Geometric(p):** number of trials until the first success; p(k) = (1 − p)^(k−1) p. Mean 1/p.
- **Poisson(λ):** counts of rare events; p(k) = e^(−λ) λ^k / k!. Mean = variance = λ.

## Continuous Random Variables
For continuous X with density f: P(a ≤ X ≤ b) = ∫ from a to b of f(x) dx, and ∫ f(x) dx over the line is 1.

- **Exponential(λ):** f(x) = λe^(−λx) for x ≥ 0. Mean 1/λ, variance 1/λ²; memoryless.
- **Gamma(k,λ):** generalises the exponential - the sum of k exponential waiting times.
- **Normal(μ,σ²):** f(x) = (1/(σ√(2π))) exp(−(x − μ)²/(2σ²)); the symmetric bell curve with mean μ and variance σ².
- **Beta(α,β):** supported on [0,1], mean α/(α + β); the conjugate prior for Bernoulli/binomial parameters.

**Exam tip:** the Gaussian density needs the normalising factor 1/(σ√(2π)) - checking that the density integrates to 1 is a common exam step.

## Quick self-check
1. If P(A|B) = 0.5 and P(B) = 0.4, what is P(A ∩ B)? - 0.2.
2. Give the mean and variance of Poisson(3). - Both equal 3.
3. Why is the exponential distribution called memoryless? - Because P(X > s + t | X > s) = P(X > t) for all s, t ≥ 0.
