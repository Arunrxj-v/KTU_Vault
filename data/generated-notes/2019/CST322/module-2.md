# Data Analytics (CST322) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces data analytics as a discipline and the process by which analytics projects are organised. It then covers the data-handling steps that precede modelling: collection and sampling, preprocessing, and dimensionality reduction.

## Introduction to Data Analysis and Analytics
Data analysis is the process of inspecting, cleansing and modelling data to extract useful information. Analytics extends this into decision support. The usual taxonomy is:
- **Descriptive** - what happened (dashboards, summary statistics).
- **Diagnostic** - why it happened (drill-down, correlation).
- **Predictive** - what will happen (classification, regression).
- **Prescriptive** - what should be done (optimization, simulation).

## The Analytics Process Model
A structured analytics project follows roughly the CRISP-DM-style cycle: business understanding → data understanding → data preparation → modelling → evaluation → deployment. The model is iterative: evaluation findings send the analyst back to data preparation or modelling, and deployment generates new data for the next cycle.

## Analytical Model Requirements
An analytical model should be valid (it represents the underlying phenomenon), accurate on unseen data, interpretable by domain experts, and practically usable. Meeting these requirements needs sufficient and clean data, meaningful features, a suitable algorithm and a clearly stated objective. Overfitting - memorising the training data - is avoided by holding out validation data and keeping the model as simple as the problem allows (parsimony).

## The Data Analytics Life Cycle
The life cycle organises the work into six phases: discovery (frame the problem and form hypotheses), data preparation (clean and transform), model planning (choose methods), model building (train and tune), communication of results (visualise and explain), and operationalization (deploy and monitor). It is iterative rather than strictly linear.

## Data Collection and Sampling
Data comes from databases, flat files, web scraping, sensors, APIs and surveys. Sampling selects a subset for analysis and cuts cost while often improving quality.
- **Simple random** - every individual equally likely.
- **Systematic** - every k-th element after a random start.
- **Stratified** - sample within homogeneous groups; preserves population proportions.
- **Cluster** - sample whole groups.
- **Convenience** - whatever is easiest; prone to bias.
**Exam tip:** Stratified sampling is used when sub-groups must be represented proportionally; cluster sampling is used when the population is naturally grouped and listing everyone is impractical.

## Data Preprocessing
- **Cleaning:** handle missing values (drop, or impute mean/median/mode or a model prediction), detect outliers (z-score, IQR rule), remove duplicates and fix inconsistent formats.
- **Transformation:** normalization (x' = (x - min)/(max - min)) and standardization (z = (x - μ)/σ), one-hot encoding of categorical variables, and discretization.
- **Integration:** combine sources and resolve schema and unit conflicts.

## Dimensionality Reduction
Reducing the number of features keeps the essential structure while removing noise. **Principal Component Analysis (PCA)** computes the covariance matrix, finds its eigenvectors and eigenvalues, and projects data onto the top-k components that explain most of the variance. **Feature selection** (filter, wrapper, embedded methods) instead keeps a subset of the original features. Benefits: less noise, faster training, easier visualization and reduced overfitting.
**Exam tip:** PCA creates new, uncorrelated features (components); feature selection keeps original ones. PCA components are ordered by explained variance.

## Quick self-check
1. Name the phases of the data analytics life cycle. - Discovery, data preparation, model planning, model building, communication, operationalization.
2. How do normalization and standardization differ? - Normalization rescales to [0, 1]; standardization centres on mean 0 with unit variance.
3. Why is stratified sampling used? - To preserve the proportion of sub-groups present in the population.
