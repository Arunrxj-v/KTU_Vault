# Concepts In Machine Learning (CST383) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns to unsupervised learning, where structure is discovered without labels. It covers clustering (similarity measures, hierarchical agglomerative clustering, k-means and expectation maximisation) and dimensionality reduction (PCA, factor analysis, multidimensional scaling and LDA).

## Similarity Measures
A similarity or distance function quantifies how close two examples are, and the choice strongly affects clustering.
- Euclidean distance `||x - y||2` suits continuous, comparable features; Manhattan distance is more robust to outliers.
- Cosine similarity `xᵀy / (||x|| ||y||)` suits text and high-dimensional sparse data.
- Jaccard similarity handles sets and binary features; correlation measures linear association after centring.
Always scale features first, because distances are dominated by large-range variables.
**Exam tip:** Justify a distance choice for a given dataset type in one sentence.

## Hierarchical Agglomerative Clustering
Bottom-up clustering: start with each point as a cluster and repeatedly merge the closest pair.
- Linkage defines cluster distance: single (minimum), complete (maximum), average, centroid or Ward (variance increase).
- The merge history is visualised as a dendrogram; cutting it at a height yields a partition.
- It needs no preset `k` but costs `O(n²)` memory and is sensitive to linkage choice and noise.
**Exam tip:** Single linkage can chain unrelated points; complete linkage tends to produce compact clusters.

## K-means Partitional Clustering
K-means partitions data into `k` clusters around centroids.
1. Initialise `k` centroids (e.g. k-means++).
2. Assign each point to the nearest centroid.
3. Recompute centroids as the mean of assigned points.
4. Repeat until assignments stop changing.
It minimises the within-cluster sum of squares `Σk Σ_{x∈Ck} ||x - μk||²`, converges to a local optimum, assumes roughly spherical, similarly sized clusters, and is sensitive to initialisation and outliers. Choose `k` with the elbow method or silhouette score.
**Exam tip:** Run two iterations by hand on a small 2-D dataset.

## Expectation Maximization for Soft Clustering
EM fits a Gaussian mixture model by alternating two steps:
- **E-step:** compute responsibilities `rik = πk N(xi | μk, Σk) / Σj πj N(xi | μj, Σj)`.
- **M-step:** update `πk`, `μk`, `Σk` from the responsibilities (weighted means and covariances).
The log-likelihood increases monotonically each iteration, but EM converges only to a local optimum. Soft assignments avoid the hard boundaries of k-means.
**Exam tip:** Contrast EM (soft, probabilistic, elliptical clusters) with k-means (hard, spherical).

## Principal Component Analysis
PCA finds orthogonal directions of maximum variance.
1. Centre the data (and standardise if units differ).
2. Compute the covariance matrix `Σ`.
3. Take the eigenvectors with the largest eigenvalues.
4. Project onto them.
It decorrelates features, enables compression and visualisation, and the explained-variance ratio guides how many components to keep. It is linear and unsupervised, and variance is not always the same as class-relevant structure.
**Exam tip:** Sketch two correlated variables and the rotated PCA axes.

## Factor Analysis
A latent-variable model: `x = Λf + ε`, where `f` are latent factors, `Λ` loadings and `ε` Gaussian noise with diagonal covariance `Ψ`.
- Unlike PCA, factor analysis models noise explicitly per variable, so it often finds more interpretable structure.
- The factors are rotation-ambiguous; varimax and other rotations improve interpretability.
- Fit by EM or eigen-decomposition of the reduced correlation matrix.
**Exam tip:** State the modelling difference: PCA explains total variance; factor analysis explains shared covariance.

## Multidimensional Scaling
MDS embeds points in a low-dimensional space that preserves pairwise dissimilarities.
- Classical MDS double-centres the squared distance matrix and takes its top eigenvectors (equivalent to PCA on distances).
- Metric MDS minimises a stress function; non-metric MDS preserves only the rank order of distances.
- Useful for visualising perceptual or similarity data where no feature vectors exist.
**Exam tip:** Remember the input is a distance matrix, not raw features.

## Linear Discriminant Analysis
LDA is a supervised projection that maximises class separation.
- It maximises the Fisher criterion `wᵀSb w / wᵀSw w`, where `Sb` is between-class scatter and `Sw` within-class scatter.
- The solution comes from the generalised eigenproblem `Sw^-1 Sb w = λw`; at most `C - 1` discriminant directions exist for `C` classes.
- As a classifier it assumes Gaussians with shared covariance, giving linear boundaries.
**Exam tip:** Contrast PCA (unsupervised, maximum variance) with LDA (supervised, maximum class separation).

## Quick self-check
1. *Which clustering method builds a dendrogram?* - Hierarchical agglomerative clustering.
2. *What do the E and M steps of EM do?* - E computes responsibilities; M updates mixture parameters.
3. *Why does LDA produce at most C - 1 components?* - The between-class scatter has rank at most `C - 1`.
