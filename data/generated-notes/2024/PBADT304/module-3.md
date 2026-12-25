# INTRODUCTION TO DATA SCIENCE (PBADT304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers preparing data for analysis and understanding it before modelling. It walks through the pre-processing tasks - cleaning, integration, reduction, transformation and discretization - then evaluates classifiers and closes with exploratory data analysis and its philosophy.

## Data cleaning
**Definition:** Detecting and correcting inaccurate, incomplete or inconsistent data.
- **Missing values:** drop records, or impute with mean/median/mode or a model-based estimate.
- **Noise:** smooth with binning, regression or clustering.
- **Outliers:** flag values outside Q1 − 1.5·IQR or Q3 + 1.5·IQR, or with large z-scores; inspect before removing.
- Remove duplicate records and standardise formats and units.
**Exam tip:** never delete missing data blindly - deletion can bias the sample.

## Data integration
**Definition:** Combining data from multiple sources into one coherent store.
- Challenges: schema conflicts, differing names and units, redundancy, and entity resolution (the same real entity under different keys).
- Techniques: schema matching, record linkage, correlation analysis.
- Example: joining a customer table with a transaction table on customer ID.
**Exam tip:** high correlation between two attributes can signal redundancy.

## Data reduction
**Definition:** Replacing data with a much smaller representation that yields similar analytical results.
- Dimensionality reduction: PCA, feature selection.
- Numerosity reduction: sampling, histograms, clustering, data cubes.
- Compression: lossless versus lossy.
- Benefits: faster computation, less storage and less noise.

## Data transformation and discretization
**Transformation:**
- Min-max normalisation: x' = (x − min)/(max − min).
- Z-score standardisation: x' = (x − μ)/σ.
- Aggregation, attribute construction, one-hot encoding, log transforms.
**Discretization:** converting continuous attributes into intervals.
- Equal-width: uniform ranges; equal-frequency: equal counts per bin.
- Entropy-based (including MDL) methods split where class information is maximised.
- Concept hierarchies: city → state → country.
**Exam tip:** z-score changes scale and location but not shape; min-max bounds values to [0, 1].

## Evaluation of classification methods: confusion matrix, Student's t-tests and ROC curves
**Confusion matrix** for two classes:

| | Predicted + | Predicted − |
|---|---|---|
| Actual + | TP | FN |
| Actual − | FP | TN |

- Accuracy = (TP + TN)/N
- Precision = TP/(TP + FP)
- Recall (sensitivity) = TP/(TP + FN)
- Specificity = TN/(TN + FP)
- F1 = 2·P·R/(P + R)

**Student's t-test** compares two classifiers' error rates across repeated folds. For paired folds, t = d̄/(sd/√n), where d̄ is the mean per-fold error difference, with n − 1 degrees of freedom.
**ROC curve:** plots true positive rate against false positive rate = FP/(FP + TN) as the threshold varies. AUC = 1 is perfect, 0.5 is random.
**Exam tip:** accuracy misleads on imbalanced data - prefer precision, recall, F1 or AUC.

## Exploratory Data Analysis - basic tools
- Summary statistics: mean, median, standard deviation, min/max, quartiles, missing counts.
- Plots: histogram (distribution), box plot (spread and outliers), scatter plot (relationships), bar chart (categories), pair plots.
- Graphs: correlation heatmaps and network views.
- The goal is to understand structure and quality before modelling.

## Philosophy of EDA
- Tukey's view: EDA is detective work - examine data before assuming a model.
- It is iterative and visual, and aims at hypothesis generation rather than confirmation; confirmatory analysis tests the hypotheses afterwards.
- It favours resistant statistics such as the median, which are less sensitive to outliers.
- Keep the analyst in the loop: question assumptions and look for surprises.

## Quick self-check
1. What is the formula for F1? - F1 = 2·P·R/(P + R).
2. What does an AUC of 0.5 mean? - The classifier is no better than random.
3. Which discretization gives equal counts per bin? - Equal-frequency (equal-depth) discretization.
