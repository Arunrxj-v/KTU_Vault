# Introduction to Artificial Intelligence and Data Science (GNEST305) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module explains why linear algebra is the natural language of data - vectors and matrices as representations, factorisations that reveal structure - and how SVD, spectral decomposition and PCA are used for dimensionality reduction.

## Role of linear algebra in data representation and analysis
- A dataset is a matrix X of shape n × d: n samples as rows, d features as columns.
- Vectors represent data points; the norm ||x||₂ = √(Σ x_i²) measures size and the dot product x·y measures similarity; cosine similarity is x·y/(||x|| ||y||).
- Matrix multiplication performs linear transformations and batched computations; transpose, inverse and rank describe structure.
- Many ML algorithms are linear algebra in disguise: least-squares regression, PCA via eigen-decomposition, neural networks as stacked matrix products.

## Matrix decomposition
Matrix decomposition factorises a matrix into simpler matrices that expose structure:
- LU: A = LU, useful for solving linear systems.
- QR: A = QR with Q orthogonal and R upper triangular.
- Eigen (spectral) decomposition for symmetric matrices.
- SVD for any matrix.
They are used for solving systems, least squares, compression, denoising and dimensionality reduction.

## Singular value decomposition (SVD)
Any m × n matrix A can be written A = U Σ Vᵀ:
- U (m × m) and V (n × n) are orthogonal; their columns are the left and right singular vectors.
- Σ is m × n diagonal with singular values σ₁ ≥ σ₂ ≥ ... ≥ 0.
- A v_i = σ_i u_i; the squared singular values are eigenvalues of AAᵀ and AᵀA.
- **Low-rank approximation:** keeping the first k terms gives A ≈ U_k Σ_k V_kᵀ, the best rank-k approximation in the Frobenius norm (Eckart-Young theorem).
- Applications: image compression, latent semantic analysis, recommender systems, noise reduction.
- **Exam tip:** For a centred data matrix, the singular values are related to the variance along the principal directions.

## Spectral decomposition
For a real symmetric matrix A: A = Q Λ Qᵀ, where Q is orthogonal (eigenvectors) and Λ is diagonal with real eigenvalues.
- The eigenvectors form an orthonormal basis; A scales each eigenvector component by its eigenvalue.
- Positive (semi)definite matrices have positive (non-negative) eigenvalues. Covariance matrices are symmetric positive semidefinite, so spectral decomposition applies directly.
- Non-symmetric matrices need not be orthogonally diagonalisable.

## Dimensionality reduction
Dimensionality reduction maps data from high to low dimension while preserving important structure.
- Benefits: less noise, faster computation, easier visualisation, reduced overfitting.
- Linear methods: PCA and SVD-based projection. Non-linear methods include t-SNE, UMAP and autoencoders.
- The projection onto k directions is X W_k, where W_k holds the top directions.

## Principal component analysis (PCA)
PCA finds orthogonal directions of maximum variance:
1. Centre the data by subtracting each feature's mean.
2. Compute the covariance matrix C = (1/(n-1)) XᵀX (or use the SVD of X).
3. Find the eigenvalues and eigenvectors of C, sorted by eigenvalue descending.
4. Keep the first k eigenvectors as principal components and project: Z = X W_k.
- Total variance = sum of eigenvalues; the explained variance ratio of component i is λ_i / Σλ_j.
- Choose k from cumulative explained variance (e.g. 90-95%) or a scree plot.
- PCA is unsupervised and linear, and is sensitive to scaling - standardise features first when units differ.
- **Exam tip:** PCA maximises variance, which is the same as minimising the average squared reconstruction error.

## Quick self-check
1. What is the shape of Σ in the SVD of a 4 × 3 matrix? - 4 × 3, with at most 3 non-zero singular values.
2. What does the spectral decomposition require of a matrix? - That it be real symmetric, to get orthogonal eigenvectors with real eigenvalues.
3. What is the first step of PCA? - Centre (and usually standardise) the data.
