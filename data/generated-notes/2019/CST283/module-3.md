# Python For Machine Learning (CST283) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Supervised learning learns a mapping from features to labels using examples. This module introduces the learning problem, the two core tasks (regression and classification), and the most common classical algorithms with their Python implementations.

## Machine Learning Fundamentals

**Definition:** Machine learning builds programs that improve at a task through experience (data) rather than explicit rules.

- Supervised learning uses labelled data; unsupervised learning finds structure without labels; reinforcement learning learns from rewards.
- Features (X) describe examples; labels (y) are the target. Training data teaches the model, test data estimates generalization.
- Classification predicts discrete classes; regression predicts continuous values.

**Exam tip:** Define supervised vs unsupervised with one example each - a standard first question.

## Regression

**Definition:** Predicting a continuous target.

- Linear regression fits y = w·x + b by minimizing the mean squared error (MSE); the analytical solution uses least squares.
- Logistic regression applies the sigmoid σ(z) = 1/(1+e^-z) to a linear score, giving a probability for binary classification, with threshold 0.5 by default.
- Metrics: MSE, RMSE, MAE and R².
- Linear regression assumes linearity, independent errors, constant variance and roughly normal residuals; multicollinearity is checked with VIF.

**Exam tip:** Write the hypothesis, the loss (MSE or log-loss) and how the parameters are learned (closed form or gradient descent).

## Classification Algorithms

- k-nearest neighbours (kNN): classifies by majority vote of the k closest training points; needs scaling; lazy learning.
- Decision tree: recursively splits on features that reduce impurity (Gini or entropy); interpretable but prone to overfitting.
- Naive Bayes: applies Bayes' theorem assuming feature independence; fast and good for text.
- scikit-learn API: `model = Estimator(); model.fit(X_train, y_train); y_pred = model.predict(X_test); model.score(...)`.
- Always compare against a baseline (majority class or mean predictor) to confirm the model actually learns something.

**Exam tip:** For kNN, explain distance metric, choice of k and the effect of scaling; for decision trees, explain splitting criteria.

## Quick self-check

1. Difference between classification and regression? (Discrete class output vs continuous value output.)
2. What does the sigmoid do in logistic regression? (Maps a linear score to a probability between 0 and 1.)
3. Which methods of `fit`/`predict` does scikit-learn expose? (`fit` trains, `predict` produces outputs, `score` evaluates.)

