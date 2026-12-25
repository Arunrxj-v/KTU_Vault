# INTRODUCTION TO DATA SCIENCE (PBADT304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces the basic machine learning algorithms used in data science: linear and logistic regression, classifiers, feature generation and selection, and tree-based ensembles. The focus is on what each method does, how it is trained and evaluated, and when to use it.

## Linear regression
**Definition:** A model for a continuous target as a linear combination of input features.
- Model: y = β0 + β1x1 + … + βpxp + ε.
- Fit by ordinary least squares, minimising Σ(yi − ŷi)²; the closed form is β = (XᵀX)⁻¹Xᵀy.
- Evaluation: R² (fraction of variance explained) and RMSE.
- Assumptions: linearity, independent errors, constant error variance, approximately normal errors; multicollinearity harms coefficient stability.
**Tiny example:** regressing marks on hours studied - the slope is the predicted mark change per extra hour. **Exam tip:** R² measures association, not causation.

## Logistic regression
**Definition:** A model that predicts the probability of class membership using the logistic (sigmoid) function.
- z = β0 + β1x1 + … + βpxp; p = 1/(1 + e^−z).
- Log-odds: log(p/(1 − p)) = z, so the model is linear in the log-odds.
- Fit by maximum likelihood, i.e., minimising log loss.
- A threshold (often 0.5) converts probability into a class; evaluate with precision, recall and AUC.
**Exam tip:** despite the name, logistic regression is a classifier, not a regression of a continuous target.

## Classifiers
**Definition:** Models that assign a class label to an input.
- They learn from labelled data (supervised learning) and are checked on unseen data.
- Examples: k-nearest neighbours, Naive Bayes, logistic regression, support vector machines, decision trees, random forests.
- Key concerns: generalisation, overfitting, class imbalance and the right evaluation metric.

## Feature generation and feature selection
**Feature generation** creates new informative attributes: ratios, differences, interaction terms, polynomial terms, one-hot encodings, aggregates and text embeddings.
**Feature selection** chooses a subset of the existing features.
- Why: the curse of dimensionality, reduced overfitting, faster training and better interpretability.
- Selection differs from extraction: PCA creates new features, while selection keeps original ones.

## Feature selection algorithms: filters
**Definition:** Methods that rank features by a statistical score computed independently of the learning algorithm.
- Examples: variance threshold, correlation, chi-square, ANOVA F-test, mutual information.
- Pros: fast and model-agnostic.
- Cons: ignore feature interactions and the needs of the final model.

## Wrappers
**Definition:** Methods that search over feature subsets using model performance as the objective.
- Examples: forward selection, backward elimination, recursive feature elimination.
- Each candidate subset is evaluated with cross-validation.
- Pros: capture interactions and are tailored to the model.
- Cons: computationally expensive and prone to overfitting the validation folds.
**Exam tip:** filter = statistic before the model; wrapper = model inside the search loop.

## Decision trees
**Definition:** A hierarchical model that splits data by feature tests and predicts at the leaves.
- Splitting criteria: entropy H = −Σ pi log2 pi and information gain IG = H(parent) − Σ (|Sv|/|S|)·H(Sv); Gini impurity = 1 − Σ pi².
- Grow greedily, stop by depth or minimum samples, and prune to control overfitting.
- Pros: interpretable, handle mixed data types and non-linear relations; cons: unstable and easily overfit.
**Tiny example:** a root split on "age ≤ 30" sends records left or right before the next test.

## Random forests
**Definition:** An ensemble of decision trees, each trained on a bootstrap sample with a random subset of features considered at every split.
- Prediction: majority vote for classification, average for regression.
- Averaging reduces variance compared with one tree.
- Out-of-bag samples provide an internal error estimate and permit feature importance.
- Pros: robust and accurate with little tuning; cons: less interpretable and slower.

## Quick self-check
1. What kind of task is logistic regression used for? - Binary classification (estimating class probabilities).
2. Filter versus wrapper? - A filter scores features independently of the model; a wrapper uses model performance.
3. What is the Gini impurity of a pure node? - Zero.
