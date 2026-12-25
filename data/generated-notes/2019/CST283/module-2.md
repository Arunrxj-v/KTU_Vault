# Python For Machine Learning (CST283) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Raw data is rarely ready for a model. This module covers cleaning, encoding and scaling features, splitting data honestly, and exploring it visually before training anything.

## Data Cleaning

**Definition:** Detecting and correcting errors, inconsistencies and missing values in a dataset.

- Missing values: drop rows/columns (`dropna`) when loss is small, or fill (`fillna`) with mean, median, mode or a model-based estimate.
- Duplicates: `drop_duplicates()`.
- Outliers: detect with the IQR rule (outside Q1 - 1.5·IQR to Q3 + 1.5·IQR) or z-scores (|z| > 3); decide whether to remove, cap or keep them.
- Type conversion: parse dates, convert strings to numbers, strip whitespace.
- For right-skewed features, a log transform or a robust scaler often handles extreme values better than plain standardization.

**Exam tip:** Justify each cleaning choice - deleting data changes the distribution and should be explained.

## Feature Engineering, Encoding and Scaling

- Categorical encoding: one-hot encoding for nominal categories, label/ordinal encoding for ordered ones.
- Scaling: standardization (z = (x - μ)/σ) or min-max normalization to [0, 1]; distance-based algorithms (kNN, k-means, SVM) and regularized models need it.
- Feature creation: ratios, polynomial terms, date parts, text counts.
- Train/test split: typically 70/30 or 80/20; stratify for imbalanced classes; never let test data influence preprocessing (data leakage).

**Exam tip:** Fit scalers and encoders on the training set only, then transform the test set - a classic exam point.

## Visualization and Exploratory Data Analysis

**Definition:** Using summary statistics and plots to understand distributions, relationships and anomalies.

- Summary statistics: mean, median, standard deviation, quantiles, value counts.
- Plots with matplotlib/seaborn: histogram (distribution), box plot (spread and outliers), scatter (relationship), bar chart (categories), heatmap of the correlation matrix.
- Correlation measures linear association (-1 to +1) and does not imply causation.

**Exam tip:** Name the plot for the question: distribution → histogram/box; relation between two numerics → scatter; many variables → correlation heatmap.

## Quick self-check

1. When would you use median rather than mean imputation? (For skewed data or when outliers would distort the mean.)
2. Why one-hot encode nominal categories? (Models would otherwise treat arbitrary codes as ordered magnitudes.)
3. What is data leakage? (Information from the test set influencing training/preprocessing, inflating performance.)

