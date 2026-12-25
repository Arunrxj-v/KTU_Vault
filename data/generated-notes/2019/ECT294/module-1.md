# Stochastic Processes For Communication (ECT294) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module refreshes the probability theory on which the rest of the course rests: random variables, distributions, expectations, and the multivariate quantities needed to describe signals observed at several instants.

## Probability fundamentals
A probability space (Ω, F, P) consists of outcomes, events and a probability measure satisfying P(Ω) = 1 and countable additivity. Key rules:
- P(A ∪ B) = P(A) + P(B) − P(A ∩ B).
- Conditional probability: P(A|B) = P(A ∩ B)/P(B).
- **Bayes' theorem:** P(A|B) = P(B|A)P(A)/P(B).

Independence means P(A ∩ B) = P(A)P(B), or in conditional form P(A|B) = P(A).

**Exam tip:** Bayes' theorem is the standard tool in detection problems (decide which of two hypotheses caused an observation).

## Random variables
A random variable (RV) X maps outcomes to real numbers. It is described by the cumulative distribution function (CDF) FX(x) = P(X ≤ x) and, for continuous RVs, the probability density function (PDF) fX(x) = dFX/dx.

Common distributions:
- **Uniform** on [a,b]: f = 1/(b−a), mean (a+b)/2, variance (b−a)²/12.
- **Gaussian** N(μ, σ²): f(x) = (1/√(2πσ²)) exp[−(x−μ)²/(2σ²)].
- **Exponential** with rate λ: f(x) = λe^(−λx), x ≥ 0; mean 1/λ.
- **Binomial, Poisson, Rayleigh** (envelope of two Gaussian components).

Expectation: E[X] = ∫x f(x)dx, variance Var(X) = E[X²] − (E[X])².

**Exam tip:** The Gaussian PDF and its Q-function are used constantly; Q(x) = P(X > x) for standard normal X.

## Multiple random variables
For two RVs, the joint PDF fXY(x,y) gives marginals by integration and conditional densities fX|Y(x|y) = fXY(x,y)/fY(y). Independence requires fXY = fX fY. The covariance is:

Cov(X,Y) = E[XY] − E[X]E[Y]

and the correlation coefficient is ρ = Cov(X,Y)/(σXσY). Uncorrelated means ρ = 0; independent implies uncorrelated (the converse is false except for jointly Gaussian variables, where they are equivalent).

**Exam tip:** For jointly Gaussian X,Y, the conditional expectation is linear: E[X|Y=y] = μX + ρ(σX/σY)(y − μY).

## Transformations and functions of RVs
If Y = g(X) and g is monotonic, fY(y) = fX(x)/|g'(x)| evaluated at x = g⁻¹(y). For sums of independent RVs, the PDF is the convolution of the individual PDFs; the characteristic function (Fourier transform of the PDF) turns convolution into multiplication. The central limit theorem says sums of many independent contributions tend to Gaussian.

## Quick self-check
1. State Bayes' theorem.
   A: P(A|B) = P(B|A)P(A)/P(B).
2. For X ~ N(0,1), what is P(X > 1)?
   A: Q(1) ≈ 0.159.
3. When does uncorrelated imply independent?
   A: When the variables are jointly Gaussian.
