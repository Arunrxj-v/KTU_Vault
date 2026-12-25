# Soft Computing Techniques (MR402) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Artificial neural networks are the learning component of soft computing. This module covers the perceptron, the two main learning paradigms (supervised and unsupervised), Hebbian learning, competitive learning and the radial basis function network, which later becomes a building block of neuro-fuzzy systems.

## The perceptron

A perceptron is the simplest feed-forward neuron. It computes a weighted sum of inputs and passes it through a threshold:

$$y = f\left(\sum_{i=1}^{n} w_i x_i + b\right)$$

where $f$ is a step or sign function. Geometrically, it draws a linear decision boundary $w \cdot x + b = 0$.

- It learns by error correction: if the output is wrong, $w \leftarrow w + \eta\,(t - y)\,x$.
- It can represent linearly separable functions (AND, OR) but not XOR.
- Adding hidden layers and non-linear activation removes this limitation.

**Past KTU question:** Describe the structure and functioning of perceptrons, and how they learn and make decisions from input data.

## Supervised learning

In supervised learning, each training sample is a pair $(x, t)$ with a desired target. The network adjusts its weights to minimise an error such as $E = \tfrac{1}{2}\sum(t_k - o_k)^2$.

- **Back-propagation:** the error is propagated backwards, and weights are updated with $\Delta w_{jk} = \eta\,\delta_k\,y_j$, where $\delta_k = (t_k - o_k)f'(net_k)$.
- A multilayer feed-forward network with sigmoid hidden units is a universal approximator.
- Typical architecture: input layer, one or more hidden layers, output layer, with full connections between consecutive layers.

**Past KTU question:** Define supervised learning and draw the architecture of a back-propagation network.

## Unsupervised learning and competitive learning

Unsupervised learning uses no target labels; it discovers structure such as clusters or prototypes from the input distribution.

- **Competitive learning:** output neurons compete, and only the winner updates, $w_{\text{winner}} \leftarrow w_{\text{winner}} + \eta (x - w_{\text{winner}})$.
- The winner is the unit with the closest weight vector (minimum Euclidean distance).
- **Self-organising map (Kohonen):** also updates neighbours of the winner, preserving topology.
- Applications: clustering, vector quantisation, pattern recognition.

**Past KTU question:** Explain unsupervised learning neural networks and the principles of competitive learning networks in clustering and pattern recognition.

## Hebbian learning

The Hebb rule is the oldest learning rule: "when an axon of cell A is near enough to excite cell B and repeatedly takes part in firing it, some growth process increases A's efficiency".

$$\Delta w_{ij} = \eta\, x_i\, y_j$$

- It is local: weight change depends only on pre- and post-synaptic activity.
- Repeated co-activation strengthens the connection.
- **Example:** an input pattern $(1, 0, 1)$ fires output $y=1$; with $\eta=0.1$ each active weight grows by 0.1.
- A weakness is that weights can grow without bound, so normalisation or decay is often added.

**Past KTU question:** Explain the Hebb rule with an example and discuss its role in neural networks.

## Radial basis function network (RBFN)

An RBFN is a three-layer network:

1. **Input layer** of $n$ nodes.
2. **Hidden layer** of radial basis units, each $\phi_j(x)=\exp\left(-\frac{\|x-c_j\|^2}{2\sigma_j^2}\right)$ with centre $c_j$.
3. **Output layer** of linear weights: $y_k = \sum_j w_{kj}\phi_j(x)$.

- Hidden centres are often found by clustering; output weights are found by linear least squares.
- RBFNs train fast and generalise well locally, but require many hidden units in high dimensions.

**Past KTU question:** Describe the structure of an RBFN network.

## Quick self-check

1. **Why can a single perceptron not solve XOR?** XOR is not linearly separable, so no single hyperplane separates its classes.
2. **What distinguishes supervised from unsupervised learning?** Supervised learning uses target labels; unsupervised learning discovers structure without labels.
3. **What is the key idea of Hebbian learning?** Cells that fire together strengthen their connection, $\Delta w \propto x_i y_j$.
