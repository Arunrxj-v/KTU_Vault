# Introduction to AI and ML (PECCT413) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers sequence models - recurrent neural networks and LSTMs - and their NLP applications, then the ethical dimensions of AI: bias, fairness, explainability and societal impact. It concludes with a case study on AI for intrusion detection.

## Recurrent neural networks
RNNs process sequences by carrying a hidden state across time steps:

h_t = f(W_h h_{t−1} + W_x x_t + b), ŷ_t = g(W_y h_t).

- The same weights are reused at every step, so the model handles variable-length input with shared parameters.
- Vanilla RNNs suffer vanishing or exploding gradients during backpropagation through time; gradient clipping controls the exploding case, gating the vanishing case.

**Exam tip:** Draw the network unrolled over three time steps and mark the shared weights.

## LSTM networks
The LSTM adds a cell state C_t and gates that regulate information flow:

- Forget gate: f_t = σ(W_f[h_{t−1}, x_t] + b_f)
- Input gate: i_t = σ(W_i[h_{t−1}, x_t] + b_i)
- Candidate: C̃_t = tanh(W_c[h_{t−1}, x_t] + b_c)
- Cell update: C_t = f_t ⊙ C_{t−1} + i_t ⊙ C̃_t
- Output gate: o_t = σ(W_o[h_{t−1}, x_t] + b_o); h_t = o_t ⊙ tanh(C_t)

The gated cell state gives gradients a nearly additive path, mitigating vanishing gradients and capturing long-range dependencies.

**Exam tip:** Explain each gate in one sentence; the forget gate's role is the most commonly asked.

## Applications in NLP
- Language modelling and text prediction, machine translation, sentiment analysis, named-entity recognition, speech-to-text.
- Sequence-to-sequence models pair an encoder RNN with a decoder; attention improves long-sentence translation.
- Modern NLP often uses transformers, but the sequence-modelling idea remains the same.

**Exam tip:** Give one concrete task for each architecture (RNN vs LSTM vs seq2seq).

## Ethical considerations
- Bias: models inherit prejudice from data (hiring, face recognition); mitigate with representative data, fairness metrics and audits.
- Fairness: demographic parity, equal opportunity and equalised odds are common notions that can conflict mathematically.
- Explainability: interpretable models (trees, linear regression) versus post-hoc explanations (LIME, SHAP); high-stakes domains need transparency.
- Societal impact: privacy, surveillance, job displacement, misinformation, accountability, and the energy cost of computation.

**Exam tip:** Give one concrete example for each ethical dimension.

## Case study: AI for intrusion detection
- Data: network flow records (e.g. NSL-KDD, UNSW-NB15) with features such as packet counts, durations, protocols and TCP flags.
- Models: random forests, SVMs and deep autoencoders; anomaly detection suits rare, unlabelled attacks.
- Challenges: class imbalance, concept drift, adversarial evasion and a high false-positive rate that exhausts analysts.
- Deployment combines ML scores with signature rules and human triage.

**Exam tip:** Explain why recall matters more than accuracy for attack detection.

## Quick self-check
1. Why do LSTMs beat vanilla RNNs? One-line: The gated cell state preserves gradients over long sequences.
2. What is SHAP? One-line: A game-theoretic method attributing a prediction to its input features.
3. Name two intrusion-detection challenges. One-line: Class imbalance and concept drift (also false positives and adversarial evasion).
