# Foundations Of Deep Learning (AIT401) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers convolutional neural networks: architecture, convolution variants, padding, pooling, parameter sharing and equivariance, plus a worked feature-map dimension calculation and pre-trained models.

## CNN architecture
A CNN alternates convolutional layers (learned filters), non-linear activations, pooling layers (down-sampling) and fully connected layers at the end, with softmax for classification. Early layers detect edges, middle layers textures and parts, deeper layers object-level features. Weight sharing makes CNNs far more parameter-efficient than dense networks on images.
**Past KTU question:** Describe the Convolution Neural Network architecture in detail.

## Variants of convolution
Standard 2D convolution, 1D (sequence), 3D (video/volumetric), dilated (atrous) convolution, transpose convolution (upsampling), depthwise and separable convolution (efficient mobile nets), and grouped convolution.
**Past KTU question:** What are the different variants of convolution functions?

## Role of the kernel and parameter sharing
The kernel (filter) is a small learned weight matrix slid over the input; each filter detects one local pattern, and its weights are reused at every position. Parameter sharing reduces parameters from O(H·W) per unit to O(k·k), giving translation equivariance and lower overfitting risk.
**Past KTU question:** Explain the role of kernel function in CNN architecture.
**Past KTU question:** Conceptualize parameter sharing in CNN.

## Sparse interactions, parameter sharing and equivariance
Sparse interactions: each output depends on only a small local patch, not all inputs. Parameter sharing: the same kernel is used across positions. Equivariant representation: translating the input translates the feature map (convolution is equivariant to translation; pooling adds approximate invariance).
**Past KTU question:** Describe the following terms in the context of CNN architecture: Sparse interactions, Parameter sharing, Equi-variant representation.

## Padding
Padding adds border pixels so that edge information and output size are controlled: "valid" (no padding, output shrinks), "same" (pad so output equals input size), and full padding. Zero padding is common; reflection and replication avoid artificial borders.
**Past KTU question:** What is Padding used for and what are the different kinds of Padding?

## Pooling: max vs average
Max pooling takes the maximum in each window, keeping strong activations and sharp features; average pooling takes the mean, keeping overall intensity and smoothing. Example on [1 3; 2 4]: max = 4, average = 2.5. 
**Past KTU question:** Spot the variation between Max Pooling and Average Pooling with example.

## Dimensionality reduction in a convolution block
Each conv/pool stage reduces spatial dimensions while increasing channel depth: e.g. 32×32×3 → conv 5×5, 8 filters → 28×28×8 → max pool 2×2 → 14×14×8 → conv 5×5, 8 filters → 10×10×8. The feature map shrinks spatially while becoming semantically richer.
**Past KTU question:** Visualize the dimensionality reduction in a Convolution block.

## Worked dimension calculation
Input 32×32×3. Conv 5×5, 8 filters, stride 1, no padding: (32−5)/1 + 1 = 28 → 28×28×8. Max pooling 2×2 non-overlapping: 28/2 = 14 → 14×14×8. Another 5×5 conv, 8 filters, stride 1: (14−5) + 1 = 10 → 10×10×8. Final feature map: 10×10×8 (800 values).
**Past KTU question:** Miss C is working with a lemon-orange image dataset ... What is the dimension of the feature map after these operations?

## Data types in CNN
Inputs and activations are typically float32 (sometimes float16/bfloat16 for speed), weights float32, labels integers, and masks/indices integers. Quantised models use int8.
**Past KTU question:** What are the different datatypes used in CNN?

## Pre-trained CNN models: VGG-19
A pre-trained model has been trained on a large dataset (e.g. ImageNet) and can be reused via feature extraction or fine-tuning. VGG-19 has 19 weighted layers: stacks of 3×3 convolutions with ReLU, 2×2 max pooling, and three fully connected layers. Its uniform 3×3 filters are simple and effective, but it has ~144M parameters and is computationally heavy.
**Past KTU question:** Explain what pre-trained CNN models are with the help of VGG-19.
**Past KTU question:** Explain in detail about any one pre-trained CNN model.

## Quick self-check
1. Why do CNNs use fewer parameters than dense networks? - Kernel weights are shared across all spatial positions.
2. What is the output size of a 5×5 convolution on 32×32 with stride 1 and no padding? - 28×28.
3. Which pooling preserves the strongest activation? - Max pooling.
