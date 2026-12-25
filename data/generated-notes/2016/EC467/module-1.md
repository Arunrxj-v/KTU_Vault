# Pattern Recognition (EC467) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces what a pattern recognition system is, how it is designed and where it is applied, then develops the statistical foundation: probability review, Gaussian density, Bayes decision theory and the resulting classifiers and decision surfaces.

## Basics of Pattern Recognition Systems
A pattern recognition system assigns an input observation (an image, a waveform, a feature vector) to one of several classes. Its main components are sensing/input, preprocessing, feature extraction, classification, and post-processing/decision.
- **Classification** labels an object; **clustering** groups unlabeled objects.
- **Supervised** learning uses labeled examples; **unsupervised** learning does not.
- **Parametric** methods assume a known density form; **non-parametric** methods do not.
Applications include OCR, speech recognition, biometrics, medical diagnosis, industrial inspection, remote sensing and spam filtering.

## Design and Life Cycle
The pattern recognition life cycle: problem definition and data collection → preprocessing and feature extraction → model/classifier selection → training/parameter estimation → evaluation on held-out data → deployment and monitoring. Design issues include the curse of dimensionality, limited training data, class imbalance, overfitting, and the choice of a suitable error criterion.

## Probability Review and Gaussian Distribution
Recall random variables, joint and conditional probability, independence, expectation and variance. Bayes' rule is P(ωj|x) = p(x|ωj)P(ωj)/p(x), where p(x) is the evidence, P(ωj) the prior and P(ωj|x) the posterior.
The univariate Gaussian is p(x) = (1/(σ√(2π)))·exp(−(x−μ)²/(2σ²)). In d dimensions:
p(x) = 1/((2π)^(d/2)|Σ|^(1/2)) · exp(−½(x−μ)ᵀΣ⁻¹(x−μ)),
where μ is the mean vector and Σ the covariance matrix.

## Bayes Decision Theory and Classifiers
For two classes with known priors and class-conditional densities, the Bayes decision rule chooses the class with the maximum posterior:
- Decide ω1 if p(x|ω1)P(ω1) > p(x|ω2)P(ω2).
- Likelihood ratio test: p(x|ω1)/p(x|ω2) > P(ω2)/P(ω1).
**Minimum error** minimises the probability of error. **Minimum risk** minimises expected loss using a cost matrix λij: choose the class minimising R(αi|x) = Σj λij P(ωj|x). Bayes risk is the best achievable average loss.
For the zero-one loss, minimum risk reduces to minimum error. For Gaussian classes with equal covariance, the decision boundary is linear; with different covariances it is quadratic.

## Normal Density, Discriminant Functions and Decision Surfaces
A discriminant function gi(x) is a function such that x is assigned to the class with the largest gi(x).
For Gaussian classes, gi(x) = ln p(x|ωi) + ln P(ωi). With equal covariance matrices this becomes a linear discriminant gi(x) = wiᵀx + wi0, where wi = Σ⁻¹μi. With arbitrary covariances it is quadratic: gi(x) = −½(x−μi)ᵀΣi⁻¹(x−μi) − ½ln|Σi| + ln P(ωi).
The **decision surface** is the set where gi(x) = gj(x) - a hyperplane for equal covariance and a quadratic surface otherwise. **Exam tip:** derive the linear discriminant for equal-covariance Gaussians - a standard long question.

## Quick self-check
1. State Bayes' rule for classification. - P(ωj|x) = p(x|ωj)P(ωj)/p(x).
2. When is the Gaussian Bayes boundary linear? - When both classes share the same covariance matrix.
3. What does minimum-risk classification minimise? - Expected loss (Bayes risk), using a cost matrix.
