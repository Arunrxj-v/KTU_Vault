# Neural Networks and Deep Learning (CST395) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from shallow networks to deep learning: the idea of a deep feedforward network, the difficulties of training many layers, the optimisation algorithms commonly used, and the regularisation techniques that control overfitting. It is the "how to train it" module that underpins CNNs and RNNs later.

## Introduction to deep learning and deep feedforward networks
Deep learning uses models with many composed layers that learn representations automatically.
- A deep feedforward network is a chain f(x) = f⁽ᵏ⁾(…f⁽²⁾(f⁽¹⁾(x))…), with no feedback connections.
- Depth allows hierarchical features: edges → shapes → objects in images; characters → words → meaning in text.
- Learning is end-to-end: representations are trained by gradient-based optimisation rather than hand-designed.
**Exam tip:** "Deep" refers to the number of composed layers, not the number of parameters.

## Training deep models
Deep networks are harder to train than shallow ones.
- Non-convex loss surfaces with plateaus, saddle points and poor conditioning.
- Gradients vanish or explode through many layers.
- Large data and parameter counts make exact optimisation expensive.
- Regularisation is essential because capacity is large relative to data.

## Optimisation techniques
- **Gradient descent (GD):** θ ← θ − η∇θL, using the whole dataset per step – stable but slow.
- **GD with momentum:** v ← βv + (1−β)∇θL; θ ← θ − ηv – accumulates velocity and damps oscillation.
- **Nesterov accelerated GD (NAG):** evaluates the gradient at the look-ahead point θ − ηv, giving a corrective "peek" that converges faster than plain momentum.
- **Stochastic GD (SGD):** uses a mini-batch estimate of the gradient – noisy but cheap, and noise can help escape sharp minima.
- **AdaGrad:** scales the learning rate per parameter by the accumulated squared gradients: θᵢ ← θᵢ − η∇ᵢ / √(Gᵢ + ε) – good for sparse features, but the rate decays to zero.
- **RMSProp:** fixes AdaGrad's decay with an exponentially weighted average: E[g²] ← ρE[g²] + (1−ρ)g².
- **Adam:** RMSProp plus momentum (first and second moment estimates with bias correction) – a strong default choice.
**Exam tip:** Know which algorithm each idea builds on: momentum → NAG; AdaGrad → RMSProp → Adam.

## Regularisation techniques
- **L1 regularisation:** adds λ‖θ‖₁, which encourages sparsity.
- **L2 regularisation:** adds λ‖θ‖₂², which keeps weights small and smooths the function.
- **Early stopping:** stop when validation error stops improving; it restricts how far the weights travel.
- **Dataset augmentation:** create label-preserving variants (crops, flips, noise) to enlarge the effective data.
- **Parameter sharing and tying:** force groups of weights to be equal (e.g. a convolution kernel), reducing capacity sensibly.
- **Injecting noise at input:** makes the model robust to small input perturbations (also a form of data enrichment).
- **Ensemble methods:** average several models to reduce variance.
- **Dropout:** randomly zero units (and rescale) during training, which prevents co-adaptation and approximates model averaging.
**Exam tip:** Dropout is disabled at inference time – remember the train/test difference.

## Parameter initialization
Initialisation determines the scale of activations and gradients.
- Zero initialisation is bad: all neurons stay symmetric and learn the same thing.
- Random small weights break symmetry; too small causes vanishing signals, too large causes exploding signals.
- Xavier/Glorot initialisation balances variance across layers for tanh/sigmoid; He initialisation is adjusted for ReLU.

## Quick self-check
1. What does momentum add to gradient descent? *A velocity term that accumulates past gradients and damps oscillations.*
2. Which optimiser combines RMSProp with first-moment momentum? *Adam.*
3. Why does dropout reduce overfitting? *It prevents units from co-adapting and acts like an ensemble of sub-networks.*
