# Concepts In Deep Learning (CST384) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys where deep learning is applied - vision, speech and natural language processing - and explains how words are represented as vectors (CBOW, Word2Vec, GloVe). It closes with research directions: autoencoders, representation learning, Boltzmann machines and deep belief networks.

## Applications - Computer Vision
- **Image classification:** assign a label to an image (CNN, ResNet, ViT).
- **Object detection:** localize and classify multiple objects (YOLO, Faster R-CNN) - outputs boxes plus labels.
- **Semantic segmentation:** a class per pixel (U-Net, DeepLab).
- **Face recognition:** metric learning with embeddings (FaceNet) - compare vectors rather than raw pixels.
- **Generative vision:** GANs, VAEs and diffusion models synthesise images.
- Common datasets: MNIST, CIFAR-10, ImageNet.

## Applications - Speech Recognition
Pipeline: audio waveform -> acoustic features (mel spectrograms) -> acoustic model -> decoder with a language model -> transcript.
- CTC (Connectionist Temporal Classification) handles alignment without frame-level labels.
- Encoder-decoder with attention (Listen-Attend-Spell) and RNN-Transducer are common designs.
- Applications: voice assistants, dictation, speaker verification, emotion recognition.
Challenges: noise, accents, variable speaking rate, homophones.

## Applications - Natural Language Processing
- **Classification:** sentiment, spam, topic.
- **Sequence labelling:** POS tagging, NER, chunking.
- **Generation:** translation, summarisation, question answering, dialogue.
- **Retrieval and ranking:** search, recommendations.
Tokenisation -> embeddings -> contextual encoder (RNN, CNN or Transformer) -> task head is the standard pattern. Pretrained language models (BERT, GPT) fine-tune a single model on many tasks.

## Word Embeddings
A one-hot vector is sparse and carries no similarity. An embedding matrix `E` maps a vocabulary index to a dense vector `e_w ∈ R^d`; similar words should have similar vectors. Embeddings are learned from distributional context ("a word is known by the company it keeps").

### Continuous Bag-of-Words (CBOW)
Predict the centre word from its context: `maximise Σ log p(w_t | w_{t-k},...,w_{t+k})`, where the context vectors are averaged and passed through a softmax over the vocabulary. Order within the window is ignored - hence "bag of words". It is fast and works well for frequent words.

### Word2Vec
Two architectures: CBOW (context -> word) and skip-gram (word -> context). Skip-gram maximises `Σ Σ log p(w_{t+j} | w_t)` and works better for rare words. Full softmax is expensive over a large vocabulary, so negative sampling trains a binary classifier: distinguish true (word, context) pairs from `k` random noise pairs:
`log σ(u_oᵀv_c) + Σ_{i=1}^{k} E_{w_i~P_n} log σ(-u_{w_i}ᵀv_c)`.
Hierarchical softmax is another optimisation. The resulting vectors show linear analogies (`king - man + woman ≈ queen`).

### GloVe (Global Vectors)
GloVe combines global co-occurrence statistics with local context. Build the co-occurrence matrix `X`, with `X_ij` counts and `X_i = Σ_j X_ij`. Minimise:
`J = Σ_{i,j=1}^{V} f(X_ij) (w_iᵀw̃_j + b_i + b̃_j - log X_ij)²`,
where `f` down-weights very frequent and zero-count pairs. The objective makes the dot product approximate log co-occurrence, i.e. ratios of probabilities encode meaning. GloVe is deterministic given the corpus and efficient to train.

## Research Areas
- **Autoencoders:** networks trained to reconstruct their input through a bottleneck; the encoder yields a representation. Variants: denoising, sparse, variational (VAE, probabilistic latent variable model with KL regularisation).
- **Representation learning:** learn features useful for downstream tasks, often via self-supervision (contrastive learning, masked modelling), instead of hand-crafted features.
- **Boltzmann machines:** energy-based stochastic networks, `p(v,h) ∝ exp(-E(v,h))`; the restricted version (RBM) has no intra-layer connections and is trained with contrastive divergence.
- **Deep belief networks (DBN):** stacks of RBMs trained greedily layer by layer, then fine-tuned; historically important as one of the first successful deep generative models, later superseded by supervised deep nets and VAEs/GANs.
**Exam tip:** Be ready to distinguish autoencoder (deterministic bottleneck) from RBM (stochastic energy model) and to write the GloVe and negative-sampling objectives.

## Quick self-check
1. *Why is negative sampling used in Word2Vec?* - To avoid the expensive softmax over the entire vocabulary by turning it into cheap binary classification.
2. *What does the GloVe objective approximate?* - The dot product of word vectors plus biases approximates the logarithm of their co-occurrence count.
3. *What is the difference between an autoencoder and a DBN?* - An autoencoder learns a deterministic reconstruction-based representation; a DBN is a stack of stochastic RBMs trained layer-wise as a generative model.
