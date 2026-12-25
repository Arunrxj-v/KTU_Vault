# Advanced Topics in Machine Learning (CST396) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers unsupervised grouping: how to measure similarity between points, how to build clusters bottom-up, how to partition with k-means and k-medoids, and how to model clusters probabilistically with Gaussian mixtures trained by Expectation Maximisation.

## Similarity measures
Clustering depends on a notion of closeness.
- **Euclidean distance** d(x, y) = √Σ(xᵢ − yᵢ)² – the default for continuous features.
- **Manhattan distance** Σ|xᵢ − yᵢ| – more robust to outliers.
- **Cosine similarity** (x·y)/(‖x‖‖y‖) – angle-based, common for text.
- A distance must satisfy non-negativity, symmetry and the triangle inequality; a similarity is a related score that increases with closeness.
**Exam tip:** Standardise features before distance-based clustering, otherwise large-scale features dominate.

## Hierarchical agglomerative clustering
Start with each point in its own cluster and repeatedly merge the closest pair.
- Linkage defines cluster distance: single (closest pair), complete (farthest pair), average, or Ward (minimum variance increase).
- The result is a dendrogram; cutting it at a height gives a flat clustering.
- Complexity is typically O(n² log n) or O(n³) naively, so it does not scale well to millions of points.
- Single linkage can chain elongated clusters; Ward tends to give compact, balanced ones.

## K-means partitional clustering
Objective: minimise within-cluster sum of squares J = Σₖ Σ_{x∈Cₖ} ‖x − μₖ‖².
Algorithm:
1. Choose k and initialise centroids.
2. Assign each point to the nearest centroid.
3. Recompute each centroid as the mean of its members.
4. Repeat steps 2–3 until assignments stop changing.
- Converges to a local optimum, so it is run with several initialisations (k-means++).
- Sensitive to k, outliers and non-spherical clusters.

## K-medoids clustering
Medoids are actual data points that represent a cluster.
- Objective uses the sum of dissimilarities to the medoid, so any distance measure works.
- PAM (Partitioning Around Medoids) swaps a medoid with a non-medoid when the total cost decreases.
- More robust to outliers and noise than k-means, but more expensive per iteration.
**Exam tip:** K-means centroid = mean; k-medoid = an existing point – a classic compare-and-contrast question.

## Gaussian mixture models and the EM algorithm
A GMM models the data as p(x) = Σₖ πₖ N(x | μₖ, Σₖ).
- EM alternates: **E-step** computes responsibilities rₖₙ = πₖN(xₙ | μₖ, Σₖ) / Σⱼ πⱼN(xₙ | μⱼ, Σⱼ); **M-step** updates πₖ, μₖ, Σₖ from the weighted points.
- The likelihood increases at every iteration, converging to a local optimum.
- GMMs give soft assignments and can model elliptical clusters, unlike k-means.
**Exam tip:** K-means is the limiting case of a GMM with equal, spherical covariances – useful for linking the two.

## Quick self-check
1. Which linkage merges clusters based on their closest pair of points? *Single linkage.*
2. What is the k-means objective function? *The within-cluster sum of squared distances to centroids.*
3. What are the two EM steps? *Expectation (compute responsibilities) and Maximisation (re-estimate parameters).*
