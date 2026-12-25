# Concepts In Machine Learning (CST383) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the two core supervised settings: regression, where the output is continuous, and classification, where it is categorical. It develops linear regression from one variable to many, two solution methods (gradient descent and the normal equation), the overfitting problem, and four classic classifiers: logistic regression, the perceptron, naive Bayes and the ID3 decision tree.

## Linear Regression with One Variable
The hypothesis is `h(x) = θ0 + θ1 x`, a straight line fitted to data.
- The squared-error cost is `J(θ) = (1/2m) Σ (h(xi) - yi)^2`.
- Minimising `J` gives the least-squares line; for one variable, `θ1 = Cov(x,y)/Var(x)` and `θ0 = ȳ - θ1 x̄`.
- Residual plots reveal whether a linear fit is appropriate.
**Exam tip:** Know both the closed-form solution and the gradient-descent updates for this simple case.

## Multiple Linear Regression and the Matrix Method
With `n` features, `h(x) = θ0 + θ1x1 + ... + θnxn = θᵀx` (absorbing `x0 = 1`).
Stack the examples into `X` (m x (n+1)) and targets into `y`. The cost is `J(θ) = (1/2m) ||Xθ - y||^2`, and the normal equation is:
`θ = (XᵀX)^-1 Xᵀy`.
- It is exact, requires no learning rate, but costs roughly `O(n^3)` to invert and needs `XᵀX` to be invertible (or use the pseudo-inverse).
- Feature scaling and adding polynomial terms are common extensions.
**Exam tip:** Compare the normal equation (exact, expensive) with gradient descent (iterative, cheaper for many features).

## Gradient Descent
An iterative optimiser that repeatedly steps in the direction of steepest descent:
`θj := θj - α ∂J/∂θj`, where for linear regression `∂J/∂θj = (1/m) Σ (h(xi) - yi) xij`.
- `α` is the learning rate: too small converges slowly, too large can diverge.
- Feature scaling speeds up convergence; batch, stochastic and mini-batch variants trade accuracy for speed.
**Exam tip:** Plotting the cost against iterations should show a monotone decrease; a rising curve usually means `α` is too large.

## Overfitting in Regression
Overfitting means the model captures noise rather than the underlying pattern: training error keeps falling while validation error rises, typical of high-degree polynomial fits.
- Remedies: more training data, regularisation (ridge/L2 or lasso/L1), feature selection, and cross-validation to choose model complexity.
- Underfitting is the opposite: both training and validation error are high.
**Exam tip:** Distinguish overfitting (high variance) from underfitting (high bias) using the two error curves.

## Logistic Regression
A linear classifier for probabilities: `h(x) = σ(θᵀx)` with `σ(z) = 1/(1+e^-z)`.
- The decision boundary `θᵀx = 0` corresponds to probability 0.5.
- The cost is the cross-entropy `J(θ) = -(1/m) Σ [y log h(x) + (1-y) log(1-h(x))]`, derived from Bernoulli likelihood; the gradient has the same form as linear regression.
- It outputs calibrated probabilities; softmax extends it to multiple classes.
**Exam tip:** Explain why squared error is a poor cost for the sigmoid (non-convex), whereas cross-entropy is convex.

## Perceptron
The perceptron is a linear threshold classifier: output `y = sign(wᵀx + b)`.
- On each misclassified example, update `w := w + η yi xi` and `b := b + η yi`.
- The perceptron convergence theorem guarantees a finite number of mistakes if the data are linearly separable.
- It gives a hard decision only, with no probability estimate, and does not converge on non-separable data.
**Exam tip:** Trace a few updates by hand on a small linearly separable dataset.

## Naive Bayes
A generative probabilistic classifier using Bayes' rule with a strong independence assumption:
`p(y|x) ∝ p(y) Πj p(xj|y)`.
- Variants: Gaussian (continuous features), Multinomial (word counts), Bernoulli (presence/absence).
- Laplace smoothing avoids zero probabilities; it is fast, works well for text, but the independence assumption is often false.
**Exam tip:** Remember that the denominator `p(x)` is ignored for classification because it is constant across classes.

## Decision Tree Learning with ID3
ID3 grows a tree top-down by choosing, at each node, the attribute with the highest information gain.
- Entropy: `H(S) = - Σ p_i log2 p_i`.
- Information gain: `IG(S, A) = H(S) - Σv (|Sv|/|S|) H(Sv)`.
- Stop when the node is pure, no attributes remain, or a pruning criterion fires; it prefers attributes with many values and does not handle continuous attributes without modification (C4.5 adds gain ratio and binary splits).
**Exam tip:** Be prepared to compute entropy and information gain for a small table and draw the resulting tree.

## Quick self-check
1. *What does the normal equation give?* - The exact least-squares parameter vector `(XᵀX)^-1 Xᵀy`.
2. *Why is the perceptron limited?* - It only converges for linearly separable data and gives no probability.
3. *What criterion does ID3 use to split?* - Information gain (entropy reduction).
