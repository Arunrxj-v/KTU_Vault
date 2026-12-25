# Introduction to Artificial Intelligence and Data Science (GNEST305) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces machine learning systems and their main types, then works through canonical supervised (regression, logistic regression, classification) and unsupervised (K-means) examples. It ends with neural networks - perceptron, MLP and deep networks - and how they demonstrate regression and classification.

## Machine learning and types of ML systems
Machine learning (ML) builds algorithms that improve at a task through experience (data) instead of being explicitly programmed. A program learns from experience E with respect to task T and measure P if its performance at T improves with E.
- **Supervised learning:** the training data includes the desired outputs (labels); the model learns an input-to-output mapping.
- **Unsupervised learning:** no labels; the model finds structure such as clusters or low-dimensional representations.
- **Semi-supervised learning:** a few labelled examples plus many unlabelled ones.
- **Reinforcement learning:** an agent interacts with an environment and learns from rewards.

## Challenges in machine learning
- Insufficient training data.
- Non-representative data (sampling bias).
- Poor-quality data: noise, missing values, outliers.
- Irrelevant features - feature engineering and selection matter.
- **Overfitting:** the model captures noise and generalises poorly.
- **Underfitting:** the model is too simple to capture the pattern.
- The curse of dimensionality: distance-based methods degrade in high dimensions.

## Supervised learning example: regression
Regression predicts a continuous quantity, e.g. house price from area given pairs (x_i, y_i).
- Linear regression: ŷ = w x + b, with w and b chosen to minimise the mean squared error (1/n) Σ (ŷ_i - y_i)².
- Gradient descent updates w ← w - η ∂L/∂w, where η is the learning rate.
- The fitted line predicts new inputs.

## Classification model example: logistic regression
Classification predicts a discrete label. Logistic regression models the probability of class 1:
σ(z) = 1/(1 + e^{-z}), z = w·x + b, ŷ = σ(z).
- The sigmoid maps z into (0, 1); the decision boundary at ŷ = 0.5 is w·x + b = 0.
- Training minimises the cross-entropy loss L = -[y log ŷ + (1 - y) log(1 - ŷ)].
- Despite its name, it is a classification method.

## Unsupervised example: K-means clustering
K-means partitions n points into K clusters:
1. Choose K initial centroids.
2. Assign each point to the nearest centroid.
3. Recompute each centroid as the mean of its assigned points.
Repeat steps 2-3 until assignments stop changing.
- It minimises the within-cluster sum of squares Σ_k Σ_{x∈C_k} ||x - μ_k||².
- Results depend on initialisation (K-means++ helps) and on K, chosen by the elbow method or silhouette score.

## Artificial neural networks: perceptron and MLP
- **Perceptron:** a single neuron computing y = step(w·x + b); it classifies only linearly separable data (it cannot solve XOR).
- **Multi-layer perceptron (MLP):** layers of neurons with non-linear activations (ReLU, sigmoid, tanh) that allow non-linear decision boundaries.
- A **deep neural network (DNN)** is an MLP with many hidden layers, trained by backpropagation and gradient descent.
- **Universal approximation theorem** (statement only): a feedforward network with a single hidden layer of sufficiently many neurons and a suitable non-linear activation can approximate any continuous function on a compact domain arbitrarily well. It guarantees approximation is possible, not that training will find it.

## Demonstration of regression and classification using MLP
- Regression: one output unit with linear activation and MSE loss, e.g. predicting a house price.
- Classification: a sigmoid or softmax output with cross-entropy, e.g. classifying handwritten digits.
- Typical pipeline: load and normalise data, split into train/validation/test, define the network, compile with an optimiser and loss, fit, then evaluate with accuracy or mean squared error.

## Quick self-check
1. What distinguishes supervised from unsupervised learning? - Supervised uses labelled targets; unsupervised finds structure without labels.
2. Why can a perceptron not solve XOR? - XOR is not linearly separable.
3. What does the universal approximation theorem guarantee? - That a one-hidden-layer network can approximate any continuous function - not that training will find it.
