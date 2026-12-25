# Ai And Machine Learning (RAT402) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces neural networks from the single perceptron to deep convolutional models. It focuses on how activation functions shape what a network can learn and how convolutional layers extract features from images.

## Perceptron and multilayer networks
The perceptron computes a weighted sum of inputs plus a bias and passes it through an activation function.

- A single perceptron can only separate linearly separable classes (it cannot represent XOR).
- Stacking layers of units gives a **multilayer perceptron (MLP)** that can approximate non-linear functions.
- Training uses **backpropagation**: the chain rule propagates the gradient of the loss to every weight, and gradient descent updates them.

## Activation functions
The activation function introduces non-linearity; without it, any stack of layers would collapse to a single linear map.

- **Sigmoid** squashes to (0, 1) but saturates, causing vanishing gradients.
- **Tanh** is zero-centred with range (-1, 1), still saturating.
- **ReLU** max(0, x) is cheap and mitigates vanishing gradients, but can produce dead units.
- **Softmax** converts a vector into class probabilities at the output layer.

**Past KTU question:** Explain the role of activation function in a neural network.

**Exam tip:** Mention non-linearity, gradient behaviour and the output-layer choice (softmax for multi-class) - that trio earns full marks.

## Convolutional neural networks
A CNN specialises the MLP for grid-like data such as images.

- **Convolution layers** slide learnable filters over the input to detect local patterns; weight sharing drastically reduces parameters.
- **Pooling layers** (max or average) downsample feature maps, giving translation tolerance.
- Stacked conv + pooling blocks learn a hierarchy from edges to textures to objects, followed by fully connected layers for classification.
- **Padding** controls output size, and **stride** controls the sampling step.

**Past KTU question:** Explain Convolutional Neural Network with neat sketch.

**Exam tip:** Draw input image -> convolution -> pooling -> flatten -> dense -> output and label the filter size and feature-map dimensions.

## Training practicalities
- Loss functions: cross-entropy for classification, mean squared error for regression.
- Regularisation: dropout, weight decay, early stopping, data augmentation.
- Optimisers: SGD with momentum, Adam.

## Quick self-check
1. Why can a single perceptron not learn XOR? - XOR is not linearly separable.
2. What happens if all activation functions are linear? - The whole network is equivalent to one linear layer.
3. Name two ways a CNN reduces parameters versus a fully connected net. - Local receptive fields with weight sharing, and pooling.
