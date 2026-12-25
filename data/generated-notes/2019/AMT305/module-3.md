# Introduction to Machine Learning (AMT305) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies Python to machine learning: the core libraries, loading and handling data sets, cleaning and preprocessing, and visualization. It emphasizes reproducible, leak-free preparation of data.

## Essential Python Libraries and ML Functions
- NumPy: n-dimensional arrays, vectorized operations, broadcasting, linear algebra and random numbers; it is the foundation of the scientific stack.
- pandas: Series and DataFrame for tabular data, indexing, grouping, joins and missing-data handling.
- Matplotlib: figures and axes, line, bar, scatter and histogram plots, customization; other libraries build on it.
- scikit-learn: a consistent estimator API (fit, predict, transform), pipelines, metrics and model selection tools.
- Typical workflow: load → inspect → clean → transform → split → train → evaluate → tune; the libraries map onto each stage.
**Exam tip:** Know which library owns which task (arrays → NumPy, tables → pandas, plots → Matplotlib, models → scikit-learn).

## Working with Data Sets
- Loading from CSV, Excel, JSON or SQL; inspecting shape, data types, head() and describe().
- Splitting into training and test sets, watching for leakage and class imbalance.
- Encoding categorical variables (one-hot or ordinal) and scaling numeric ones (standardization or min–max).
- Always keep an untouched test set for the final estimate; use a validation set or cross-validation for tuning.

## Data Cleaning and Pre-processing
- Missing values: drop, impute (mean, median, most frequent or model-based).
- Outliers: detect with the IQR rule or z-scores; decide to remove, cap or keep.
- Also handle duplicates, inconsistent formats, typos and wrong data types.
- Feature engineering: ratios, binning, date parts and interactions; then feature selection (filter, wrapper or embedded methods).
- Use a pipeline so preprocessing is reproducible and applied inside each CV fold.
- Document every transformation; a cleaning decision that is not recorded cannot be reproduced.

## Data Visualization
- Bar chart: comparison across categories; scatter plot: relationship of two continuous variables, clusters and outliers; histogram: distribution of one variable; heatmap: matrices, correlation and missing-data patterns.
- Choose sensible scales, label axes and colour meaningfully; avoid truncated axes that mislead.
- Example: `plt.bar`, `plt.scatter`, `plt.hist` and `sns.heatmap(df.corr())`.
- Plot before modelling: it reveals outliers, skew, class separation and data-entry errors that summary tables hide.

## Quick self-check
1. Which library provides DataFrames? pandas.
2. Why should imputation be inside a pipeline? To avoid leaking test-set information into training.
3. Which plot shows the distribution of a single variable? A histogram.
