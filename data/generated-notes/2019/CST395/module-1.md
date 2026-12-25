# Neural Networks and Deep Learning (CST395) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module lays the machine-learning foundation for neural networks: the main learning paradigms, the bias–variance view of estimators, the basics of regression, and the measures used to judge a classifier. These ideas are reused when training and evaluating the networks in the following modules.

## Machine learning basics and learning algorithms
Machine learning is the study of algorithms whose performance on a task improves with experience (data).
- **Supervised learning:** learns a mapping from labelled inputs to outputs (classification, regression).
- **Unsupervised learning:** finds structure in unlabelled data (clustering, density estimation).
- **Reinforcement learning:** an agent learns a policy from rewards obtained by interacting with an environment.
**Exam tip:** Be ready to classify a problem statement into one of the three paradigms – the distinguishing feature is whether labels or rewards are available.

## Overfitting, underfitting, hyperparameters and validation sets
- **Underfitting:** the model is too simple, so training error is high.
- **Overfitting:** the model fits noise in the training set, so training error is low but test error is high.
- **Hyperparameters** are settings not learned from data (learning rate, regularisation strength, number of layers). The **validation set** is held-out data used to choose them; the test set is used only once for the final estimate.
- Cross-validation (e.g. k-fold) gives a more reliable estimate when data is scarce.

## Estimators: bias and variance
An estimator is a function of the training data that predicts a parameter or function.
- **Bias:** expected error from wrong assumptions – how far the average prediction is from the true value.
- **Variance:** how much the prediction changes with different training samples.
- Test error ≈ bias² + variance + irreducible error.
- A more complex model usually lowers bias and raises variance; the best model balances the two.
**Exam tip:** Memorise the decomposition: total expected error = bias² + variance + noise.

## Simple linear regression
Linear regression models a continuous output as y = w·x + b.
- The least-squares objective minimises the mean squared error.
- The closed-form solution for one variable is w = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)², and b = ȳ − w x̄.
- For many features the normal equations are w = (XᵀX)⁻¹Xᵀy; gradient descent is used when the matrix is too large or singular.

## Logistic regression
Logistic regression is a linear classifier for binary labels.
- It computes p(y = 1 | x) = σ(w·x + b), where σ(z) = 1 / (1 + e^−z) maps scores to probabilities.
- It is trained by minimising the cross-entropy (log) loss, which is convex for this model.
- The decision boundary p = 0.5 is a hyperplane, so it is a linear classifier.
**Exam tip:** Linear regression predicts a value; logistic regression predicts a probability and is therefore used for classification.

## Performance measures
From the confusion matrix (TP, FP, FN, TN):
- **Accuracy** = (TP + TN) / total – misleading on imbalanced data.
- **Precision** = TP / (TP + FP) – of those predicted positive, how many are correct.
- **Recall / sensitivity** = TP / (TP + FN) – of the real positives, how many were found.
- **Specificity** = TN / (TN + FP) – how well negatives are rejected.
- **ROC curve** plots true-positive rate against false-positive rate across thresholds; **AUC** summarises it (1 = perfect, 0.5 = chance).
**Exam tip:** Precision and recall trade off against each other; F1 = 2·(precision·recall)/(precision + recall) balances them.

## Quick self-check
1. Which error grows when the model is too complex? *Variance (and test error from overfitting).*
2. What is a hyperparameter? *A setting not learned from the data, such as the learning rate.*
3. What does an AUC of 0.5 mean? *The classifier is no better than random guesswork.*
