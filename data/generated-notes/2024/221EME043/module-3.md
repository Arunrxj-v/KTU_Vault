# Soft Computing Techniques (221EME043) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces artificial neural networks: the artificial neuron, activation functions, perceptrons, learning rules, and common architectures such as multilayer feedforward networks and radial basis functions.

## The artificial neuron

A neuron computes a weighted sum of inputs plus bias and passes it through an activation function:
\[
y = f\left(\sum_i w_i x_i + b\right)
\]

Key points:
- Weights represent learned connection strengths; bias shifts the activation.
- Common activations: step, sigmoid \(\sigma(z)=\frac{1}{1+e^{-z}}\), tanh, ReLU \(\max(0,z)\), softmax for classification.

Tiny example: \(w=[0.5,-0.2]\), \(x=[2,1]\), \(b=-0.1\) → \(z = 1.0 - 0.2 - 0.1 = 0.7\); with a step function at 0, output = 1.

**Exam tip:** Draw and explain the neuron model with inputs, weights, summation, activation and output.

## Perceptron and learning rule

The perceptron is a single-layer linear classifier. Its learning rule updates weights only when the output is wrong:
\[
w_i \leftarrow w_i + \eta\,(t - y)\,x_i
\]
where \(t\) is the target, \(y\) the output and \(\eta\) the learning rate.

Key points:
- Converges for linearly separable data (perceptron convergence theorem).
- Cannot solve XOR – the classic limitation motivating multilayer networks.

## Multilayer feedforward networks

A multilayer perceptron (MLP) has an input layer, one or more hidden layers and an output layer.

Backpropagation algorithm:
1. Forward pass: compute outputs layer by layer.
2. Compute error, e.g. \(E = \frac{1}{2}\sum (t_j - y_j)^2\).
3. Backward pass: propagate gradients using the chain rule.
4. Update weights: \(w \leftarrow w - \eta \frac{\partial E}{\partial w}\).

Key points:
- Sigmoid/ReLU non-linearity in hidden layers gives universal approximation capability.
- Learning rate, momentum, weight initialisation and regularisation affect convergence.
- Risks: overfitting, local minima, slow training.

**Exam tip:** Write the backpropagation weight update for an output neuron: \(\Delta w_{ji} = \eta (t_j - y_j) f'(z_j) x_i\).

## Radial basis function (RBF) networks

RBF networks use hidden units with radial activation, typically Gaussian:
\[
\phi_k(x) = \exp\left(-\frac{\|x - c_k\|^2}{2\sigma_k^2}\right)
\]
and output \(y = \sum_k w_k \phi_k(x)\).

Key points:
- Hidden layer represents localised prototypes \(c_k\).
- Training is often two-stage: choose centres (clustering), then solve linear weights.
- Fast training and good interpolation; MLPs may generalise better with more data.

## Other architectures and applications

- Self-organising maps (Kohonen) for unsupervised clustering.
- Hopfield networks for associative memory.
- Deep networks for image, speech and language tasks.
- Applications: pattern recognition, prediction, control, fault diagnosis.

## Quick self-check
1. Write the neuron equation. — \(y = f(\sum w_i x_i + b)\).
2. Why can a single perceptron not solve XOR? — XOR is not linearly separable.
3. What is the role of the learning rate? — It scales the weight update, controlling speed and stability of learning.
