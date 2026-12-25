# Advanced Topics in Machine Learning (CST396) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about judging and improving models: the standard classification metrics, the sources of generalisation error, and the procedures (cross-validation, bias–variance analysis) for estimating it honestly. It then introduces ensemble methods, which combine many weak models into a strong one.

## Classification performance measures
From the confusion matrix (TP, FP, FN, TN):
- **Accuracy** = (TP + TN)/N – misleading under class imbalance.
- **Precision** = TP/(TP + FP); **Recall** = TP/(TP + FN).
- **F-measure** (F1) = 2PR/(P + R) – harmonic mean that balances precision and recall.
- **ROC curve** plots the true-positive rate against the false-positive rate as the threshold varies; **AUC** is the area under it.
**Exam tip:** Explain why accuracy fails on imbalanced data – a 99% class can be predicted by always guessing that class.

## Generalisation and overfitting
- Training error measures fit to seen data; generalisation error measures performance on unseen data.
- Overfitting: the model captures noise – low training error, high test error.
- Underfitting: the model is too simple – both errors are high.
- Regularisation, more data and simpler models reduce the gap.

## Cross-validation
- **k-fold:** split data into k parts, train on k−1 and test on the remaining one, rotate, and average.
- **Leave-one-out:** k = n – nearly unbiased but expensive.
- **Stratified:** preserve class proportions in each fold.
- Used to estimate performance and tune hyperparameters without touching the final test set.

## Bias–variance trade-off and error estimation
- Expected test error = bias² + variance + irreducible noise.
- Simple models → high bias; complex models → high variance.
- Error estimation also has variance (small test sets give noisy estimates) and bias (e.g. training on almost all data).
- Learning curves (error vs training-set size) help diagnose whether more data will help.

## Parameter and model selection
- Choose hyperparameters on validation data (grid search, random search).
- Compare models using nested cross-validation to avoid optimistic bias.
- Prefer the simplest model within one standard error of the best (parsimony).

## Ensemble methods
- **Bagging (bootstrap aggregating):** train the same model on bootstrap samples and average – reduces variance, especially for unstable learners like trees.
- **Boosting:** train weak learners sequentially, each focusing on the errors of the previous ones – reduces bias.
- **AdaBoost:** reweight misclassified examples after each round and give each weak learner a vote αₜ = ½ ln((1 − εₜ)/εₜ).
- **Random forests:** bagged decision trees with random feature subsets at each split – decorrelates the trees and is very robust.
**Exam tip:** Bagging reduces variance; boosting reduces bias – the standard comparison question.

## Quick self-check
1. When is F1 preferable to accuracy? *When classes are imbalanced and both false positives and false negatives matter.*
2. What does k-fold cross-validation give you? *An average estimate of generalisation performance over k train–test splits.*
3. Does bagging mainly reduce bias or variance? *Variance.*
