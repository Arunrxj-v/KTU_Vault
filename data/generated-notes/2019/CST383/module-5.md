# Concepts In Machine Learning (CST383) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about evaluating and improving classifiers: the standard performance measures, ROC analysis, resampling methods, ensemble techniques and the bias-variance decomposition. It ends with a practical face-detection case study that ties the concepts together.

## Classification Performance Measures
From the confusion matrix with TP, FP, FN and TN:
- **Precision** `P = TP/(TP+FP)`: of the predicted positives, how many are correct.
- **Recall (sensitivity)** `R = TP/(TP+FN)`: of the actual positives, how many were found.
- **Accuracy** `(TP+TN)/N`: misleading under class imbalance.
- **F-measure** `F1 = 2PR/(P+R)`: harmonic mean balancing precision and recall.
Report the full matrix; macro, micro and weighted averages differ for multi-class problems.
**Exam tip:** For a rare-disease detector with 99% accuracy but low recall, explain why accuracy is deceptive.

## ROC Curve and AUC
The receiver operating characteristic plots true positive rate against false positive rate as the threshold varies.
- The diagonal is random guessing; curves closer to the top-left corner are better.
- **AUC** is the probability that a randomly chosen positive is ranked above a randomly chosen negative: 0.5 random, 1.0 perfect.
- For highly imbalanced data, the precision-recall curve is often more informative than ROC.
**Exam tip:** Be able to move a threshold and state how TP, FP and the operating point change.

## Bootstrapping and Cross Validation
- **Bootstrapping:** resample with replacement `B` times, refit, and use the spread of estimates for standard errors, confidence intervals or the .632 estimator.
- **k-fold cross validation:** split into `k` folds, train on `k-1`, test on the rest, average; stratified folds preserve class ratios; leave-one-out is the `k = n` extreme.
- Always keep a held-out test set; use nested CV when both tuning and performance estimation are needed.
**Exam tip:** Explain why CV gives a better estimate of generalisation error than training error alone.

## Ensemble Methods
Ensembles combine several weak learners into a stronger predictor.
- **Bagging:** train models on bootstrap samples in parallel and average; reduces variance (random forests add feature subsampling).
- **Boosting:** train sequentially, reweighting errors; reduces bias (AdaBoost, gradient boosting).
- **Stacking:** a meta-learner combines base-model predictions.
Diversity among members is essential; identical models gain nothing.
**Exam tip:** Match bagging to variance reduction and boosting to bias reduction.

## Bias-Variance Decomposition
For squared loss, the expected error at a point decomposes as:
`E[(y - f̂(x))²] = Bias² + Variance + σ²` (irreducible noise),
where `Bias = E[f̂] - f` and `Variance = E[(f̂ - E[f̂])²]`.
- High bias means underfitting (too simple); high variance means overfitting (too complex).
- More data lowers variance; regularisation and simpler models lower variance but raise bias; ensembles shift this trade-off.
**Exam tip:** Sketch the U-shaped test error curve against model complexity and label the two regimes.

## Case Study: Face Detection
Face detection is a sliding-window binary classification problem: is a patch a face or not?
- A classic pipeline is Viola-Jones: Haar-like features computed with an integral image, AdaBoost to select a few strong features, and a cascade that rejects most background windows cheaply (high recall at each stage, low false-positive rate overall).
- Non-maximum suppression merges overlapping detections; data augmentation handles pose, lighting and occlusion variation.
- Evaluate with precision, recall, ROC/AUC and per-scale performance, not accuracy alone (face windows are a tiny minority of patches).
**Exam tip:** Explain why the cascade gives fast detection with high recall.

## Quick self-check
1. *Which measure should you use when positives are rare?* - Precision, recall or F1 (and the PR curve), not accuracy.
2. *What does bagging do to bias and variance?* - It mainly reduces variance.
3. *What does an AUC of 0.5 mean?* - The classifier ranks no better than random guessing.
