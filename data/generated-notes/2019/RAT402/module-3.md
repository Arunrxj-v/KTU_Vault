# Ai And Machine Learning (RAT402) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module turns to machine learning: the supervised and unsupervised paradigms, the standard algorithms in each, and the decision-tree/random-forest family. It also explains when unsupervised learning is the right setting.

## Supervised learning
Supervised learning fits a mapping from inputs X to labelled outputs y using example pairs.

- **Classification** predicts discrete labels (spam/not spam); **regression** predicts continuous values (house price).
- Training minimises a loss function on the training set while controlling **overfitting** through regularisation or validation.
- Typical algorithms: linear/logistic regression, k-nearest neighbours, naive Bayes, decision trees, support vector machines and neural networks.

**Exam tip:** Always mention the train/validation/test split and the bias-variance trade-off in a long answer.

## Decision trees versus random forests
A decision tree recursively splits the data on the feature that gives the largest impurity reduction (Gini or information gain).

- A single tree is interpretable but unstable: small data changes can produce a very different tree, and deep trees overfit.
- A **random forest** trains many trees on bootstrap samples with a random subset of features at each split, then averages (regression) or votes (classification).
- The forest reduces variance through averaging, is more robust and usually more accurate, at the cost of interpretability and compute.

**Past KTU question:** How random forest differs from the decision tree algorithm?

## Unsupervised learning
Unsupervised learning finds structure in unlabelled data.

- **Clustering** (k-means, hierarchical, DBSCAN) groups similar points.
- **Dimensionality reduction** (PCA, t-SNE) compresses features while preserving structure.
- **Association rules** discover co-occurring items in baskets.
- **Anomaly detection** flags points that deviate from learned patterns.

**Past KTU question:** Explain the context in which unsupervised learning can be applied.

**Exam tip:** Cite concrete contexts - customer segmentation, document clustering, image compression, recommendation, fraud detection - rather than a generic definition.

## Model evaluation
- Accuracy is misleading on imbalanced data; prefer precision, recall, F1 and the confusion matrix.
- **Cross-validation** (k-fold) estimates generalisation while using all data for both training and validation in turn.
- Curves such as ROC-AUC help choose thresholds and compare models.

## Quick self-check
1. State one advantage and one disadvantage of a random forest over a single decision tree. - Higher accuracy and stability versus less interpretability and more compute.
2. When is unsupervised learning appropriate? - When labels are unavailable or expensive and the goal is structure discovery such as clustering or compression.
3. Why use k-fold cross-validation? - To get a less biased estimate of generalisation error from a limited dataset.
