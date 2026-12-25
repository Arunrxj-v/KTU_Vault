# Concepts In Deep Learning (CST384) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds from the single perceptron to multi-layer networks and the backpropagation algorithm that trains them. It then frames training as optimization: gradient-based methods, the linear least-squares special case, stochastic gradient descent, and the practical challenges of building learning algorithms.

## The Perceptron
A perceptron computes `y = f(w·x + b)` with a step activation for binary classification. The perceptron learning rule updates weights only on mistakes:
`w <- w + η (y - ŷ) x`, `b <- b + η (y - ŷ)`.
The perceptron convergence theorem guarantees termination on linearly separable data, but the rule cannot solve XOR - a non-linear problem - because a single linear boundary is insufficient. This limitation motivates multilayer networks.

## Gradient Descent Solution for Perceptron
Replace the step function with a differentiable activation and minimise a loss such as the squared error `L = ½(y - ŷ)²`:
`w <- w - η ∂L/∂w`, with `∂L/∂w = -(y - ŷ) f'(z) x`.
Gradient descent moves parameters in the direction of steepest decrease. The learning rate `η` controls step size: too small means slow convergence, too large causes oscillation or divergence.

## Multilayer Perceptron (MLP)
An MLP stacks layers: `h₁ = f(W₁x + b₁)`, `h₂ = f(W₂h₁ + b₂)`, ..., `ŷ = g(W_Lh_{L-1} + b_L)`.
- Hidden layers let the network learn non-linear feature representations; a network with at least one hidden layer and non-linear activations is a universal approximator.
- Depth improves representational efficiency, but training becomes non-convex.
- Output activation depends on the task: sigmoid for binary, softmax for multiclass, linear for regression.

## Activation Functions
- **Sigmoid:** `σ(z) = 1/(1+e^{-z})`, output in (0,1); saturates and causes vanishing gradients.
- **Tanh:** `tanh(z)`, zero-centred, range (-1,1); still saturates.
- **ReLU:** `max(0, z)`; cheap, mitigates vanishing gradients, but can produce dead units.
- **Softmax:** converts a vector into a probability distribution.
Non-linearity is essential: without it, stacked layers collapse into a single linear map.

## Architecture Design
Choices include the number of layers and units, activation functions, weight initialisation (Xavier/He), regularisation, loss function and optimiser. Start simple, validate with a held-out set, and scale capacity only when the model underfits.

## Chain Rule and Backpropagation
Backpropagation applies the chain rule to compute gradients efficiently:
`∂L/∂W_l = δ_l a_{l-1}^T`, `δ_l = (W_{l+1}^T δ_{l+1}) ⊙ f'(z_l)`, with `δ_L = ∇_a L ⊙ g'(z_L)`.
- Forward pass caches activations; backward pass propagates errors from output to input.
- Cost is roughly the same as the forward pass, far cheaper than numerical differentiation.
- Update: `W_l <- W_l - η ∂L/∂W_l`.
**Exam tip:** Derive the two-layer case and show both weight-gradient formulas - a standard exam derivation.

## Gradient-Based Optimization
General framework: `θ_{t+1} = θ_t - η ∇L(θ_t)`. Variants include batch gradient descent (exact gradient, slow), momentum, Nesterov, RMSProp and Adam. For linear least squares, `L = ||Xθ - y||²`, the gradient `∇L = 2Xᵀ(Xθ - y)` gives the normal equations `θ = (XᵀX)^{-1}Xᵀy` - a closed-form solution. For large `X`, iterative descent is preferable to inverting the matrix.

## Stochastic Gradient Descent (SGD)
SGD estimates the gradient from a mini-batch `B`:
`θ <- θ - η (1/|B|) Σ ∇ℓ(θ; x_i, y_i)`.
- Noise helps escape shallow minima and is much cheaper per iteration.
- Mini-batch size trades gradient accuracy against hardware efficiency.
- Shuffling data each epoch avoids ordering bias; decaying learning rates help convergence.

## Building ML Algorithms and Challenges
A practical pipeline: collect and clean data -> split -> choose model and loss -> train -> validate -> tune -> test -> deploy and monitor. Challenges include insufficient or unrepresentative data, overfitting, vanishing/exploding gradients, local minima and saddle points, ill-conditioning, slow convergence, hyperparameter search, and computational cost. Remedies include normalisation, better initialisation, ReLU, batch normalisation, regularisation, early stopping and adaptive optimisers.

## Quick self-check
1. *Why can a single perceptron not learn XOR?* - XOR is not linearly separable, and a perceptron draws only one linear boundary.
2. *What is the role of the chain rule in backpropagation?* - It composes local derivatives layer by layer to obtain the gradient of the loss with respect to every weight.
3. *Give the closed-form least-squares solution.* - `θ = (XᵀX)^{-1}Xᵀy` (normal equations).
