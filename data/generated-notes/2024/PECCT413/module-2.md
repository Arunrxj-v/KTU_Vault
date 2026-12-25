# Introduction to AI and ML (PECCT413) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the core supervised and unsupervised learning algorithms and the tools used to choose and evaluate models. It covers linear regression, decision trees, k-nearest neighbours, PCA and k-means, then treats underfitting, overfitting, L1/L2 regularization and the standard regression and classification metrics.

## Supervised learning algorithms
Supervised learning learns a mapping y = f(x) from labelled examples.

- Linear regression fits y = w0 + w1x1 + … + wnxn by least squares, minimising Σ(yi − ŷi)²; the closed form is w = (XᵀX)⁻¹Xᵀy, with gradient descent used for large data.
- Decision trees split greedily on the feature giving maximum information gain (or minimum Gini impurity). They capture non-linear relations and are interpretable, but overfit unless pruned.
- K-nearest neighbours predicts by majority vote (classification) or averaging (regression) over the k closest points. It is instance-based: training is trivial, prediction is slow, and feature scaling matters.

For a node with class proportions pᵢ: Entropy H = −Σ pᵢ log₂ pᵢ and Gini = 1 − Σ pᵢ².

**Exam tip:** Be ready to compute information gain for a small split by hand.

## Unsupervised learning
- PCA reduces dimensionality by projecting onto the principal components - eigenvectors of the covariance matrix with the largest eigenvalues. Standardise features first. It preserves variance, not class labels.
- K-means partitions n points into k clusters: initialise k centroids, assign each point to its nearest centroid, recompute centroids as cluster means, and repeat until assignments stabilise. It minimises the within-cluster sum of squares; choose k with the elbow method or silhouette score.

**Exam tip:** Write k-means as pseudocode and mention its sensitivity to initialisation (k-means++).

## Model selection and regularization
- Underfitting (high bias): the model is too simple and performs poorly on both training and test data.
- Overfitting (high variance): the model fits noise, scoring well on training but poorly on test data. Remedies: more data, simpler models, cross-validation, early stopping, regularization.
- L1 (Lasso) adds λΣ|w| and drives some weights exactly to zero, performing feature selection.
- L2 (Ridge) adds λΣw² and shrinks weights smoothly, reducing variance.

**Exam tip:** Sketch the train/validation error curves against model complexity.

## Evaluation measures - regression
- MSE = (1/n) Σ(yᵢ − ŷᵢ)²
- RMSE = √MSE (same units as the target)
- MAE = (1/n) Σ|yᵢ − ŷᵢ| (more robust to outliers)
- R² = 1 − SS_res/SS_tot, the fraction of variance explained (1 is perfect)

## Evaluation measures - classification
From the confusion matrix (TP, TN, FP, FN):
- Accuracy = (TP + TN)/(TP + TN + FP + FN)
- Precision = TP/(TP + FP); Recall (TPR) = TP/(TP + FN)
- F-measure F1 = 2·P·R/(P + R)
- The ROC curve plots TPR against FPR over all thresholds; AUC is the probability that a random positive scores above a random negative (0.5 = random).
- Cross-entropy loss L = −Σ y log ŷ penalises confident wrong probabilities.

**Exam tip:** On imbalanced data prefer F1 or AUC over accuracy.

## Quick self-check
1. What does an L1 penalty do to weights? One-line: Shrinks them and pushes some exactly to zero, selecting features.
2. Define recall. One-line: TP/(TP + FN), the fraction of actual positives correctly identified.
3. How do you choose k for k-means? One-line: Try several k and use the elbow of the within-cluster error or the silhouette score.
