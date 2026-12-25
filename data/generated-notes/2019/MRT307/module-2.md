# Soft Computing Techniques (MRT307) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers supervised learning in neural networks: the perceptron, Hebbian learning, Adaline, backpropagation, radial basis function networks and learning vector quantization. The theme is adjusting weights from labelled examples so the output approaches a target.

## The perceptron
The perceptron is the earliest trainable neuron: it computes a weighted sum plus bias and applies a threshold,

y = sign(w . x + b)

- It represents only linearly separable boundaries.
- The rule w <- w + eta*(t - y)*x updates weights only when the output is wrong.
- It cannot solve XOR; a multi-layer perceptron adds hidden layers to overcome that limit.

**Past KTU question:** Draw the diagram which represents various units of perceptron network.

**Exam tip:** a single perceptron is a linear classifier; depth buys non-linear boundaries.

## Hebbian learning
Hebbian learning strengthens connections between simultaneously active neurons:

w(ij) <- w(ij) + eta * x(i) * y(j)

- The update is local, using only the two unit activities.
- Without normalization weights grow without bound; decay or Oja's rule controls this.

**Past KTU question:** Write a note on Hebbian learning.

## Adaptive linear neuron (Adaline)
Adaline replaces the threshold with a linear activation and trains with the least-mean-square (delta) rule:

w <- w + eta * (t - y) * x, with y = w . x

- The error is measured before the threshold, giving a smooth quadratic cost.
- LMS is gradient descent on squared error, converging for a suitable eta.
- A threshold can be added after training for classification (Madaline).

**Past KTU question:** Discuss about the Adaptive linear neuron with algorithm?

## Backpropagation
Backpropagation trains multi-layer networks by gradient descent on E = 1/2 * sum (t(k) - y(k))^2. Errors propagate backwards by the chain rule, and each weight receives a delta proportional to the local error and incoming activation.

- Forward pass computes outputs; backward pass computes layer-by-layer gradients.
- Sigmoid or tanh activations keep derivatives well behaved.
- Vanishing gradients in deep or saturated networks slow learning.

**Past KTU question:** Illustrate and explain the Back propagation perceptron concept.

**Exam tip:** write the delta rule separately for output and hidden neurons.

## Supervised learning networks
Supervised networks train on input-target pairs; the loss compares prediction with target and weights move to reduce it, as in MLP, RBFN and LVQ.

**Past KTU question:** Discuss about supervised learning network?

## Radial basis function network
The Moody-Darken RBFN has a hidden layer of Gaussian-like basis functions centred at prototypes and a linear output layer:

y = sum w(i) * phi(||x - c(i)||)

- Centres and widths are often set by clustering; output weights are solved linearly.
- Training is fast compared with backpropagation.
- With normalized basis functions it is equivalent to a fuzzy inference system under certain conditions.

**Past KTU question:** Describe about Moody Darken's RBFN? Also explain the conditions for equivalence of RBFN and FIS.

## Learning vector quantization
LVQ is a nearest-prototype classifier: each codebook vector carries a class label, and the winner moves toward a matching input and away from a mismatching one:

- correct class: w(c) <- w(c) + eta*(x - w(c))
- wrong class: w(c) <- w(c) - eta*(x - w(c))

**Past KTU question:** Write the learning algorithm for Learning Vector Quantization (LVQ)?

**Exam tip:** only the winning prototype is updated.

## Quick self-check
1. Why can a single perceptron not solve XOR? Answer: XOR is not linearly separable.
2. What cost does Adaline minimize? Answer: mean squared error before the threshold.
3. How are RBFN output weights trained? Answer: by linear least squares once centres are fixed.
