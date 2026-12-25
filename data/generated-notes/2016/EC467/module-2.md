# Pattern Recognition (EC467) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module addresses how the parameters of probability models are learned from data (maximum likelihood, EM and Bayesian estimation), why high dimensionality is dangerous, how to reduce it (Fisher discriminant analysis and PCA), and two important probabilistic models: hidden Markov models and Gaussian mixtures.

## Maximum-Likelihood Estimation
The likelihood L(θ) = Π p(xi|θ) is the probability of the observed data as a function of the parameters. The maximum-likelihood estimate θ̂ = argmax L(θ), usually found by maximising the log-likelihood and solving ∂lnL/∂θ = 0.
For a Gaussian, the MLEs are the sample mean μ̂ = (1/n)Σxi and covariance Σ̂ = (1/n)Σ(xi−μ̂)(xi−μ̂)ᵀ. MLE is consistent and asymptotically efficient, but needs sufficient data and can overfit.

## Expectation-Maximization and Bayesian Parameter Estimation
**EM** handles missing variables (e.g. class labels) by iterating:
- E-step: compute expected responsibilities (posterior of latent variables given current parameters).
- M-step: maximise the expected complete-data log-likelihood.
EM increases the likelihood at each iteration but converges only to a local optimum.
**Bayesian estimation** treats θ as a random variable with a prior p(θ) and computes the posterior p(θ|D) ∝ p(D|θ)p(θ). Prediction averages over the posterior, which accounts for uncertainty; a conjugate prior (e.g. Gaussian-Gaussian) gives a closed form.

## Feature Extraction, Dimensionality and the Curse of Dimensionality
Features are measurable properties; dimensionality is the number of features. The **curse of dimensionality:** as d grows, the volume of the space grows exponentially, data become sparse, density estimation and distance-based methods degrade, and the required sample size explodes. More features do not automatically improve classification.

## Fisher Discriminant Analysis and PCA
- **Fisher discriminant analysis (FDA):** finds the projection w maximising between-class scatter over within-class scatter: J(w) = wᵀSBw / wᵀSWw, with SB and SW the between- and within-class scatter matrices. The optimum solves SBw = λSWw, yielding at most (number of classes − 1) discriminant directions.
- **Principal component analysis (PCA):** finds orthogonal directions of maximum variance. Compute the covariance matrix, its eigenvectors and eigenvalues, and keep the top-k components; it is unsupervised and minimises reconstruction error, but ignores class labels.

## Hidden Markov Models and Gaussian Mixture Models
- **HMM:** a sequence model with hidden states, transition matrix A, emission distributions B and initial distribution π, denoted λ = (A,B,π). Key problems: evaluation (forward algorithm), decoding (Viterbi), and training (Baum-Welch, an EM variant). Used in speech recognition and sequence tagging.
- **Gaussian mixture model (GMM):** p(x) = Σk πk N(x|μk,Σk), a flexible density; trained by EM. It is the classic generative classifier and emission model for HMMs. **Exam tip:** write the EM updates for a GMM - a frequent question.

## Quick self-check
1. What are the MLE mean and variance of a Gaussian sample? - Sample mean and (biased) sample covariance.
2. What does PCA maximise? - Projected variance, equivalently minimising reconstruction error.
3. Which algorithm trains an HMM? - Baum-Welch (forward-backward EM).

