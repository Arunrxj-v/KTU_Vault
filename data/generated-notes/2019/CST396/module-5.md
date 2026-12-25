# Advanced Topics in Machine Learning (CST396) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers probabilistic graphical models, the inference and sampling methods used with them, and three generative deep models (autoencoders, VAEs and GANs). It connects classical probabilistic modelling to modern deep generative learning.

## Graphical models
- **Bayesian belief networks:** directed acyclic graphs where nodes are random variables and edges encode conditional dependencies; the joint distribution factorises as p(x) = ∏ᵢ p(xᵢ | parents(xᵢ)). They encode causal-style independence assumptions compactly.
- **Markov random fields (MRFs):** undirected graphs where the joint distribution factorises over maximal cliques (e.g. p(x) = (1/Z) ∏ ψ_c(x_c)); the partition function Z is usually intractable.
**Exam tip:** Directed models give conditional factorisation; undirected models give clique potentials and a normalising constant.

## Inference on chains and factor graphs
- Inference means computing marginals or the partition function.
- On a chain (e.g. a hidden Markov model), the forward–backward algorithm computes marginals in time linear in the length.
- A factor graph represents the factorisation as variable and factor nodes; the sum-product algorithm passes messages along the graph to compute marginals exactly on trees.

## Inference on clique trees
- A clique tree (junction tree) organises the graph into a tree of cliques with the running-intersection property.
- Belief propagation on the clique tree gives exact marginals for chordal graphs; constructing one uses triangulation of the graph.
- Cost is exponential in the treewidth, so it is practical only for sparse graphs.

## Monte Carlo methods
Approximate inference by sampling.
- **Basic sampling:** draw from simple distributions (uniform, inverse transform) to build estimators.
- **Rejection sampling:** propose from q and accept with probability p*(x)/Mq(x); wasteful when acceptance is low.
- **Importance sampling:** E_p[f] ≈ Σ wᵢf(xᵢ) with w = p(x)/q(x); works even when p is unnormalised.
- **Markov chain Monte Carlo (MCMC):** construct a Markov chain whose stationary distribution is p (Metropolis–Hastings accepts moves with probability min(1, p(x′)q(x|x′)/(p(x)q(x′|x)))).
- **Gibbs sampling:** a special case that resamples one variable at a time from its conditional distribution.
**Exam tip:** MCMC trades exactness for scalability – samples become dependent, so burn-in and mixing matter.

## Variational methods
- Approximate an intractable posterior p(z|x) with a tractable family q(z).
- Minimise KL(q ‖ p) – equivalent to maximising the evidence lower bound (ELBO): E_q[log p(x, z) − log q(z)].
- Mean-field approximation assumes q factorises over variables; the result is a fast, deterministic but biased approximation.

## Generative deep models
- **Autoencoder:** an encoder maps x to a latent z and a decoder reconstructs x, trained to minimise reconstruction error. It compresses but is not a proper generative model.
- **Variational AutoEncoder (VAE):** the encoder outputs q(z|x) (mean and variance), the decoder is p(x|z); training maximises the ELBO with the reparameterisation trick, and sampling z ~ N(0, I) generates new data. It gives smooth latents but can produce blurry outputs.
- **Generative Adversarial Network (GAN):** a generator and a discriminator trained adversarially – the discriminator distinguishes real from fake samples and the generator tries to fool it. GANs produce sharp samples but can be unstable to train (mode collapse).
**Exam tip:** VAE uses likelihood-based training with an approximate posterior; GAN uses an adversarial objective with no explicit likelihood.

## Quick self-check
1. How does an MRF define a joint distribution? *As a product of clique potentials divided by a partition function Z.*
2. What does the sum-product algorithm compute on a tree factor graph? *Exact marginals via message passing.*
3. What does the VAE ELBO trade off? *Reconstruction quality against the KL divergence from the prior.*
