# Neural Networks and Deep Learning (CST395) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces convolutional neural networks: the convolution operation and why it suits grid-structured data, pooling, the "infinitely strong prior" interpretation, variants and efficient implementations, practical use cases, and a case study of AlexNet on MNIST.

## Convolution operation
Convolution combines an input signal with a kernel (filter): (I * K)(i, j) = Σₘ Σₙ I(i + m, j + n) K(m, n).
- A kernel slides over the input, producing a feature map.
- Parameters are the kernel weights (small) plus a bias, shared across all positions.
- In deep learning the operation is usually cross-correlation (no kernel flip), but it is still called convolution.
**Exam tip:** Be able to compute the output size: H_out = (H − K + 2P)/S + 1 for padding P and stride S.

## Motivation: why convolution?
- **Local connectivity:** nearby pixels are more related than distant ones.
- **Weight sharing:** the same feature detector is applied everywhere, so parameters are few.
- **Translation equivariance:** a shifted object produces a shifted feature map.
- These ideas make CNNs far more data-efficient than dense networks on images.

## Pooling
Pooling summarises a neighbourhood, usually with max or average.
- Max pooling keeps the strongest response and gives some invariance to small shifts.
- It reduces spatial size, computation and memory.
- It has no learned parameters.
**Exam tip:** Pooling loses exact spatial information – it helps classification but can hurt localisation.

## Convolution and pooling as an infinitely strong prior
A prior is a belief about the solution before seeing data. A very strong prior restricts the hypothesis space almost completely.
- Convolution encodes the prior that features are translation-invariant and local.
- Pooling encodes the prior that small translations should not change the output.
- If these priors match reality (images), the model is excellent; if they are wrong, the model is biased.

## Variants of convolution, structured outputs and data types
- **Variants:** strided convolution, dilated (atrous) convolution, transpose convolution for upsampling, depthwise separable convolution.
- **Structured outputs:** CNNs can output spatial structures (segmentation masks, heatmaps) rather than a single label.
- **Data types:** 2-D images, 1-D sequences (audio, text), 3-D volumes (video, medical scans).
- **Efficient convolution algorithms:** im2col + matrix multiplication, FFT-based convolution, Winograd convolution.

## Practical use cases
- Image classification, object detection (e.g. region-based CNN families), semantic segmentation.
- Face recognition, medical imaging.
- Audio processing (spectrogram CNNs) and text classification (1-D convolutions over words).

## Case study: AlexNet on MNIST
AlexNet (2012) is the deep CNN that won ImageNet; adapted to MNIST handwritten digits it becomes a smaller but instructive model.
- Architecture: several convolutional layers with ReLU, overlapping max pooling, then fully connected layers with dropout and softmax output.
- Training: data augmentation, dropout, momentum SGD, and GPU computation.
- MNIST has 70,000 28×28 digit images with 10 classes; a CNN reaches very high accuracy because convolution captures stroke patterns regardless of position.
**Exam tip:** For a case-study question, describe input, layers, activation, pooling, output layer, loss (cross-entropy) and training tricks.

## Quick self-check
1. How does weight sharing reduce CNN parameters? *The same kernel is reused at every spatial position instead of having separate weights per location.*
2. What is the output size of a 32×32 input convolved with a 3×3 kernel, stride 1, no padding? *30×30.*
3. What does max pooling provide? *Downsampling with some shift invariance and reduced computation.*
