# Concepts In Machine Learning (CST383) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers two powerful families of models: neural networks, built from layers of weighted sums and non-linear activations trained by backpropagation, and support vector machines, which seek the maximum-margin separating surface and use kernels to handle non-linear data.

## Multilayer Feed-Forward Networks
A multilayer perceptron stacks layers of units: `a^(l) = g(W^(l) a^(l-1) + b^(l))`, with the input `a^(0) = x`.
- Each layer computes an affine transformation followed by a non-linear activation; without the non-linearity, any depth collapses to one linear map.
- A network with at least one hidden layer can approximate any continuous function (universal approximation), given enough units.
- Depth encourages hierarchical features, while width increases capacity within a layer.
**Exam tip:** Be able to write the forward pass for a small network and count its parameters.

## Activation Functions
- **Sigmoid:** `σ(z) = 1/(1+e^-z)`, range (0,1), smooth but saturates and suffers vanishing gradients; historically the default for hidden and output layers.
- **Tanh:** `tanh(z)`, range (-1,1), zero-centred (easier optimisation than sigmoid) but still saturates.
- **ReLU:** `max(0,z)`, cheap, non-saturating for positive inputs, promotes sparse activations; can suffer "dying ReLU" if units stay negative.
**Exam tip:** Compare saturation, gradient flow and computational cost of these three.

## Backpropagation
Backpropagation computes gradients by applying the chain rule layer by layer.
1. Forward pass: store each `z^(l)` and `a^(l)`.
2. Output error: `δ^(L) = ∇_a L ⊙ g'(z^(L))` (for squared loss and sigmoid, `δ = (a - y) ⊙ g'(z)`).
3. Backward pass: `δ^(l) = ((W^(l+1))ᵀ δ^(l+1)) ⊙ g'(z^(l))`.
4. Parameter gradients: `∂L/∂W^(l) = δ^(l) (a^(l-1))ᵀ`, `∂L/∂b^(l) = δ^(l)`.
Then update with gradient descent. Cost is roughly proportional to one forward pass.
**Exam tip:** Derive `δ` for a two-layer network; showing the chain rule explicitly earns marks.

## Maximum Margin Classification
An SVM separates classes with a hyperplane `wᵀx + b = 0`, choosing the one with the largest margin.
- The distance of a point from the hyperplane is `|wᵀx + b| / ||w||`; the margin between the support vectors is `2/||w||`.
- Maximising the margin means minimising `½||w||²` subject to `yi(wᵀxi + b) ≥ 1`.
- The solution depends only on the support vectors (points on the margin), and the dual formulation exposes inner products for the kernel trick.
**Exam tip:** Explain geometrically why maximising the margin improves generalisation.

## Soft Margin SVM
Real data are rarely perfectly separable, so slack variables allow violations:
`min ½||w||² + C Σ ξi` subject to `yi(wᵀxi + b) ≥ 1 - ξi`, `ξi ≥ 0`.
- `C` controls the trade-off: a large `C` penalises violations (low bias, high variance), a small `C` tolerates them (high bias, low variance).
- It is equivalent to minimising the hinge loss plus an L2 regulariser.
**Exam tip:** Link `C` to the bias-variance trade-off and to the number of margin errors.

## Non-linear SVM and Kernels
When classes are not linearly separable, map data to a higher-dimensional space where they are: `K(x, z) = φ(x)ᵀφ(z)`.
- **Polynomial kernel:** `K(x,z) = (1 + xᵀz)^d`, captures feature interactions up to degree `d`.
- **RBF (Gaussian) kernel:** `K(x,z) = exp(-||x - z||² / (2σ²))`, corresponds to an infinite-dimensional feature space; `σ` controls locality.
- Valid kernels must satisfy Mercer's condition (positive semi-definite Gram matrix). The kernel trick avoids computing `φ` explicitly.
**Exam tip:** Show that the kernel appears only as inner products in the dual, which is why it is computationally attractive.

## Quick self-check
1. *Why is a non-linear activation essential in an MLP?* - Otherwise the composition of layers is still linear.
2. *What does backpropagation compute?* - The gradient of the loss with respect to every weight and bias.
3. *What is the role of C in a soft-margin SVM?* - It sets the penalty for margin violations, trading bias against variance.
