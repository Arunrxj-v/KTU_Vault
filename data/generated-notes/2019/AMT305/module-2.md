# Introduction to Machine Learning (AMT305) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces machine learning algorithms: the supervised/unsupervised split, regression and classification, linear discriminant analysis, tree-based ensembles, principal component analysis, clustering, support vector machines and re-sampling methods.

## Introduction: Supervised vs Unsupervised Learning
- Supervised learning uses labelled data (X, y) to learn a mapping; classification predicts a discrete label, regression a continuous value.
- Unsupervised learning uses unlabelled data to find structure: clustering and dimensionality reduction.
- Semi-supervised and reinforcement learning are further paradigms.
- The real goal is generalization to unseen data, not memorizing the training set.

## Linear Discriminant Analysis
- LDA is a classification (and dimensionality-reduction) method that projects data to maximize between-class separation relative to within-class scatter.
- It assumes Gaussian class distributions with a shared covariance matrix, giving a linear decision boundary.
- Procedure: compute class means, within-class and between-class scatter matrices, solve the generalized eigenproblem for projection directions, then classify by distance to projected class means.
- It is supervised, unlike PCA.

## Decision Trees, Random Forests and Bagging
- A decision tree splits recursively by attribute tests chosen with impurity measures (Gini or entropy); leaves predict the majority class or mean.
- Pruning controls overfitting.
- Bagging trains many models on bootstrap samples and votes or averages, reducing variance.
- Random forest = bagged decision trees with a random feature subset at each split; accurate, robust and easy to use.

## Unsupervised: Principal Component Analysis
- PCA finds orthogonal directions (principal components) of maximum variance.
- Steps: centre the data, compute the covariance matrix, eigen-decompose it (or use SVD), sort by eigenvalue and project onto the top components.
- Uses: visualization, compression, noise reduction and feature extraction.
- Limitation: it is linear and variance-based, not aware of class labels.

## Clustering Algorithms
- k-means: choose k, iterate assigning points to the nearest centroid and recomputing centroids; minimizes within-cluster sum of squares; sensitive to initialization and k.
- Hierarchical: agglomerative (merge from singletons) or divisive, with linkage choices (single, complete, average, Ward), visualized as a dendrogram.
- Density-based: DBSCAN finds arbitrary shapes and marks noise.
- Evaluation: elbow method, silhouette score and domain validity.

## Support Vector Machines
- SVM finds the maximum-margin separating hyperplane; the closest points are the support vectors.
- Soft margin with slack variables and the C parameter handles non-separable data.
- The kernel trick maps data to higher dimensions: linear, polynomial and RBF kernels; margin = 2/||w||.
- Strong for small and medium datasets; sensitive to feature scaling and kernel choice.

## Re-sampling Methods: Cross-validation and Bootstrapping
- k-fold cross-validation trains on k−1 folds and tests on the held-out fold, estimating generalization error and tuning hyperparameters; variants include leave-one-out and stratified folds.
- Bootstrapping samples with replacement to estimate variances, confidence intervals and to build ensembles such as bagging.
- Data leakage: fit preprocessing only inside the training fold, never on the full dataset before splitting.

## Quick self-check
1. What is the difference between classification and regression? Classification predicts a discrete label; regression predicts a continuous value.
2. What does PCA maximize? Variance along orthogonal projection directions.
3. Why is feature scaling important for k-NN and SVM? Both rely on distances or margins, so unscaled features dominate unfairly.
