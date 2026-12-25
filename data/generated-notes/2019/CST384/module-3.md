# Concepts In Deep Learning (CST384) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains convolutional neural networks: the convolution operation, why it suits grid data, pooling, CNN structure, and the design choices behind modern architectures. It then discusses regularisation and practical training issues - early stopping, parameter sharing and dropout - and reviews AlexNet, VGG and ResNet.

## The Convolution Operation
For a 2-D input `I` and kernel `K` of size `h x w`:
`S(i,j) = (I * K)(i,j) = Σ_u Σ_v I(i+u, j+v) K(u,v)`.
In deep learning the kernel is learned, and most libraries implement cross-correlation (no kernel flip). Hyperparameters: kernel size, stride `s`, padding `p`, and dilation. Output size: `((H - h + 2p)/s) + 1`. Each filter produces one feature map; a layer with `k` filters learns `k` maps.

## Motivation
- **Sparse interactions:** each output depends on a small local patch, not all inputs.
- **Parameter sharing:** the same kernel is reused at every position, drastically reducing parameters.
- **Equivariance to translation:** a shifted input produces a shifted feature map, which is ideal for images, audio and sequences.
These properties match the statistics of natural signals much better than a dense layer.

## Pooling
Pooling aggregates local regions: max pooling keeps the strongest activation, average pooling the mean. It reduces spatial dimensions, adds invariance to small translations, lowers computation, and expands the receptive field. Common settings: `2x2` with stride 2. Modern architectures sometimes replace pooling with strided convolution.

## Structure of a CNN
Typical pipeline: `input -> [convolution -> activation (ReLU) -> pooling] x N -> flatten -> fully connected -> softmax`.
Early layers detect edges and colours; deeper layers detect textures, parts and objects. The receptive field grows with depth. Design choices: number of filters, kernel size (3x3 is common), stride/padding, batch normalisation and dropout.

## Convolution and Pooling as an Infinitely Strong Prior
A prior encodes assumptions about the data before seeing it. Convolution assumes locality and translation equivariance; pooling assumes that features matter more than their exact position. When the assumption holds, these priors are helpful; if the data violate them (e.g. arbitrary tabular data), convolution can hurt. "Infinitely strong" means the architecture enforces the assumption rather than merely penalising deviations.

## Variants of Convolution
- **Strided convolution:** stride > 1 downsamples.
- **Dilated (atrous) convolution:** spaces kernel elements to enlarge the receptive field without extra parameters.
- **Depthwise separable convolution:** one filter per channel followed by a 1x1 pointwise convolution, much cheaper (MobileNet).
- **Transposed convolution:** learned upsampling.
- **1x1 convolution:** channel mixing and dimensionality reduction.
- **Grouped convolution:** splits channels into groups.

## Structured Outputs and Data Types
CNNs can output grids (segmentation masks, depth maps), sequences (CRNN for text recognition) or bounding boxes. Structured output `y` has meaningful relationships among components, exploited by losses such as Dice or CRF layers. Data types: 1-D (audio, text), 2-D (images), 3-D (video, medical volumes); each uses an appropriate kernel shape.

## Efficient Convolution Algorithms
Implementations use im2col + GEMM (matrix multiplication), FFT-based convolution for large kernels, Winograd transforms, and depthwise-separable designs. Separable kernels (when a 2-D kernel factorises into two 1-D kernels) cut cost from `k²` to `2k`.

## Practical Challenges and Regularisation
- **Early stopping:** monitor validation loss and stop when it stops improving; restore the best weights. It is a form of regularisation with no extra cost.
- **Parameter sharing:** reusing weights (convolution, tied embeddings) reduces capacity and data requirements.
- **Dropout:** randomly zero a fraction `p` of activations during training, scaling by `1/(1-p)`; at test time use all units. It prevents co-adaptation and approximates an ensemble. Use `p` around 0.2-0.5 typically.
- Other tools: data augmentation, batch normalisation, weight decay, learning-rate schedules.

## Case Studies
- **AlexNet (2012):** 8 learned layers (5 conv + 3 FC), ReLU, dropout, max pooling, data augmentation, trained on ImageNet with GPUs. It demonstrated that deep CNNs with big data and compute dominate vision.
- **VGG (2014):** uniform architecture of 3x3 convolutions with max pooling, increasing depth (16/19 layers); large but simple, showing depth matters.
- **ResNet (2015):** residual blocks `y = F(x) + x` with skip connections fight degradation in very deep networks (34-152+ layers), enabling efficient very deep training. Batch normalisation is used extensively.
**Exam tip:** Compare the three architectures by depth, key innovation and computational cost.

## Quick self-check
1. *Why does a 3x3 conv layer have far fewer parameters than an equivalent fully connected layer?* - Because of parameter sharing: the same small kernel is applied at every spatial location.
2. *What does max pooling add?* - Downsampling plus local translation invariance and a larger receptive field.
3. *How does dropout behave at inference time?* - It is disabled; activations use all units, with weights scaled appropriately (or inverted dropout during training).
