# Advanced Machine Learning (221TCS100) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Neural networks, how they are trained, and the architectures that dominate modern machine learning.
## Neural network basics and backpropagation
The perceptron led to multi-layer perceptrons. Activations include ReLU, sigmoid, tanh and softmax, and the universal approximation property says a wide enough network can approximate continuous functions. Backpropagation is the chain rule applied on the computation graph, with cost linear in the number of parameters. Losses are cross-entropy for classification and squared error for regression.
## Training deep networks
- **Optimizers:** mini-batch SGD, momentum, Nesterov, RMSProp, Adam and AdamW.
- **Pathologies:** vanishing or exploding gradients, cured by careful initialization (Xavier/He), ReLU, normalization (batch or layer), residual connections and gradient clipping.
- **Regularization:** weight decay, dropout, data augmentation, early stopping, label smoothing.
- **Schedules:** step, cosine and warmup learning rates; batch size trade-offs.
**Exam tip:** Be able to derive the softmax + cross-entropy gradient (yhat - y) and the forward pass of a small MLP by hand - a classic exam derivation.
## Architectures
- **CNNs:** convolution, padding, stride, pooling, parameter sharing, receptive fields; strong for vision.
- **RNNs, LSTMs, GRUs:** sequential hidden state trained by backpropagation through time; gating mitigates vanishing gradients; sequence-to-sequence models.
- **Attention and transformers:** queries, keys and values; attention = softmax(Q K^T / sqrt(d_k)) V; multi-head attention, positional encoding, layer normalization and feed-forward blocks. Pretraining is either masked (BERT-style) or causal (GPT-style), followed by fine-tuning or prompting. Transfer learning is now standard practice.
## Beyond the basics: vision and sequence tasks
Object detection splits into two-stage (R-CNN family) and one-stage (YOLO, SSD) detectors; semantic segmentation uses encoder-decoder architectures such as U-Net with skip connections. Speech recognition uses CTC loss or attention-based sequence models, and graph neural networks aggregate neighbourhood messages for structured data. All of these reuse the convolution, recurrence and attention primitives studied above, so understanding the building blocks transfers directly.

## Quick self-check
1. Why do residual connections help? - They give gradients a short path backward, allowing very deep networks to train.
2. Role of sqrt(d_k) in attention? - It prevents large dot products from saturating the softmax and killing gradients.
3. What advantage does parameter sharing in CNNs give? - Far fewer parameters and translation-equivariant features.
