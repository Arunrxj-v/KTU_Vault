# Natural Language Processing (CST473) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers sequence models for language, from recurrent networks through attention and transformers, and then their application to machine translation, question answering, information retrieval and large language models. It emphasises how each architecture solves a limitation of the previous one.

## Sequence modelling with recurrent neural networks
An RNN processes a sequence step by step, maintaining a hidden state h_t = tanh(W_h h_{t-1} + W_x x_t + b). Weights are shared across time, so the model handles variable-length input. Training uses backpropagation through time, which suffers from vanishing and exploding gradients on long sequences; gradient clipping and gated cells mitigate this.

## RNNs as language models
Feed the hidden state to a softmax over the vocabulary to predict the next word: P(w_t | w_<t). Trained by cross-entropy on text, an RNN language model can generate text by sampling from the distribution and repeating, and is evaluated with perplexity. Unlike n-gram models, it represents unbounded context in a fixed-size state.

## RNNs for NLP tasks
RNNs adapt to many task shapes: many-to-one for classification (sentiment), many-to-many for tagging (POS, NER), and one-to-many for generation. A tagger adds a softmax per token; a classifier uses the final or pooled state.

## Stacked and bidirectional RNN architectures
Stacking several RNN layers lets higher layers learn abstract features. A bidirectional RNN runs one RNN left-to-right and another right-to-left and concatenates the states, giving each token both past and future context (useful for tagging but not for generation). ELMo is a stacked bidirectional model.

## Recursive neural networks
A recursive NN applies the same composition function over a parse tree, combining children into a parent representation recursively. Unlike a recurrent net's linear chain, the structure matches syntactic hierarchy; it is used for phrase-level sentiment and compositionality.

## LSTM and GRU
LSTMs add a cell state and three gates: input i_t, forget f_t and output o_t, with c_t = f_t ⊙ c_{t-1} + i_t ⊙ tanh(...) and h_t = o_t ⊙ tanh(c_t). GRUs simplify this to update and reset gates. Gating gives a near-constant path for gradients and captures long-range dependencies better than vanilla RNNs.

## Common RNN NLP architectures
Encoder–decoder models, deep stacked LSTMs, bidirectional taggers with a CRF output layer, and character-level RNNs are standard patterns. The encoder–decoder with attention became the dominant translation architecture before transformers.

## Encoder–decoder model with RNNs
The encoder compresses the source sentence into hidden states; the decoder generates the target word by word, conditioned on those states and the previous target words. Training uses teacher forcing. With only a fixed context vector, performance degrades on long sentences (the bottleneck).

## Attention models
Attention lets the decoder look at all encoder states and compute a context vector as a weighted sum: α_tj = softmax(score(h_t, h_j)), c_t = Σ α_tj h_j. It aligns source and target words softly, removes the bottleneck, and provides interpretable alignment weights.

## Transformers
The transformer replaces recurrence with self-attention: for each token, queries, keys and values are computed, and Attention(Q,K,V) = softmax(QKᵀ/√d_k)V. Multi-head attention runs several attention functions in parallel; positional encodings inject order; residual connections and layer normalisation stabilise deep stacks. Complexity is O(n²) in sequence length, which limits long documents.

## NLP applications: machine translation, QA and IR, LLMs
Machine translation maps source to target text, evaluated with BLEU; question answering retrieves or reads evidence to answer a query; information retrieval ranks documents, classically with inverted indexes and TF-IDF/BM25, now with dense embeddings. Large language models are transformers pretrained on huge corpora and adapted by prompting or fine-tuning; they perform many tasks in one model but can hallucinate and inherit biases. **Exam tip:** be able to state how attention solves the RNN bottleneck.

## Quick self-check
1. Why do vanilla RNNs struggle with long dependencies? Repeated multiplication in backpropagation through time makes gradients vanish or explode.
2. What does attention compute? A weighted sum of encoder states, with weights from query–key similarities.
3. What replaces recurrence in a transformer? Multi-head self-attention plus positional encodings, residual connections and layer normalisation.
