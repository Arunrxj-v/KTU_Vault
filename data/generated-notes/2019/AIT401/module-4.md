# Foundations Of Deep Learning (AIT401) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers sequence models (RNN, GRU, LSTM, encoder-decoder), BERT, and unsupervised/generative models (autoencoders, Boltzmann machines, RBMs and GANs).

## Primary objectives of RNNs
RNNs process sequences while carrying a hidden state: h_t = f(h_{t−1}, x_t). Their objectives are to model temporal dependencies, share parameters across time steps, handle variable-length input/output, and produce a prediction at each step (sequence labelling, many-to-one classification, many-to-many translation). Training uses backpropagation through time (BPTT), which unrolls the graph and multiplies gradients across steps - hence truncation and gradient clipping.
**Past KTU question:** Discuss the primary objectives of RNN?
**Past KTU question:** How does training work in RNN?

## Unfolded computational graph
A simple RNN over three steps: x1 → h1 → y1; x2, h1 → h2 → y2; x3, h2 → h3 → y3, with shared weights U (input), W (recurrent) and V (output). The unfolded graph is a deep feed-forward network whose depth equals sequence length, explaining vanishing/exploding gradients.
**Past KTU question:** Draw the unfolded computational graph of a simple RNN layer.

## LSTM for spam detection
An LSTM keeps a cell state c_t controlled by input, forget and output gates: f_t = σ(Wf·[h_{t−1}, x_t]); i_t = σ(Wi·[...]); c_t = f_t·c_{t−1} + i_t·tanh(...); o_t = σ(...); h_t = o_t·tanh(c_t). For spam detection, word embeddings feed the LSTM, its final hidden state represents the message, and a dense+sigmoid layer outputs spam probability trained with binary cross-entropy. Gates preserve context across a long email and forget irrelevant parts.
**Past KTU question:** Explain how LSTM can be used to predict whether a text is spam or not.

## GRU architecture
A GRU simplifies the LSTM with two gates and no separate cell state: update gate z_t = σ(Wz·[h_{t−1}, x_t]), reset gate r_t = σ(Wr·[h_{t−1}, x_t]), candidate h̃_t = tanh(W·[r_t·h_{t−1}, x_t]), and h_t = (1−z_t)·h_{t−1} + z_t·h̃_t. It has fewer parameters than an LSTM with similar performance on many tasks.
**Past KTU question:** Describe the architecture of GRU.

## Recursive vs simple RNN, deep RNN
A simple RNN applies the same cell along a linear sequence. A recursive neural network applies the same composition function recursively over a tree (e.g. a parse tree), combining a sentence bottom-up. A deep RNN stacks recurrent layers for hierarchical representations over time.
**Past KTU question:** Explain the Recursive Neural Network and Deep RNN.
**Past KTU question:** How recursive RNN is different from simple RNN?

## Image captioning with encoder-decoder
The CNN encoder turns the image into a feature vector; the decoder RNN generates the caption word by word, conditioned on that vector and the previously generated words (teacher forcing in training, greedy or beam search at inference), e.g. "a dog running in the grass".
**Past KTU question:** How does Image captioning work with respect to encoder-decoder RNN?

## BERT vs predecessors
BERT is a bidirectional transformer encoder pre-trained with masked language modelling and next-sentence prediction, then fine-tuned per task. Earlier models (word2vec, ELMo, RNNs) were unidirectional or context-limited; BERT sees both left and right context in every layer and transfers well across tasks.
**Past KTU question:** What's so special about BERT compared to its predecessors?

## Autoencoders
An autoencoder learns encoder f and decoder g minimising ‖x − g(f(x))‖². A denoising autoencoder corrupts the input and reconstructs the clean version, learning robust features; a stochastic autoencoder samples from a probabilistic latent distribution (as in VAEs) instead of a deterministic code. A sparse autoencoder adds a sparsity penalty so few units activate. An over-complete encoder has a latent dimension larger than the input, using sparsity or another constraint to avoid a trivial identity map; applications include feature learning and denoising.
**Past KTU question:** What is Autoencoder? Differentiate between Denoising AE and Stochastic AE.
**Past KTU question:** Describe the use of an over-complete encoder in neural networks and provide an example of its application.
**Past KTU question:** Write a note on Sparse Auto Encoder.

## Boltzmann machines and RBMs
A Boltzmann machine is an energy-based network of visible and hidden units with symmetric weights: E(v,h) = −aᵀv − bᵀh − vᵀWh, with p ∝ exp(−E). An RBM has no intra-layer connections, so sampling is efficient. Contrastive divergence approximates the gradient by starting Gibbs sampling at the data and running a few steps. A deep belief network stacks RBMs, trains them greedily layer by layer, then fine-tunes (wake-sleep or backpropagation).
**Past KTU question:** Explain the structure and idea behind Boltzmann Machine.
**Past KTU question:** Which type of neural network is composed of multiple layers of Restricted Boltzmann Machines ...? Explain the two ways to train this network.
**Past KTU question:** What does Contrastive Divergence mean in RBM?

## GANs
A GAN pairs a generator G producing fake samples from noise with a discriminator D separating real from fake. They are "adversarial" because G and D are trained against each other in a minimax game: min_G max_D E[log D(x)] + E[log(1 − D(G(z)))], improving G until its samples are realistic.
**Past KTU question:** Why are GANs called Generative Adversarial Networks?

## Quick self-check
1. Why do RNNs suffer vanishing gradients? - Repeated multiplication of the same Jacobian through time.
2. Which GRU gate controls how much old state is kept? - The update gate.
3. What does a denoising autoencoder reconstruct? - The clean input from a corrupted version.
