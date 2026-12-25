# Concepts In Deep Learning (CST384) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers models for sequential data: computational graphs as the unifying formalism, the design and training of recurrent neural networks, encoder-decoder sequence-to-sequence architectures, and the gated RNN variants (LSTM and GRU) that made recurrence practical. It ends with recursive networks and real use cases.

## Computational Graphs
A computational graph represents a function as nodes (operations/variables) and directed edges (dependencies). Example: `(x·w + b) -> z -> σ(z) -> L`.
- Forward evaluation computes the output.
- Reverse accumulation applies the chain rule from the output back to the inputs, giving gradients in one pass.
- Graphs make backpropagation systematic and are the basis of frameworks such as PyTorch and TensorFlow.
**Exam tip:** Draw the graph for a small expression and compute gradients by reverse accumulation - a standard exercise.

## RNN Design
An RNN processes a sequence `x₁,...,x_T` while carrying a hidden state:
`h_t = f(W_hh h_{t-1} + W_xh x_t + b_h)`, `y_t = g(W_hy h_t + b_y)`.
- Weights are shared across time steps, so the model handles variable-length input with a fixed parameter count.
- Training uses backpropagation through time (BPTT): unroll the graph, compute gradients, accumulate over time steps.
- Problems: vanishing gradients (long-range dependencies are forgotten) and exploding gradients (clipped or regularised).
- Variants: many-to-one (sentiment), one-to-many (captioning), many-to-many (tagging, translation).

## Encoder-Decoder Sequence-to-Sequence
For tasks where input and output have different lengths:
1. The encoder RNN consumes the input and produces a context vector (final hidden state or attention-weighted states).
2. The decoder RNN generates the output step by step, conditioned on that context and the previously generated token.
Teacher forcing feeds the true previous token during training; at inference the model feeds its own prediction (exposure bias). Attention lets the decoder look at all encoder states, removing the bottleneck of a single fixed vector. Beam search is used to decode approximately optimal sequences.

## Deep Recurrent Networks
Stacking recurrent layers (the output of one layer is the input of the next) increases representational power. Residual connections and layer normalisation stabilise deep RNNs. Bidirectional RNNs read the sequence in both directions for tasks where the whole input is available (tagging, encoding); they cannot be used causally.

## Recursive Neural Networks
Recursive networks apply the same composition function over a tree structure rather than a chain - for example, parsing a sentence into a parse tree and combining children into a parent representation. They handle hierarchical structure of arbitrary depth, but need a tree structure (given or inferred) and are less parallelisable. Recursive autoencoders reconstruct the tree bottom-up.

## LSTM (Long Short-Term Memory)
LSTM adds a cell state `c_t` and gates to control information flow:
- forget gate `f_t = σ(W_f[h_{t-1}, x_t] + b_f)`
- input gate `i_t = σ(W_i[h_{t-1}, x_t] + b_i)`
- candidate `c̃_t = tanh(W_c[h_{t-1}, x_t] + b_c)`
- cell update `c_t = f_t ⊙ c_{t-1} + i_t ⊙ c̃_t`
- output gate `o_t = σ(W_o[h_{t-1}, x_t] + b_o)`, `h_t = o_t ⊙ tanh(c_t)`
The additive cell path gives gradients a shortcut, greatly mitigating vanishing gradients. The gates learn to keep or discard information over long spans.

## GRU (Gated Recurrent Unit)
A simpler gated unit:
- reset gate `r_t = σ(W_r[h_{t-1}, x_t])`
- update gate `z_t = σ(W_z[h_{t-1}, x_t])`
- candidate `h̃_t = tanh(W_h[r_t ⊙ h_{t-1}, x_t])`
- `h_t = (1 - z_t) ⊙ h_{t-1} + z_t ⊙ h̃_t`
GRUs merge cell and hidden state and have fewer gates/parameters than LSTMs; performance is often comparable. **Exam tip:** Draw both units and compare gate counts and the additive cell state.

## Practical Use Cases
Language modelling and text generation, machine translation, speech recognition, sentiment classification, named-entity recognition, handwriting recognition, time-series forecasting, anomaly detection, and music generation. On long sequences, RNNs struggle to be parallel across time, which motivated transformers, but they remain strong for streaming and small-data settings.

## Quick self-check
1. *Why do plain RNNs forget long-range context?* - Repeated multiplication by the recurrent Jacobian makes gradients shrink (or explode) over many time steps.
2. *What problem do encoder-decoder models solve?* - Mapping sequences of different lengths, e.g. translation.
3. *Which gate in an LSTM decides what to discard from the cell state?* - The forget gate.
