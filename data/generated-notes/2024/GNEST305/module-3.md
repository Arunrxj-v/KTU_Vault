# Introduction to Artificial Intelligence and Data Science (GNEST305) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module collects the probability and statistics background for AI and data science: probability rules, random variables and summary measures, Bayes' theorem, estimation including the maximum likelihood estimator, and correlation and regression analysis.

## Basics of probability and rules
- Sample space S: all possible outcomes; an event E is a subset of S; P(E) lies in [0, 1].
- Axioms: P(S) = 1, P(E) ≥ 0 and P(union of disjoint events) = sum of their probabilities.
- Complement: P(Eᶜ) = 1 - P(E). Addition: P(A ∪ B) = P(A) + P(B) - P(A ∩ B).
- Conditional probability: P(A | B) = P(A ∩ B)/P(B) for P(B) > 0.
- Multiplication: P(A ∩ B) = P(A | B)P(B); A and B are independent when P(A ∩ B) = P(A)P(B).

## Random variables and statistical measures
A random variable maps outcomes to numbers; discrete ones have a pmf and continuous ones a pdf.
- Mean μ = E(X); variance σ² = E(X²) - μ²; standard deviation σ.
- Median, mode and quantiles describe location and shape; skewness measures asymmetry.

## Bayes' theorem and applications
For events A and B with P(B) > 0:
P(A | B) = P(B | A) P(A) / P(B) = P(B | A)P(A) / Σ_i P(B | A_i)P(A_i), where the A_i partition S.
- Terminology: P(A) is the prior, P(B | A) the likelihood and P(A | B) the posterior.
- **Example:** a disease affects 1% of people; a test is 99% sensitive and 95% specific. A positive test gives P(disease | +) = 0.0099/(0.0099 + 0.0495) ≈ 0.167 - most positives are false.
- Applications: spam filtering (Naive Bayes), medical diagnosis, fault diagnosis.

## Statistical estimation and maximum likelihood
An estimator estimates a population parameter from a sample. Properties: unbiasedness (E(θ̂) = θ), consistency and efficiency (low variance).
- The method of moments equates sample moments to population moments.
- **Maximum likelihood estimator (MLE):** choose θ maximising the likelihood L(θ) = Π f(x_i; θ), or the log-likelihood ℓ(θ) = Σ log f(x_i; θ).
- Solve ∂ℓ/∂θ = 0 and check the second derivative.
- **Example:** for X_i ~ N(μ, σ²), the MLEs are μ̂ = x̄ and σ̂² = (1/n)Σ(x_i - x̄)² - note the divisor n, not n - 1.
- **Exam tip:** The MLE of a Bernoulli parameter p is the sample proportion x̄.

## Statistical summaries
Numeric summaries compress a dataset:
- Central tendency: mean (sensitive to outliers), median (robust), mode.
- Spread: range, interquartile range, variance, standard deviation.
- Five-number summary underlies the box plot.

## Correlation analysis
- Sample covariance: s_xy = Σ(x_i - x̄)(y_i - ȳ)/(n - 1).
- Pearson correlation r = s_xy/(s_x s_y), with -1 ≤ r ≤ 1.
- r = +1 is a perfect increasing linear relation, -1 decreasing, and 0 means no linear relation (though non-linear dependence may exist).
- Correlation measures linear association only and does not imply causation; Spearman's rank correlation handles monotone non-linear relations.
- Direct problems: compute the sums and substitute
r = [nΣxy - ΣxΣy] / √{[nΣx² - (Σx)²][nΣy² - (Σy)²]}.

## Regression analysis and least squares
Regression models the dependence of y on x:
- Simple linear regression: y = a + b x + ε, with least-squares estimators
b = Σ(x_i - x̄)(y_i - ȳ)/Σ(x_i - x̄)² = [nΣxy - ΣxΣy]/[nΣx² - (Σx)²] and a = ȳ - b x̄.
- The line passes through (x̄, ȳ); the residuals e_i = y_i - (a + b x_i) sum to zero.
- Coefficient of determination R² = 1 - SSE/SST is the fraction of variance explained.
- Predict with ŷ = a + b x for a new x.
- **Exam tip:** In simple linear regression, R² equals r².

## Quick self-check
1. State Bayes' theorem. - P(A | B) = P(B | A)P(A)/P(B).
2. What is the MLE of p for Bernoulli data? - The sample proportion.
3. What does r = 0 imply? - No linear association; it does not imply independence.
