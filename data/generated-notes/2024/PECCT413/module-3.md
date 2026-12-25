# Introduction to AI and ML (PECCT413) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces artificial neural networks and deep learning: the perceptron, multilayer feed-forward networks, activation functions, backpropagation and convolutional neural networks. It ends with a case study of machine learning for phishing detection.

## Perceptron
The perceptron is the simplest neuron: it computes a weighted sum and applies a step function.

y = f(Σ wᵢxᵢ + b), with learning rule wᵢ := wᵢ + α(y − ŷ)xᵢ.

- It can represent only linearly separable functions; XOR is the classic counter-example.
- Adding hidden layers removes this limitation.

**Exam tip:** Show graphically why XOR cannot be separated by a single straight line.

## Multilayer feed-forward network
- Layers stack: input → hidden → output, each neuron fully connected to the next layer.
- Forward pass: a⁽ˡ⁾ = f(W⁽ˡ⁾a⁽ˡ⁻¹⁾ + b⁽ˡ⁾).
- Hidden layers let the network model non-linear functions; the universal approximation theorem says one sufficiently wide hidden layer can approximate continuous functions.

**Exam tip:** Count weights and biases for a given architecture, e.g. 3-4-2.

## Activation functions
- Sigmoid: σ(z) = 1/(1 + e⁻ᶻ), output (0, 1) - useful for probabilities, but saturates, causing vanishing gradients.
- Tanh: (eᶻ − e⁻ᶻ)/(eᶻ + e⁻ᶻ), zero-centred, output (−1, 1).
- ReLU: max(0, z) - cheap, avoids saturation for positive inputs, standard in deep networks.

**Exam tip:** Compare derivatives: σ′(z) = σ(z)(1 − σ(z)); tanh′(z) = 1 − tanh²(z); ReLU′ = 1 for z > 0, else 0.

## Backpropagation
- Compute a loss L (e.g. cross-entropy) and propagate its gradient backwards with the chain rule.
- For a weight w feeding a neuron with error δ: ∂L/∂w = δ · a_in. Hidden deltas depend on the deltas of the layers downstream.
- Update with gradient descent: w := w − α ∂L/∂w.
- It is reverse-mode automatic differentiation over the network's computation graph.

**Exam tip:** For output sigmoid + cross-entropy the output delta simplifies to δ = ŷ − y.

## Convolutional neural networks
- A convolution layer slides learnable filters over the input, producing feature maps; output size = ((W − K + 2P)/S) + 1 for width W, kernel K, padding P and stride S.
- Pooling (max or average) downsamples and adds translation invariance; fully connected layers perform final classification.
- Weight sharing drastically reduces parameters and exploits local spatial structure (edges → textures → objects).
- Applications: image classification, object detection, medical imaging, face recognition.

**Exam tip:** Contrast a conv layer's parameter count (K·K·C_in·C_out + C_out) with a fully connected layer.

## Case study: ML for phishing detection
- Features: URL length, presence of an IP address, '@' symbol, HTTPS, domain age, special characters, redirect count, page content clues.
- Models: decision trees, random forests, gradient boosting and neural networks trained on labelled phishing/legitimate sites.
- Evaluation stresses precision and recall, because false positives block genuine users while false negatives compromise them.
- Real systems combine ML scores with blacklists, reputation feeds and user reporting.

**Exam tip:** Justify feature choices with a sentence on why each signals phishing.

## Quick self-check
1. Why does a perceptron fail on XOR? One-line: XOR is not linearly separable by a single hyperplane.
2. What does ReLU do to the gradient? One-line: Passes it unchanged for z > 0 and blocks it for z ≤ 0.
3. How many parameters has a conv layer? One-line: (K·K·C_in + 1)·C_out, independent of input size.
