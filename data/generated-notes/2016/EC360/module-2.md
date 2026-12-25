# Soft Computing (EC360) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers supervised neural network models - the perceptron, the adaptive linear neuron (ADALINE) and the backpropagation network - along with the fundamentals of fuzzy sets: properties, operations and membership functions.

## Perceptron networks
- A single-layer feed-forward network with a hard-limiting activation; output `y = f(Σ wi xi + b)`.
- **Learning rule:** `wi(new) = wi(old) + η (t − y) xi`, where `t` is the target, `y` the output, and `η` the learning rate. If the output is correct, no change; otherwise weights move toward the target.
- Convergence is guaranteed only for linearly separable problems (perceptron convergence theorem) - XOR fails, which motivated multilayer networks.
- **Training algorithm:** initialize weights; for each sample compute output; update if wrong; repeat until all samples classify correctly.
- **Exam tip:** perform one or two epochs by hand on a small truth table - exam questions often ask for exactly that.

## Supervised and unsupervised learning
- **Supervised:** input-output pairs are given; the network minimizes the error (perceptron, ADALINE, backpropagation).
- **Unsupervised:** no target output; the network discovers structure (clustering, Hebbian/competitive learning).
- Semi-supervised and reinforcement learning sit between these.

## ADALINE (Adaptive Linear Neuron)
- Architecture: inputs with weights and a bias, a linear combiner, and a bipolar threshold only at output time; training uses the **linear output** before the threshold.
- **LMS (delta) rule:** `w(new) = w(old) + η (t − y_lin) x`, minimizing the mean squared error `E = ½ Σ (t − y_lin)²`.
- Training algorithm: initialize small random weights; for each pattern compute `y_lin = Σ wx + b`; update weights by the delta rule; repeat until the total error is below a threshold.
- Advantage over the perceptron: the error surface is quadratic, so gradient descent converges smoothly.
- **Exam tip:** distinguish the perceptron rule (uses thresholded output) from the ADALINE rule (uses linear output).

## Backpropagation network
- Multilayer feed-forward network trained by gradient descent on the squared error, using the chain rule (generalized delta rule).
- Weight update for output layer: `δj = (tj − yj) f'(netj)`; for hidden layer: `δj = f'(netj) Σ δk wjk`.
- `wji(new) = wji(old) + η δj xi` (plus momentum `α Δw(previous)` to speed up and smooth learning).
- Training: forward pass → error → backward pass → update, epoch after epoch.
- Issues: local minima, slow convergence, overfitting, vanishing gradients with sigmoid layers.
- **Exam tip:** write the two δ formulas correctly - they carry most of the marks.

## Fuzzy sets - properties and operations
- A fuzzy set in universe X: `A = {(x, μA(x)) | x ∈ X}`, with `μA: X → [0,1]`.
- Properties: support (`μ > 0`), core (`μ = 1`), boundary, height, normalized (height 1), convexity, cardinality.
- Operations: union `μA∪B = max(μA, μB)`, intersection `min(μA, μB)`, complement `1 − μA`; algebraic product and sum also exist.
- Laws like excluded middle do not hold: `A ∪ A' ≠ X` in general.

## Fuzzy membership functions
- Common shapes: triangular `(a, b, c)`, trapezoidal `(a, b, c, d)`, Gaussian `exp(−((x−c)/σ)²/2)`, sigmoidal and S/Z curves.
- Choice depends on the concept modeled; the shape and overlap determine the rules' behaviour.
- **Exam tip:** draw the triangle and trapezoid with coordinates labeled - a reliable 2-mark answer.

## Quick self-check
1. What is the perceptron learning rule? - `w(new) = w(old) + η(t − y)x`.
2. Which network uses the LMS rule? - ADALINE.
3. Define the height of a fuzzy set. - The maximum membership value: `h(A) = sup μA(x)`.
