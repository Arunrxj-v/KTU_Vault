# Advanced Machine Learning (221TCS100) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
The powerful pre-deep-learning methods that remain strong baselines and interpretable tools: margin methods, ensembles, probabilistic models and unsupervised techniques.
## Margin-based models: SVM
The maximal-margin hyperplane separates classes with the largest gap. The soft-margin SVM allows slack xi and trades margin against errors with C: minimise (1/2)||w||^2 + C sum xi, equivalent to hinge loss plus L2 regularization.
The dual formulation depends only on support vectors, which enables the kernel trick K(x, x') - linear, polynomial or RBF - to compute inner products in a high-dimensional feature space implicitly. Support vector regression adapts the same idea with an epsilon-insensitive loss. Cost is roughly O(n^2) to O(n^3).
## Ensemble methods
- **Bagging** reduces variance: train on bootstrap samples and average; random forests add feature subsampling and give out-of-bag error estimates.
- **Boosting** reduces bias: AdaBoost reweights misclassified points; gradient boosting fits successive trees to the negative gradient of the loss, with shrinkage and tree depth controlling overfitting (XGBoost, LightGBM and CatBoost are engineering variants).
- **Stacking** blends base predictions through a meta-learner.
**Exam tip:** Bagging is for variance, boosting for bias. Adding trees to a random forest stabilises performance, while too many boosting rounds can overfit.
## Probabilistic and Bayesian models
Naive Bayes assumes conditional independence of features. LDA and QDA model class-conditional Gaussians. Bayesian inference combines prior and likelihood into a posterior. Gaussian processes define distributions over functions via kernels. Expectation-Maximization alternates responsibilities (E-step) and parameter updates (M-step), monotonically increasing the likelihood for Gaussian mixture models.
## Unsupervised methods
k-means (Lloyd's algorithm; choose k from the elbow or silhouette), hierarchical clustering, DBSCAN for arbitrary shapes and noise; PCA (eigenvectors of the covariance matrix, variance explained), kernel PCA, t-SNE and UMAP for visualization, ICA for source separation, matrix factorization for recommenders, and anomaly detection.
## Model selection and interpretability
Compare models with nested cross-validation and inspect calibration curves (Platt scaling or isotonic regression) when predicted probabilities matter. For interpretation use permutation importance, partial dependence plots and SHAP values; for linear models read coefficients with their units. Simpler models are preferable when data is small or explanations matter, and a strong baseline such as gradient boosting on tabular data should be beaten before moving to a more complex model.

## Quick self-check
1. What does the kernel trick achieve? - Computes dot products in a high-dimensional space without explicitly mapping points there.
2. What does EM guarantee? - The observed-data log-likelihood never decreases, so iterations converge to a local optimum.
3. Why standardize features before k-means or PCA? - Both are distance or variance based and would otherwise be dominated by large-scale features.
