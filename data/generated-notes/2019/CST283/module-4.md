# Python For Machine Learning (CST283) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

A model is only useful if it generalizes beyond its training data. This module covers how predictions are evaluated, how overfitting is diagnosed and controlled, and how unsupervised methods discover structure.

## Evaluation Metrics

- Confusion matrix: true positives, false positives, true negatives, false negatives.
- Classification: accuracy = (TP+TN)/N; precision = TP/(TP+FP); recall = TP/(TP+FN); F1 = 2·(P·R)/(P+R).
- Regression: RMSE, MAE and R².
- ROC-AUC summarizes ranking quality across all thresholds; 0.5 is random and 1.0 is perfect.
- Accuracy misleads on imbalanced data - a 99%-negative dataset gives 99% accuracy by always predicting negative; use precision, recall or F1 instead.

**Exam tip:** Explain the precision-recall trade-off: lowering the threshold raises recall but lowers precision.

## Generalization, Overfitting and Validation

**Definition:** Generalization is performance on unseen data; overfitting is fitting noise in the training data.

- Bias-variance trade-off: high bias underfits, high variance overfits.
- k-fold cross-validation trains k times, each time holding out a different fold, and averages the scores.
- Remedies for overfitting: more data, simpler models, regularization (L1/Lasso encourages sparsity, L2/Ridge shrinks weights), early stopping and dropout.
- Regularization strength is itself a hyperparameter: a larger value produces a simpler, more constrained model.
- Hyperparameters (like k or tree depth) are tuned with grid or random search on validation folds.

**Exam tip:** Define overfitting by the train-vs-test gap, then list three remedies.

## Unsupervised Learning

- k-means clustering: (1) choose k, (2) initialize centroids, (3) assign points to nearest centroid, (4) recompute centroids, (5) repeat until stable; the elbow method picks k.
- Principal component analysis (PCA): finds orthogonal directions of maximum variance, projects data onto fewer dimensions, and reports explained variance; it is useful for visualization and noise reduction.
- Both need scaled features.

**Exam tip:** Write the k-means steps as an algorithm and mention that it depends on initialization (k-means++ helps).

## Quick self-check

1. When is F1 preferable to accuracy? (On imbalanced datasets where both precision and recall matter.)
2. What does k-fold cross-validation do? (Splits data into k folds, trains on k-1 and tests on the held-out fold, averaging across folds.)
3. What is the elbow method used for? (Choosing the number of clusters k in k-means.)
