# Advanced Topics in Machine Learning (CST396) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module reviews the machine-learning landscape and then develops the two classical regression families – linear/polynomial regression with regularisation – alongside discriminative and generative classifiers. It sets up the mathematical vocabulary (least squares, normal equations, generative vs discriminative) used throughout the course.

## Overview of machine learning
- **Supervised learning:** learns from labelled examples (classification, regression).
- **Semi-supervised learning:** uses a small labelled set with a large unlabelled set.
- **Unsupervised learning:** finds structure without labels (clustering, dimensionality reduction).
- **Reinforcement learning:** learns behaviour from reward signals.
**Exam tip:** Distinguish the paradigms by the kind of feedback: labels, no labels, partial labels, or rewards.

## Regression algorithms
- **Least-squares linear regression:** minimise ‖Xw − y‖², the sum of squared residuals.
- **Gradient descent:** iteratively update w ← w − η ∇L(w) – necessary for large data.
- **Closed form / normal equations:** setting the gradient to zero gives w = (XᵀX)⁻¹Xᵀy (when XᵀX is invertible).
- **Regularisation:** ridge (L2) adds λ‖w‖², giving w = (XᵀX + λI)⁻¹Xᵀy; LASSO (L1) adds λ‖w‖₁ and produces sparse solutions.
- **Polynomial regression:** expand features to x, x², x³, … and fit a linear model in that space – a nonlinear fit with linear-in-parameters training.
**Exam tip:** Ridge stabilises the normal equations when XᵀX is singular – a point often asked.

## Discriminative methods
Discriminative models learn p(y | x) directly (or a decision boundary).
- **Logistic regression:** p(y = 1 | x) = σ(w·x + b), trained by minimising cross-entropy; a linear decision boundary.
- **Decision tree learning:** recursively split on the feature that best reduces impurity (entropy/information gain or Gini); a full tree overfits, so pruning or depth limits are used.
- Strengths: little assumption about the data-generating process; often accurate with enough data.

## Generative methods
Generative models learn p(x, y) (or p(x | y) and p(y)) and use Bayes' rule to classify.
- **Naive Bayes:** assumes features are conditionally independent given the class; p(y | x) ∝ p(y) ∏ p(xᵢ | y). Fast and effective for text, despite the strong independence assumption.
- **Gaussian Discriminant Analysis (GDA):** models each class as a Gaussian p(x | y) = N(μ_y, Σ) with a shared (LDA) or per-class (QDA) covariance; the decision boundary is linear for shared covariance.
**Exam tip:** Compare generative vs discriminative: generative needs fewer data and can sample, but its modelling assumptions may be wrong; discriminative typically has lower asymptotic error.

## Quick self-check
1. What is the normal equation for linear regression? *w = (XᵀX)⁻¹Xᵀy.*
2. What does L1 regularisation encourage? *Sparse weights (feature selection).*
3. Which is generative: logistic regression or naive Bayes? *Naive Bayes – it models p(x, y).*
