# Introduction to Machine Learning (AMT305) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module implements machine learning algorithms in Python and evaluates them: linear regression and its metrics, classification with logistic regression, k-NN, decision trees, SVM and ensembles, and clustering with k-means and hierarchical methods.

## Simple and Multiple Linear Regression
- Simple: y = β0 + β1x + ε; multiple: y = β0 + Σ βi·xi + ε.
- Least-squares fitting minimizes Σ(y − ŷ)²; the normal equations give the coefficients.
- Assumptions: linearity, independence of errors, homoscedasticity, normally distributed errors and no multicollinearity.
- Interpret coefficients as the expected change in y per unit change in xi, holding others constant; inspect residuals for violations.

## Model Evaluation Metrics: MSE, RMSE, R²
- MSE = (1/n)·Σ(y − ŷ)²; it penalizes large errors heavily.
- RMSE = √MSE, in the same units as the target and easier to interpret.
- R² = 1 − SSres/SStot: the fraction of variance explained; it can be negative on test data; adjusted R² accounts for the number of predictors.

## Classification: Logistic Regression, k-NN, Decision Trees
- Logistic regression models P(y=1|x) = σ(w·x + b) with σ(z) = 1/(1+e^(−z)); it is linear in the log-odds and classified by a threshold.
- k-NN predicts from the k nearest training points by vote or average; the distance metric and k matter, scaling is required, and it is a lazy learner.
- Decision trees split recursively by impurity; they are interpretable but overfit without pruning.

## Classification Metrics: Accuracy, Precision, Recall, F1
- Confusion matrix: TP, FP, TN, FN.
- Accuracy = (TP+TN)/total; it is misleading under class imbalance.
- Precision = TP/(TP+FP); recall = TP/(TP+FN); F1 = 2·P·R/(P+R).
- ROC curves and AUC summarize performance across thresholds.

## Support Vector Machines
- A maximum-margin classifier with a soft-margin C parameter and kernel functions; also used for regression (SVR).
- Scale features and tune C and kernel parameters with cross-validation.

## Ensemble Methods: Random Forest, Gradient Boosting
- Random forest: bagged trees with random feature subsets; it mainly reduces variance.
- Gradient boosting: trees fitted sequentially to the gradient (residual) of the loss with shrinkage; it mainly reduces bias; tune learning rate, number of estimators and depth.
- Both illustrate the bias–variance trade-off.

## Clustering: K-means and Hierarchical
- k-means: initialize centroids, assign, update; measure inertia; choose k with the elbow method; assumes roughly isotropic clusters.
- Hierarchical agglomerative clustering with linkage (single, complete, average, Ward); cut the dendrogram to choose clusters.
- Evaluate with silhouettes and, above all, domain sense; scale features first.

## Quick self-check
1. What does RMSE measure? The square root of mean squared error, in target units.
2. When is F1 preferred to accuracy? With imbalanced classes, because it balances precision and recall.
3. What is the difference between random forest and gradient boosting? RF averages independent bagged trees to cut variance; boosting adds trees sequentially to reduce bias.
