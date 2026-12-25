# Soft Computing (CST444) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces soft computing and the foundations of artificial neural networks. It compares hard and soft computing, surveys applications, describes neuron models and activation functions, and then develops the classic early networks: McCulloch–Pitts, Hebb, perceptron and Adaline, with their training and testing algorithms.

## Introduction to soft computing
Soft computing, introduced by Lotfi Zadeh, is a collection of computational techniques that tolerate imprecision, uncertainty, partial truth and approximation to achieve tractable, robust and low-cost solutions. Its main constituents are neural networks, fuzzy logic, evolutionary computation and probabilistic reasoning, often combined in hybrid systems called neuro-fuzzy or genetic-fuzzy systems.

## Hard computing versus soft computing
Hard computing demands a precisely stated analytical model, exact solutions and full truth, as in traditional algorithms and numerical methods. Soft computing accepts approximate solutions, learns from data, and handles uncertainty. **Exam tip:** a comparison table (precision, determinism, adaptability, examples) is a frequent short-answer question.

## Applications of soft computing
Consumer appliances (washing machines, cameras, air conditioners), automotive control, medical diagnosis and imaging, financial forecasting and credit scoring, pattern recognition, robotics, signal processing, data mining and decision support. The common thread is a problem that is ill-defined, noisy or too complex for exact modelling.

## Artificial neurons versus biological neurons
A biological neuron has dendrites that receive signals, synapses that modulate them, a soma that integrates, and an axon that transmits spikes. An artificial neuron abstracts this as inputs x_i with weights w_i, a summation unit, a bias and an activation function producing an output. Artificial networks are far simpler but much faster to compute, while biological networks are far more energy-efficient and plastic.

## Basic models of artificial neural networks: connections, learning, activation functions
Networks differ by connections (feedforward, recurrent, fully connected), learning paradigm (supervised, unsupervised, reinforcement) and activation function. Common activations are identity, binary step, sigmoid σ(x) = 1/(1+e^{−x}), tanh and ReLU max(0, x); the choice shapes the output range and gradient flow.

## McCulloch–Pitts neuron
The first artificial neuron model: binary inputs, fixed excitatory or inhibitory weights, a threshold θ, and output 1 if the weighted sum ≥ θ, else 0. It can implement simple logic (AND, OR, NOT), but weights are hand-set and there is no learning.

## Hebb network
Hebb's rule is Δw_ij = η x_i y_j: connections strengthen when presynaptic and postsynaptic units are active together ("neurons that fire together, wire together"). The training algorithm initialises weights to zero, presents input–output pairs, and adds η·x·y to each weight; weights saturate for repeatedly active patterns, and there is no error signal.

## Perceptron networks: learning rule, training and testing algorithm
The perceptron computes y = step(w·x + b) and learns with the perceptron rule Δw = η(t − y)x, updating only on misclassification. Training repeats: initialise weights, for each sample compute output, update if wrong, iterate until no errors or a maximum epoch count. The perceptron convergence theorem guarantees convergence for linearly separable data; XOR is the classic counterexample. To test, apply the frozen weights to new inputs.

## Adaptive Linear Neuron: architecture, training and testing algorithm
Adaline uses a linear activation: net = w·x + b, with output thresholded only at test time. It is trained with the Widrow–Hoff delta rule (LMS) Δw = η(t − net)x, which minimises the mean squared error by gradient descent on a smooth error surface. Compared with the perceptron, it converges more stably and gives a real-valued error, though it is still limited to linear decision boundaries.

## Quick self-check
1. What is the key difference between the perceptron and Adaline learning rules? The perceptron uses the thresholded output; Adaline uses the linear net input (LMS rule).
2. Why can a single-layer perceptron not solve XOR? XOR is not linearly separable.
3. Give two activation functions and their ranges. Sigmoid (0,1) and tanh (−1,1).
