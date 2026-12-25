# NATURAL LANGUAGE PROCESSING (CS366) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers neural sequence modelling for NLP: recurrent networks as language models and task encoders, extensions with stacking, bidirectionality, recursion, LSTM and GRU gates, encoder–decoder systems with attention, transformers, and application areas from machine translation to large language models.

## Recurrent Neural Networks
An RNN processes a sequence one token at a time, maintaining a hidden state: ht = tanh(Wh·h(t−1) + Wx·xt + b). The same weights are shared across time steps, which allows variable-length input. Backpropagation through time computes gradients over the unfolded network, but long sequences suffer vanishing or exploding gradients (mitigated by gradient clipping and gates).

## RNNs as Language Models
An RNN language model predicts the next word from the hidden state: P(wt | w1..w(t−1)) ≈ softmax(W·ht). Trained on a corpus by cross-entropy, it captures longer context than an n-gram model in principle and assigns non-zero probability to unseen sequences. Perplexity is its standard evaluation.

## RNNs for NLP Tasks
The final or pooled hidden states feed classifiers for sentiment and topic classification; per-token states feed taggers for POS and NER; encoder states initialise parsers and generators. Because input length is flexible, one architecture adapts to many tasks by changing the output layer.

## Stacked and Bidirectional RNNs
Stacking several RNN layers lets higher layers learn more abstract representations (lower layers may capture syntax, upper layers semantics). A bidirectional RNN runs a forward and a backward RNN and concatenates their states, so each token representation sees both left and right context; this is standard for tagging and classification.

## Recursive Neural Networks
Recursive neural networks apply the same composition function over a parse tree, combining child representations into a parent: p = f([c1; c2]; W). They suit tasks where structure matters (sentiment composition, semantic parsing) but require a tree structure and are more expensive than sequential RNNs.

## LSTM and GRU
The LSTM adds a cell state and gates: input gate it, forget gate ft, output gate ot, with ct = ft⊙c(t−1) + it⊙tanh(W·[h(t−1), xt]) and ht = ot⊙tanh(ct). The GRU simplifies this with update and reset gates: zt, rt, ht = (1−zt)⊙h(t−1) + zt⊙tanh(W·[rt⊙h(t−1), xt]). Gated architectures retain information over long spans and greatly reduce vanishing gradients.

## Common RNN NLP Architectures
Typical designs include many-to-one (sentiment classification), many-to-many aligned (tagging), and encoder–decoder (translation, summarisation). Character-level RNNs handle morphology and unknown words; hybrid CNN-RNN models capture local and sequential patterns.

## Encoder–Decoder Model with RNNs
The encoder reads the source sentence into a state; the decoder generates the target one token at a time conditioned on that state and previously generated tokens. Trained with teacher forcing, it is used at inference time greedily or with beam search. A fixed-size state is a bottleneck for long sentences, which motivates attention.

## Attention Models
Attention lets the decoder focus on relevant encoder states: scores eij = a(s(t−1), hj) (dot-product, additive), weights αij = softmax(eij), context ct = Σ αij·hj. Alignment can be inspected and long-range dependencies handled better. Self-attention similarly relates tokens within one sequence.

## Transformers
Transformers replace recurrence with multi-head self-attention plus position-wise feedforward layers, layer normalisation, residual connections, and positional encodings. Scaled dot-product attention is softmax(QKᵀ/√dk)·V. Parallel computation over the sequence enables large-scale pretraining (BERT encoders, GPT decoders). Cost grows quadratically with sequence length.

## NLP Applications
Machine translation converts source to target text; question answering locates or generates answers given a passage; information retrieval ranks documents for a query using lexical (BM25) or dense representations. Large language models, transformer-based and pretrained on massive corpora, unify these tasks through prompting and fine-tuning, while raising concerns about hallucination, bias and cost.

## Quick self-check
1. Why do vanilla RNNs struggle with long dependencies? Repeated multiplication of the same weight matrix causes gradients to vanish or explode over many time steps.
2. What problem does the LSTM forget gate solve? It controls how much of the previous cell state is retained, letting the network keep information across long spans.
3. Write the scaled dot-product attention formula. Attention(Q, K, V) = softmax(QKᵀ/√dk)·V.
