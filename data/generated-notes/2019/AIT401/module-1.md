# Foundations Of Deep Learning (AIT401) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module lays the foundations: the perceptron, activation functions, parameters versus hyperparameters, loss functions, fitting regimes, validation sets and weight initialisation.

## The perceptron
The perceptron computes y = step(w·x + b): a weighted sum of inputs plus bias, passed through a threshold. It can learn linearly separable functions via the update w ← w + η(y − ŷ)x, but it cannot represent XOR. Stacking perceptrons with non-linear activations gives multi-layer networks.
**Past KTU question:** Illustrate the working of simple perceptron.

## Activation functions
Common activations: sigmoid σ(z) = 1/(1+e^−z) (range 0-1, smooth, saturates); tanh (range −1 to 1, zero-centred); ReLU max(0, z) (cheap, non-saturating for positive values); leaky ReLU; softmax for multi-class output. Non-linearity is essential - without it, stacked layers collapse into a single linear map.
**Past KTU question:** What are the different activation functions used in neural networks?
**Past KTU question:** Explain any three activation functions in neural training.

## Parameters vs hyperparameters
Parameters are learned from data (weights and biases). Hyperparameters are set by the designer before training: learning rate, number of layers/units, batch size, epochs, regularisation strength, kernel size. Parameters are optimised by gradient descent; hyperparameters by search or experience.
**Past KTU question:** What is the difference between parameters and hyperparameter in a neural network?

## Loss and cost functions
A loss function measures the error of one prediction (e.g. squared error, cross-entropy); the cost function averages the loss over the dataset, and training minimises it. The choice must match the task: cross-entropy for classification, mean squared error for regression.
**Past KTU question:** What is a cost function?
**Past KTU question:** Define loss function.

## Underfitting, overfitting and best fit
Underfitting: the model is too simple, with high training and validation error. Overfitting: the model memorises training data, with low training but high validation error. Best fit: both errors are low and close. Regularisation, more data and simpler models address overfitting; bigger models and more features address underfitting.
**Past KTU question:** Point out under fitting, overfitting and best fitting in the context of machine learning.

## Purpose of validation sets
A validation set is held out from training and used to tune hyperparameters, compare models and decide when to stop, without touching the test set. It therefore gives an honest estimate of generalisation during development.
**Past KTU question:** What is the main purpose of Validation Sets?

## Weight initialisation
Initialisation matters: all-zero weights make neurons symmetric and unable to learn; too-large weights saturate activations and cause vanishing/exploding gradients. Good schemes - Xavier/Glorot for tanh and He initialisation for ReLU - scale weights by fan-in/fan-out to keep activation variance stable across layers.
**Past KTU question:** What is the significance of weight initialization in neural machine training?

## Quick self-check
1. Can a single perceptron solve XOR? - No, XOR is not linearly separable.
2. Is learning rate a parameter or a hyperparameter? - A hyperparameter.
3. What does a high validation error with low training error indicate? - Overfitting.
