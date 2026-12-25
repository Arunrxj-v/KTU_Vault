# Soft Computing Techniques (MRT307) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module deals with unsupervised neural networks and with hybrid systems that merge neural learning with fuzzy reasoning. It discusses competitive learning and self-organization, adaptive neuro-fuzzy inference, hybrid learning algorithms, coactive neuro-fuzzy modelling and the spectrum of neuro-fuzzy architectures.

## Unsupervised learning neural networks
Unsupervised networks learn structure from unlabelled data; no target output is supplied.

Key types:
- **Competitive learning:** output units compete for each input, and only the winner (or winner neighbourhood) updates its weights.
- **Self-organizing map (SOM):** preserves topology by moving the winner and its neighbours toward the input, producing a low-dimensional map of the data.
- **Adaptive resonance theory (ART):** adds vigilance control so new patterns can create new clusters without destroying old ones.

**Past KTU question:** Elaborate about different types of unsupervised learning neural networks?

**Exam tip:** contrast SOM (topology preserving, fixed map size) with ART (variable number of clusters, stability-plasticity balance).

## Hybrid learning algorithm
A hybrid algorithm combines two optimization strategies, typically gradient descent for the premise or consequent parameters and least squares for the linear part (as in ANFIS). Each epoch has a forward pass that fits consequent parameters by least squares and a backward pass that adjusts premise parameters by gradient descent.

Key points:
- Hybrid learning usually converges faster than pure backpropagation.
- It separates parameters that enter linearly from those that enter non-linearly.
- Overfitting is controlled with check data and early stopping.

**Past KTU question:** Describe about hybrid learning algorithm?

## ANFIS architecture
Adaptive Neuro-Fuzzy Inference System (ANFIS) is a Sugeno-type fuzzy model implemented as a five-layer network:

1. Input layer (fuzzification with adaptive membership functions).
2. Rule layer computing the firing strength (product or minimum).
3. Normalization layer computing normalized firing strengths.
4. Consequent layer evaluating each rule's linear output.
5. Output layer summing the weighted consequents.

**Past KTU question:** Illustrate the architectures of ANFIS.

**Exam tip:** draw the five layers and label the adaptive (square) versus fixed (circle) nodes.

## Coactive neuro-fuzzy modelling
Coactive Neuro-Fuzzy Modelling (CANF) is a framework that combines neural, fuzzy and statistical components into one system, allowing several architectures (e.g., ANFIS-like, RBF-like) to be described under a common notation. Its building blocks are a coactivation function, a fuzzy aggregation of inputs, and a defuzzification stage.

**Past KTU question:** Define Coactive Neuro Fuzzy Modelling?

Key points:
- It generalizes several neuro-fuzzy models by parameterizing the connectives.
- It supports both supervised and unsupervised initialization.
- The design emphasizes interpretability of the fuzzy rules.

## Neuro-fuzzy spectrum
The neuro-fuzzy spectrum arranges hybrid systems by how much they behave like a neural network versus a fuzzy system, from purely transparent (Mamdani with linguistic rules) to purely black-box (MLP). ANFIS occupies a middle position: rule structure is fuzzy, parameter learning is neural.

Key points:
- Transparency and accuracy trade off along the spectrum.
- More linguistic structure means better interpretability; more free parameters mean better fitting.

**Exam tip:** sketch the spectrum as a line from "fuzzy" to "neural" and place Mamdani, ANFIS and MLP on it.

**Past KTU question:** Explain about the neuro fuzzy spectrum.

## Quick self-check
1. Which unsupervised network preserves input topology? Answer: the self-organizing map (SOM).
2. What does the hybrid learning of ANFIS alternate? Answer: least-squares consequent fitting and gradient premise updates.
3. How many layers does the classical ANFIS architecture have? Answer: five.
