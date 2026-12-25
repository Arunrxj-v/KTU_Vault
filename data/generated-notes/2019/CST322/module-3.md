# Data Analytics (CST322) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys the main predictive analytics techniques: supervised learning (Naive Bayes, KNN, linear regression), unsupervised learning (hierarchical and partitional clustering) and association rule mining with the Apriori algorithm.

## Supervised Learning and Classification
Supervised learning trains on labelled examples (input, target) to predict the target for new inputs. **Classification** predicts a discrete class; regression predicts a continuous value. The workflow is: collect labelled data → split into train/validation/test → train → evaluate (accuracy, precision, recall, F1, confusion matrix) → deploy.

## Naive Bayes
A probabilistic classifier applying Bayes' theorem with the strong "naive" assumption that features are conditionally independent given the class:
P(C|X) ∝ P(C) · Π P(xᵢ|C).
- Choose the class with maximum posterior probability.
- Fast, works well with high-dimensional text data, needs little training data.
- Weakness: the independence assumption is rarely true; zero-frequency counts need smoothing.
**Exam tip:** For a small table of counts, be ready to compute the posterior for each class by hand and pick the larger.

## K-Nearest Neighbours (KNN)
A lazy, instance-based learner: to classify a new point, find its k nearest training points (Euclidean distance is typical) and take the majority class (or average for regression).
- No training phase; all the cost is at prediction time.
- Sensitive to the choice of k, to distance scaling (normalize features) and to irrelevant attributes.
- Small k → low bias, high variance; large k → smoother, higher bias.

## Linear Regression
Models a continuous target as y = β₀ + β₁x₁ + ... + βₚxₚ + ε. Parameters are estimated by least squares, minimising Σ(yᵢ - ŷᵢ)². Evaluate with R² (share of variance explained), residual plots and mean squared error. Assumptions: linearity, independence of errors, constant variance and approximately normal residuals.

## Unsupervised Learning: Clustering
Unsupervised learning works without labels; clustering groups similar objects so that within-cluster similarity is high and between-cluster similarity is low. Similarity is measured by distance (Euclidean, Manhattan) or correlation. Main families: hierarchical and partitional.

## Hierarchical Clustering: Agglomerative Algorithm
Bottom-up approach: start with each object as its own cluster, repeatedly merge the two closest clusters until one remains.
1. Compute the distance matrix.
2. Merge the closest pair.
3. Update distances (linkage: single, complete, average, Ward).
4. Record the merge in a dendrogram; cut it to choose the number of clusters.
It is deterministic and visual but costs O(n²) memory, which limits it to moderate data sets.

## Partitional Clustering: K-Means
Requires k in advance and iterates:
1. Choose k initial centroids.
2. Assign each point to the nearest centroid.
3. Recompute each centroid as the mean of its points.
4. Repeat until assignments stop changing.
Minimises the within-cluster sum of squares. Sensitive to initialization (k-means++ helps), assumes spherical clusters and is only locally optimal; the elbow method or silhouette score guides k.

## Association Rule Mining: Apriori
Finds rules X → Y in transaction data. Measures: support(X→Y) = P(X∪Y), confidence = P(Y|X), lift = confidence / P(Y). Apriori uses the principle that every subset of a frequent itemset is frequent: it generates candidate itemsets level by level from frequent (k-1)-itemsets, counts support in the database, and prunes those below minimum support before mining rules from them.

## Quick self-check
1. Why is Naive Bayes called "naive"? - It assumes feature independence given the class.
2. What does the dendrogram cut decide in agglomerative clustering? - The number of clusters.
3. State the Apriori principle. - If an itemset is frequent, all its subsets are frequent; if a subset is infrequent, the superset cannot be frequent.
