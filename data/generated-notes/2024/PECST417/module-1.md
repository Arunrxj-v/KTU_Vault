# Soft Computing (PECST417) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces soft computing as the family of techniques that tolerate imprecision and uncertainty, in contrast to exact hard computing. It then builds the foundations of artificial neural networks: the neuron model, learning paradigms, activation functions, and the classic early networks - McCulloch-Pitts, Hebb, Perceptron, and Adaline.

## Hard computing vs soft computing
Hard computing demands a precise mathematical model, exact inputs, and binary truth; it is deterministic and often brittle when data are noisy. Soft computing exploits approximation, partial truth, and learning to get a robust, inexpensive solution.

Components include fuzzy logic, neural networks, evolutionary computation, and probabilistic reasoning. Applications include pattern recognition, image and speech processing, medical diagnosis, control systems, forecasting, and robotics.

**Exam tip:** State the contrast in one line: hard = precision and certainty; soft = tolerance for imprecision, uncertainty, and approximation.

## Artificial neurons vs biological neurons
A biological neuron receives signals through dendrites, weights them at synapses, and fires an impulse along its axon when the soma's potential exceeds a threshold. The artificial counterpart models this as:
- **Inputs** $x_i$ (dendrites)
- **Weights** $w_i$ (synaptic strength)
- **Weighted sum plus bias**: net $=\sum_i w_i x_i + b$ (soma)
- **Activation function** $f(\text{net})$ producing the output (axon)

An ANN is a graph of such units. Its basic models differ in **connections** (weights, topology, feedforward or recurrent), **learning** (supervised, unsupervised, reinforcement), and **activation functions**.

## Activation functions
- **Step/binary:** $f(net)=1$ if $net\ge\theta$, else 0 (or -1/1).
- **Linear/identity:** $f(net)=net$.
- **Sigmoid:** $f(net)=1/(1+e^{-net})$, smooth and differentiable.
- **Tanh:** zero-centred sigmoid.
- **ReLU:** $\max(0,net)$, common in deep networks.

**Exam tip:** The Perceptron uses a step function, which is why it cannot be trained with derivatives; Adaline uses a linear output to enable gradient-based learning.

## McCulloch-Pitts neuron
The first artificial neuron: binary inputs, excitatory/inhibitory connections, fixed threshold. Output:
$$y = 1 \text{ if } \sum_i w_i x_i \ge \theta, \quad 0 \text{ otherwise.}$$
It can implement AND, OR, and NOT with suitable weights and thresholds (e.g. AND with $w_1=w_2=1$, $\theta=2$). It cannot learn - weights are fixed by hand.

## Hebb network
Hebb's rule: "neurons that fire together, wire together." For inputs $x_i$ and output $y$:
$$\Delta w_i = \eta\, x_i\, y, \qquad w_i^{new} = w_i^{old} + \Delta w_i.$$
It is unsupervised and correlation-based: repeated patterns strengthen their associated weights. Training is simply presenting patterns; testing computes the output from the learned weights.

## Perceptron
A single-layer supervised network with a step activation. Learning rule (for target $t$, output $y$):
$$w_i \leftarrow w_i + \eta (t-y)x_i, \qquad b \leftarrow b + \eta(t-y).$$
Training: initialize weights; for each sample compute $y$; if $y\ne t$ update; repeat for epochs until no errors (if linearly separable). Testing: compute the output with frozen weights. The perceptron convergence theorem guarantees termination only for linearly separable data - the XOR problem shows the limit.

## Adaline (Adaptive Linear Neuron)
Adaline has the same structure but a linear output $y_{in}=\sum w_i x_i + b$; the step function is used only at prediction time. Its **delta rule** (Widrow-Hoff / LMS) minimizes squared error:
$$w_i \leftarrow w_i + \eta (t - y_{in}) x_i.$$
Training (one sample at a time or batch) converges to the least-mean-squares solution even for non-separable data, because the error surface is a paraboloid. Testing uses the sign of the linear output.

**Exam tip:** Perceptron: error based on the *binary* output. Adaline: error based on the *linear* output. That is the standard comparison question.

## Quick self-check
1. Which learning is Hebb's rule: supervised or unsupervised?
   - Unsupervised (it uses no target).
2. Why can a single-layer perceptron not solve XOR?
   - XOR is not linearly separable.
3. Which network uses the delta rule with a linear activation during training?
   - Adaline.
