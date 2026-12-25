# Neural Networks and Deep Learning (CST395) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sequence models: how computation is expressed as graphs, the design of recurrent networks and their encoder–decoder extension, deeper and recursive variants, and the gated architectures (LSTM, GRU) that made RNNs practical. It ends with use cases and an NLP case study.

## Computational graphs
A computational graph represents a function as nodes (operations) connected by edges (variables).
- It makes the chain rule explicit, so gradients are computed by backpropagation through the graph.
- Graphs can be unrolled over time for recurrent models, sharing the same weights at every step.
- Frameworks build these graphs automatically (autodiff).
**Exam tip:** Backpropagation through time (BPTT) is just backpropagation on the unrolled graph.

## RNN design
A recurrent neural network processes a sequence while keeping a hidden state: hₜ = f(hₜ₋₁, xₜ; θ).
- The same parameters are reused at every time step, so the model handles variable-length input.
- Outputs can be produced at each step or only at the end (many-to-many, many-to-one, one-to-many).
- Training uses BPTT; long sequences cause vanishing or exploding gradients.
- Truncated BPTT limits the backpropagation window to control cost.

## Encoder–decoder (sequence-to-sequence) architectures
Seq2seq maps one sequence to another of possibly different length.
- The encoder RNN reads the input and compresses it into a context (final hidden state).
- The decoder RNN generates the output step by step, conditioned on that context.
- Used for translation, summarisation and dialogue; attention was later added to remove the fixed-context bottleneck.
**Exam tip:** The bottleneck is the fixed-size context vector – attention is the standard fix.

## Deep recurrent networks and recursive neural networks
- **Deep recurrent networks:** stack multiple RNN layers (or deepen the transition function) so higher layers capture more abstract temporal features.
- **Recursive neural networks:** apply the same composition function over a parse tree rather than a chain, producing a representation of a structured input (e.g. a syntax tree of a sentence).
- Recursive nets suit tree-structured data; recurrent nets suit sequences.

## Modern RNNs: LSTM and GRU
- **LSTM (Long Short-Term Memory):** a cell state cₜ plus gates – forget gate fₜ, input gate iₜ, output gate oₜ – controlling what is remembered, written and read. The additive cell-state path helps gradients flow over long spans.
- **GRU (Gated Recurrent Unit):** a simpler design with an update gate and a reset gate, merging cell and hidden state; fewer parameters than LSTM.
- Both mitigate vanishing gradients but do not eliminate them entirely.
**Exam tip:** Be able to list the LSTM gates and their roles – a very common exam question.

## Practical use cases
- Language modelling and text generation.
- Machine translation and speech recognition.
- Sentiment analysis and named-entity recognition.
- Time-series forecasting and music generation.

## Case study: natural language processing
A typical NLP pipeline with RNNs:
- Tokenise text and map tokens to embeddings.
- Feed the embedding sequence to an LSTM/GRU (or stacked layers).
- Use the final hidden state (or pooled states) for classification, or the full output sequence for tagging/translation.
- Train with cross-entropy on the next-token or label objective.
- Evaluate with perplexity (language models) or accuracy/F1 (classification).
**Exam tip:** In an NLP case-study answer, mention embeddings, the recurrent layer, the output layer and the loss.

## Quick self-check
1. What does BPTT stand for? *Backpropagation through time – backprop on the unrolled recurrent graph.*
2. Which gate in an LSTM decides what to erase from the cell state? *The forget gate.*
3. How does a recursive neural network differ from a recurrent one? *It composes over a tree structure rather than a temporal chain.*
