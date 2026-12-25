# Soft Computing (EC360) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces soft computing and contrasts it with hard computing, surveys applications, compares artificial with biological neurons, presents basic artificial neural network models (connections, learning, activation functions), and covers the McCulloch-Pitts neuron including logic gate realization.

## Soft computing vs hard computing
- **Hard computing** seeks exact solutions with precise models and rigid algorithms (e.g. traditional numerical methods).
- **Soft computing** tolerates imprecision, uncertainty and approximate reasoning; it includes neural networks, fuzzy logic, genetic algorithms and hybrids.
- Soft computing is inspired by natural intelligence; it gives a "good enough" answer where exact models are impractical.
- **Exam tip:** list the four pillars - ANN, fuzzy logic, genetic algorithms, and hybrid systems - and one application each.

## Applications of soft computing
- Pattern recognition, image and speech processing.
- Control systems (fuzzy and neural controllers), consumer appliances.
- Optimization and scheduling (GA), decision-making, prediction and forecasting.
- Medical diagnosis, data mining, robotics.

## Artificial vs biological neurons
- **Biological neuron:** dendrites receive signals, the soma integrates, the axon transmits, and synapses modulate the connection.
- **Artificial neuron:** inputs `x1..xn` with weights `w1..wn`, a summing junction, a bias, and an activation function producing the output `y = f(Σ wi xi + b)`.
- Biological neurons fire all-or-nothing (spikes); artificial ones usually output continuous values.
- The comparison is a favourite 2-3 mark question: list inputs/weights/activation vs dendrites/synapses/soma.

## Basic models of artificial neural networks
- **Connections:** feed-forward (single-layer, multilayer), feedback/recurrent, lateral.
- **Learning:** supervised (error-corrective, with a teacher), unsupervised (competitive, self-organizing), and reinforcement (reward-based).
- **Activation functions:** binary step, bipolar step, sigmoid (`1/(1+e^{−x})`), tanh, ReLU, linear. Sigmoid is differentiable - needed for backpropagation.
- **Exam tip:** sketch each activation function; label axes and ranges (0 to 1 for sigmoid, −1 to 1 for tanh).

## McCulloch-Pitts neuron
- The first mathematical neuron model (1943): binary inputs and output, a threshold θ, and weights (usually ±1).
- `y = 1` if `Σ wi xi ≥ θ`, else `y = 0`.
- It can realize any logic function if the threshold is chosen correctly (no training - weights are fixed by hand).

## Logic gates using McCulloch-Pitts neurons
- **AND** (2 inputs, θ = 2, weights 1): `x1 + x2 ≥ 2` only when both are 1.
- **OR** (θ = 1, weights 1): output 1 if either input is 1.
- **NOT** (one input, weight −1, θ = 0): output 1 when `x = 0`.
- **NAND** = AND followed by NOT; any Boolean function can be built from these (a neuron is a threshold gate).
- **Exam tip:** draw the truth table beside the neuron diagram - it proves your threshold is correct.

## Quick self-check
1. Name the main constituents of soft computing. - Neural networks, fuzzy logic, genetic algorithms (and hybrids).
2. What activation function does a McCulloch-Pitts neuron use? - A binary step (threshold) function.
3. What threshold realizes a 2-input AND? - θ = 2 with unit weights.
