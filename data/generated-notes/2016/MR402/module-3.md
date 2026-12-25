# Soft Computing Techniques (MR402) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Neuro-fuzzy systems combine the interpretability of fuzzy inference with the learning ability of neural networks. This module explains neuro-fuzzy inference, the ANFIS architecture and its hybrid learning algorithm, and the ways ANFIS and radial basis function networks cross-fertilise each other.

## Neuro-fuzzy inference systems

A neuro-fuzzy system represents a fuzzy inference system as a layered network whose nodes perform fuzzy operations. Fuzzy sets and rules become adjustable parameters, so gradient-based learning can tune them from data.

- Fuzzy logic supplies rule structure and human-readable meaning.
- Neural networks supply parameter learning and adaptation.
- Typical structure: fuzzification layer, rule layer, normalisation layer, defuzzification layer.
- It is called a "neuro-fuzzy inference system" (NFIS) when the whole inference pipeline is expressed as a network.

**Past KTU question:** Explain the neuro-fuzzy inference system and describe the neuro-fuzzy spectrum.

## ANFIS architecture

Adaptive Neuro-Fuzzy Inference System (ANFIS) is a first-order Sugeno model expressed as five layers, with two inputs $x$, $y$ and one output $f$:

1. **Layer 1 (inputs/fuzzification):** adaptive nodes compute membership values, e.g. $\mu_{A_i}(x)$ with bell-shaped or Gaussian functions.
2. **Layer 2 (rule):** fixed product nodes, $w_i = \mu_{A_i}(x)\,\mu_{B_i}(y)$.
3. **Layer 3 (normalisation):** $\bar{w}_i = w_i / \sum_j w_j$.
4. **Layer 4 (consequent):** adaptive nodes, $\bar{w}_i f_i = \bar{w}_i (p_i x + q_i y + r_i)$.
5. **Layer 5 (output):** a single summation node, $f = \sum_i \bar{w}_i f_i$.

Premise parameters (membership shapes) are non-linear; consequent parameters ($p_i, q_i, r_i$) are linear. ANFIS is powerful but its rule count grows exponentially with inputs.

**Past KTU question:** Explain the architecture of ANFIS and identify the nonlinear rule for neuron functions in adaptive networks.

## Hybrid learning algorithm

ANFIS training alternates two passes:

- **Forward pass:** fix premise parameters; compute outputs; adjust consequent parameters by least squares (LSE) because the output is linear in them.
- **Backward pass:** fix consequent parameters; propagate the error gradient back to update premise parameters by gradient descent.

This hybrid method converges faster than pure back-propagation because the linear part is solved exactly.

**Past KTU question:** Write a note on the hybrid learning algorithm.

## The four-rule ANFIS equaliser

In a channel equaliser application, ANFIS has two inputs (current symbol and neighbouring symbol) and, with two membership functions per input, four rules. Each rule contributes a linear consequent, and the normalised firing strengths blend the four outputs to estimate the transmitted symbol. The equaliser adapts to channel distortion and non-linearities better than a linear filter, and its rules remain interpretable.

**Past KTU question:** Explain the four-rule ANFIS equaliser.

## Cross-fertilising ANFIS and RBFN

ANFIS and RBFN have complementary strengths:

- RBFN offers fast, local, distance-based learning with Gaussian hidden units.
- ANFIS offers rule-based interpretability and linear-consequent modelling.

Hybrid methods use RBF centres to initialise fuzzy membership functions, or replace ANFIS's premise part with RBF-like clustering and keep the Sugeno consequent. This improves convergence and prediction, and is useful in system identification, control and time-series forecasting.

**Past KTU question:** Discuss learning methods that cross-fertilise ANFIS and RBFN, and how they enhance modelling and prediction in real-world applications.

## Quick self-check

1. **Which parameters are linear in ANFIS?** The consequent parameters $p_i, q_i, r_i$.
2. **Why is a hybrid learning scheme used?** It uses least squares for the linear consequents and gradient descent for the non-linear premises, giving faster convergence.
3. **What is the neuro-fuzzy spectrum?** A range of designs from pure neural networks at one end, through hybrid neuro-fuzzy systems, to pure fuzzy systems at the other.
