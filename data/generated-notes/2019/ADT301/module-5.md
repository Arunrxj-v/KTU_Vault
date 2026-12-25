# Foundations Of Data Science (ADT301) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

A model is only useful if its performance is measured honestly. This module covers the confusion matrix and derived metrics, cross-validation, ROC-AUC, ensemble methods (bagging and boosting), and the ethical and research challenges of data science.

## Confusion matrix and derived metrics

For a binary classifier:

| | Predicted positive | Predicted negative |
|---|---|---|
| **Actual positive** | TP | FN |
| **Actual negative** | FP | TN |

- **Accuracy** = (TP+TN)/total - overall correctness, misleading on imbalanced data.
- **Precision** = TP/(TP+FP) - of those predicted positive, how many are right.
- **Recall (sensitivity)** = TP/(TP+FN) - of actual positives, how many were found.
- **Specificity** = TN/(TN+FP) - of actual negatives, how many were correctly rejected.
- **F1** = harmonic mean of precision and recall.

**Worked example:** disease screening of 200 patients: TP=50, FN=30, FP=20, TN=100.

- Precision = 50/70 ≈ 0.714
- Recall/sensitivity = 50/80 = 0.625
- Specificity = 100/120 ≈ 0.833
- Accuracy = 150/200 = 0.75

The model misses 37.5% of diseased patients - a serious issue even though accuracy looks acceptable.

**Past KTU questions:** Explain the confusion matrix and its components; construct the confusion matrix for the disease-screening scenario and calculate precision, recall, specificity and accuracy; explain sensitivity and specificity and their importance.

## K-fold cross-validation

Instead of one train/test split, divide the data into $k$ folds (typically 5 or 10). Train on $k-1$ folds and test on the remaining fold; repeat until every fold has been the test set; average the results.

- **Advantages:** uses all data for both training and testing, gives a variance estimate, reduces the chance of a lucky split, and works with small datasets.
- **Drawbacks:** $k$ times the training cost, correlated folds, and it can leak information if preprocessing is done before splitting (do it inside each fold).
- **Compared with hold-out:** hold-out is faster and simpler but high-variance; k-fold is more reliable but slower.

**Past KTU question:** Describe K-fold cross-validation, its steps, and its advantages/drawbacks compared with hold-out validation.

## ROC curve and AUC

The ROC curve plots **true positive rate (sensitivity)** against **false positive rate (1 - specificity)** across all classification thresholds.

- A point at (0,1) is perfect; the diagonal is random guessing.
- **AUC** is the area under the curve, between 0.5 (random) and 1 (perfect).
- AUC measures ranking quality independent of threshold and class balance, which is why it is often preferred to accuracy for comparing models - especially with imbalanced classes.

**Past KTU question:** What is an ROC curve and how is AUC used to assess model performance? Discuss the advantages of ROC-AUC over accuracy.

## Bagging and boosting

- **Bagging (bootstrap aggregating):** train many models on bootstrap samples and average/vote. It reduces variance, especially for unstable learners like deep decision trees, and is parallelisable. Random Forests add random feature selection at each split.
- **Boosting:** train models sequentially, each focusing on the errors of the previous ones (AdaBoost reweights misclassified samples; gradient boosting fits residuals). It reduces bias and often achieves very high accuracy, but is sequential and sensitive to noise and overfitting.

**Past KTU question:** Explain the concept of bagging and boosting. What is bagging and how does it improve model performance?

## Ethical, privacy and research concerns

- **Privacy:** personal data can be re-identified; anonymisation is imperfect. Techniques: differential privacy, aggregation, access control, consent.
- **Bias and fairness:** models trained on biased data can discriminate by gender, caste or region.
- **Transparency:** black-box decisions in credit or hiring need explainability.
- **Security:** poisoning and evasion attacks.
- **Misuse:** surveillance and manipulation.

One major research challenge is **reproducibility and data availability**: results are hard to verify when code, data and preprocessing are not shared, which slows cumulative progress. 

**Past KTU questions:** Explain a major ethical or privacy concern in data science and why it matters; describe a major research challenge in data science and its implications.

## Quick self-check

1. **When is accuracy misleading?** With imbalanced classes, e.g. a rare-disease detector that always predicts negative.
2. **What is the main advantage of k-fold over hold-out?** More reliable performance estimates using all data.
3. **What does AUC = 0.5 mean?** The classifier ranks no better than random.
