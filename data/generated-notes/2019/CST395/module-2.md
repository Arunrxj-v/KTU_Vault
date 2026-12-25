# Neural Networks and Deep Learning (CST395) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces neural networks from the perceptron to the multilayer perceptron, explains their representation power and activation functions, and develops training by risk minimisation and backpropagation. It closes with the practical problems that arise when training networks and with typical applications.

## Single-layer perceptrons
A perceptron computes a weighted sum of inputs and applies a threshold: y = step(w·x + b).
- It can represent linearly separable functions (AND, OR) but not XOR.
- Learning rule: update w ← w + η(t − y)x for each misclassified example.
- Convergence is guaranteed for linearly separable data (perceptron convergence theorem).
**Exam tip:** The XOR limitation is the classic reason for moving to multilayer networks.

## Multilayer perceptrons (MLPs) and representation power
An MLP stacks layers of neurons with non-linear activations.
- With one hidden layer it is a universal approximator: it can approximate any continuous function on a compact set to arbitrary accuracy (given enough hidden units).
- Depth often gives better representation power than width alone.
- However, universal approximation says nothing about how easy the network is to train or how well it generalises.

## Activation functions
- **Sigmoid** σ(z) = 1/(1+e^−z): smooth, bounded, but saturates and gives vanishing gradients.
- **Tanh:** zero-centred version of the sigmoid, still saturating.
- **ReLU** max(0, z): cheap, does not saturate for positive inputs, but can "die" for negative inputs.
- **Softmax:** converts a vector of scores into a probability distribution, used for multi-class output.
**Exam tip:** Know the derivative of each function – backpropagation questions often require them.

## Risk minimisation and loss functions
Training minimises the expected risk R(θ) = E[L(f(x; θ), y)], approximated by the empirical average over the training set.
- Regression: squared error.
- Binary classification: binary cross-entropy.
- Multi-class classification: categorical cross-entropy.
- Regularised risk adds a penalty Ω(θ) such as λ‖θ‖².

## Training MLPs with backpropagation
Backpropagation computes the gradient of the loss with respect to every weight using the chain rule.
- Forward pass: compute activations layer by layer.
- Backward pass: compute the error at the output, then propagate δ⁽ˡ⁾ = (W⁽ˡ⁺¹⁾ᵀδ⁽ˡ⁺¹⁾) ⊙ f′(z⁽ˡ⁾) to earlier layers.
- Update parameters with gradient descent: θ ← θ − η∇θL.
**Exam tip:** Be able to state the chain rule form of the gradient for a two-layer network.

## Practical issues and applications
- **Overfitting:** low training error, high validation error – addressed with regularisation, more data or early stopping.
- **Vanishing/exploding gradients:** repeated multiplication by small or large derivatives makes deep layers hard to train.
- **Convergence difficulties:** poor learning rates, bad initialisation or ill-conditioned loss surfaces.
- **Local and spurious optima:** training may stop at a poor local minimum or a saddle point.
- **Computational challenges:** large parameter counts and data sets require GPUs and mini-batches.
- Applications: pattern recognition, speech, image classification, forecasting.

## Quick self-check
1. Why can a single perceptron not solve XOR? *XOR is not linearly separable.*
2. What does the universal approximation theorem guarantee for an MLP? *A one-hidden-layer MLP can approximate any continuous function on a compact set.*
3. What causes the vanishing gradient problem? *Repeated multiplication of small derivatives through many layers during backpropagation.*
