# Concepts In Deep Learning (CST384) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces what a learning algorithm is made of, surveys the problem settings it is applied to, and reviews the ideas that shaped deep learning historically. It then explains the statistical concepts needed throughout the course: overfitting and underfitting, hyperparameters and validation, estimators, and the bias-variance trade-off.

## Key Components of a Learning System
A machine learning system has five parts:
- **Data:** examples drawn from a distribution; the features `X` and targets `Y`.
- **Model:** a hypothesis class, e.g. a linear function or a neural network with parameters `θ`.
- **Objective function:** a loss to minimise (mean squared error, cross-entropy) plus regularisation.
- **Optimization algorithm:** how parameters are updated, e.g. gradient descent or stochastic gradient descent.
- **Learning algorithm:** the complete procedure combining the above, including how data is split and evaluated.
Training minimises empirical risk; generalisation is performance on unseen data and is the real goal.

## Learning Paradigms
- **Supervised learning:** labelled pairs `(x, y)`.
  - *Regression:* continuous target (predict a price).
  - *Classification:* discrete target (spam/not spam).
  - *Tagging:* structured labels per token (POS tags).
  - *Web search and page ranking:* learning to rank documents.
  - *Recommender systems:* predict user preference; can be framed as regression or ranking.
  - *Sequence learning:* output depends on ordered input (speech to text, translation).
- **Unsupervised learning:** no labels; find structure - clustering, dimensionality reduction, density estimation, representation learning.
- **Reinforcement learning:** an agent takes actions in an environment and learns from delayed rewards; the goal is a policy maximising expected return.

## Historical Trends
Early neural networks (perceptron, 1950s-60s) were limited to linear decisions, as highlighted by Minsky and Papert. Backpropagation (1980s) enabled multi-layer training, but data and compute were scarce. Convolutional networks (LeNet, AlexNet) dominated vision; recurrent networks dominated sequences. The deep learning boom around 2012 came from large datasets (ImageNet), GPUs, better activation functions (ReLU), regularisation (dropout, batch norm) and scalable software. Modern trends include transformers, self-supervised pretraining, and foundation models.

## Overfitting and Underfitting
- **Underfitting:** high bias - the model is too simple, training and validation error are both high.
- **Overfitting:** high variance - the model memorises training noise, training error is low but validation error is high.
Remedies: more data, augmentation, simpler models, regularisation (L1/L2, dropout, early stopping), and cross-validation for reliable estimates.

## Hyperparameters and Validation Sets
Hyperparameters (learning rate, network depth, regularisation strength) are set before training, unlike learned parameters. Data is split into training, validation and test sets:
- train the parameters on the training set;
- choose hyperparameters and early-stop on the validation set;
- report final performance only once on the test set.
`k`-fold cross-validation rotates the validation split to reduce the variance of the estimate.

## Estimators, Bias and Variance
An estimator `θ̂` is a function of the data approximating a true parameter `θ`.
- **Bias:** `E[θ̂] - θ` - systematic error.
- **Variance:** `Var(θ̂)` - sensitivity to the particular sample.
- **Consistency:** `θ̂` converges to `θ` as the number of examples grows.
The mean squared error decomposes as `MSE = Bias² + Variance + irreducible noise`.
**Exam tip:** Sketch the bias-variance curves against model complexity: the total error is U-shaped, minimised where the two balance.

## Quick self-check
1. *Name the five components of a learning algorithm.* - Data, model, objective function, optimization algorithm, and the learning procedure.
2. *What is the difference between a parameter and a hyperparameter?* - Parameters are learned from data; hyperparameters configure the learning process and are set via validation.
3. *What does a large gap between training and validation error indicate?* - Overfitting (high variance).
