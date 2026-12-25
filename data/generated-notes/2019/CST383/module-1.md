# Concepts In Machine Learning (CST383) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the foundation of machine learning: the main learning paradigms, distinguished by the kind of supervision available, and the statistical machinery for estimating model parameters from data. It closes with the Bayesian view, which treats parameters as random variables and leads naturally to maximum a posteriori estimation and predictive distributions.

## Machine Learning Paradigms
A learning paradigm is defined by what information the learner receives during training.
- **Supervised learning:** every example carries a label; the goal is to learn a mapping `f: X -> Y` (regression for continuous `Y`, classification for discrete `Y`).
- **Semi-supervised learning:** a small labelled set is combined with a large unlabelled set, typically through self-training, label propagation or graph-based regularisation.
- **Unsupervised learning:** no labels; the goal is to discover structure such as clusters, latent factors or low-dimensional representations.
- **Reinforcement learning:** an agent interacts with an environment, observes states, takes actions and receives rewards, learning a policy that maximises expected return while balancing exploration and exploitation.
**Exam tip:** Distinguish the paradigms by label availability and feedback type (labels, structure, or reward), not by the algorithm used.

## Maximum Likelihood Estimation (MLE)
MLE chooses the parameter value that makes the observed data most probable. For iid samples `D = {x1,...,xn}` from `p(x|θ)`:
`L(θ) = Π p(xi|θ)`, and `θ_MLE = argmax_θ ℓ(θ)`, where `ℓ(θ) = Σ log p(xi|θ)`.
- The log turns the product into a sum, so the gradient is easier to optimise.
- For a Bernoulli variable the MLE is the observed frequency, `p = h/n`; for a Gaussian it gives the sample mean and the biased variance dividing by `n`.
- MLE is consistent and asymptotically efficient, but it can overfit small samples and has no mechanism for prior belief.
**Exam tip:** Show the derivative of the log-likelihood, set it to zero, and solve; this is the standard derivation question.

## Maximum A Posteriori (MAP) Estimation
MAP adds a prior `p(θ)` and maximises the posterior:
`θ_MAP = argmax_θ p(θ|D) = argmax_θ [ℓ(θ) + log p(θ)]`.
- With a uniform prior, MAP reduces exactly to MLE.
- A Gaussian prior adds an L2 penalty; a Laplace prior adds an L1 penalty, so MAP is a regularised estimator.
- For a Beta(α, β) prior with Bernoulli data, `θ_MAP = (h + α - 1)/(n + α + β - 2)`.
**Exam tip:** Be ready to explain MAP as "MLE plus a penalty term" and to relate the prior to regularisation.

## Bayesian Formulation
The Bayesian approach treats `θ` as a random variable and reasons with distributions rather than a single point estimate:
`p(θ|D) = p(D|θ) p(θ) / p(D)`, and prediction integrates over the posterior, `p(x_new|D) = ∫ p(x_new|θ) p(θ|D) dθ`.
- The denominator `p(D)` is the evidence or marginal likelihood, useful for model comparison.
- Conjugate pairs (Beta-Bernoulli, Gaussian-Gaussian) give closed-form posteriors; otherwise use MCMC or variational inference.
- The posterior predictive averages over many parameter settings, which usually yields better-calibrated uncertainty than MAP.
**Exam tip:** State clearly that MAP returns a point estimate from the posterior, while the Bayesian predictive distribution integrates over all parameter values.

## Quick self-check
1. *Which paradigm learns from a few labels plus many unlabelled examples?* - Semi-supervised learning.
2. *What is the MLE for a coin showing 7 heads in 10 tosses?* - `p = 0.7`.
3. *When does MAP equal MLE?* - When the prior is uniform (constant), so it does not change the maximiser.
