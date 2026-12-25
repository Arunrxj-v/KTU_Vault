# Advanced Machine Learning (221TCS100) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
The statistical principles that determine whether a learning algorithm generalizes, and the methodology used to measure it honestly.
## Types of learning
- **Supervised:** classification and regression from labelled data.
- **Unsupervised:** clustering, dimensionality reduction, density estimation.
- **Semi-supervised and self-supervised:** use unlabelled data, often with pretext tasks.
- **Reinforcement learning:** learns from reward through interaction.
Every method needs a hypothesis class, a loss function and an optimization procedure.
## Bias-variance and generalization
Expected error = bias^2 + variance + irreducible noise. Underfitting is high bias; overfitting is high variance. Remedies for overfitting include L1 regularization (sparsity), L2 regularization (weight shrinkage), elastic net, early stopping, dropout and more data. Capacity, VC dimension and PAC learning give a theoretical language for generalization. Learning curves plot training and validation error against data size or model complexity.
**Exam tip:** Diagnose from learning curves: both errors high means underfitting (increase capacity or features); low training error with high validation error means overfitting (more data, stronger regularization).
## Evaluation methodology
- Split into train/validation/test; use k-fold or stratified cross-validation and nested CV when tuning.
- Hyperparameter search: grid, random, or Bayesian.
- Classification metrics: accuracy, precision, recall, F1, confusion matrix, ROC-AUC, PR-AUC, log loss and calibration.
- Regression metrics: MSE, MAE, R^2.
- Class imbalance: resampling, class weights, threshold choice.
Beware data leakage, such as scaling before splitting or using future information in features.
## Data preprocessing and feature engineering
Scale numeric features (standardization or min-max), encode categoricals (one-hot, ordinal, target encoding), handle missing values (impute inside cross-validation folds to avoid leakage), and engineer domain features and interactions. Feature selection uses filter methods (mutual information, correlation), wrapper methods (recursive elimination) or embedded methods (L1, tree importance). For imbalance, consider resampling, class weights or a different prediction threshold.

## Quick self-check
1. Why not tune hyperparameters on the test set? - It biases the final estimate optimistically; the test set must stay untouched.
2. What does high variance mean? - The model changes a lot with small changes in the training data - it has fitted noise.
3. When is PR-AUC preferred to ROC-AUC? - Under strong class imbalance, where ROC can look optimistic despite many false positives relative to few positives.
