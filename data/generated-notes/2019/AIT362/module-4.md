# Programming in R (AIT362) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies R to machine learning: the basic learning paradigms, simple regression and classification models, the full linear-model workflow, regression variants and model comparison, and real-world case studies.

## Basic Concepts of Machine Learning
Machine learning builds models that learn patterns from data rather than following explicit rules.
- **Supervised learning** uses labelled examples (features with a known response) for regression (continuous response) or classification (categorical response).
- **Unsupervised learning** finds structure without labels, e.g. clustering and dimensionality reduction.
- Data are split into training and test sets; performance on unseen data measures generalisation.
- Overfitting fits noise and fails on new data; underfitting misses real structure. Cross-validation trades training data for a reliable error estimate.
- Metrics: RMSE and R² for regression; accuracy, precision, recall and the confusion matrix for classification.

**Exam tip:** A model that scores perfectly on training data but poorly on test data is overfitted.

## Simple Regression and Classification Models
- Simple linear regression predicts a numeric response from one predictor: `lm(y ~ x, data = df)`.
- Logistic regression predicts a probability for a binary response: `glm(y ~ x, family = binomial)`.
- k-nearest neighbours (`class::knn`) assigns the majority class or average of the nearest points.
- Decision trees (`rpart`) split data on predictor thresholds.
- Naive Bayes suits text and categorical features; k-means (`kmeans`) is a basic unsupervised method.

**Exam tip:** Regression predicts a quantity, classification predicts a class.

## Building Linear Models
```r
fit <- lm(y ~ x1 + x2, data = train)
summary(fit)
pred <- predict(fit, newdata = test)
```
- The model is y = β0 + β1x1 + β2x2 + ε; least squares minimises the sum of squared residuals.
- `summary()` reports coefficients, standard errors, t values, p-values, R², adjusted R² and the F-test.
- `fitted()` and `residuals()` extract values; diagnostic plots include residuals versus fitted, QQ plot, scale-location and leverage.
- Analysing the fit checks linearity, constant variance, normality and influential observations (`cooks.distance`, `hatvalues`).
- Refining: transform variables, add or drop predictors, use `step()` with AIC, and validate on test data.

**Exam tip:** R² always rises when a predictor is added; adjusted R² penalises extra predictors.

## Regression Types and Model Comparison
- Types include simple and multiple linear regression, polynomial regression, logistic regression for binary outcomes, and Poisson regression for counts.
- **Unusual observations:** outliers have large residuals, high-leverage points have extreme predictor values, and influential points change the fit (Cook's distance).
- **Corrective measures:** verify or correct the data, transform variables, add missing predictors, use robust regression, or fit a different model family.
- **Comparing models:** adjusted R², AIC and BIC, cross-validated error, residual standard error and the significance of added terms.

**Exam tip:** Leverage depends only on predictors; influence depends on both leverage and residual size.

## Case Studies and Applications
R is used across many fields, and the workflow is similar in each.
- **Finance:** credit scoring with logistic regression, risk models, portfolio and time-series analysis.
- **Healthcare:** diagnostic classification, survival analysis, clinical-trial statistics.
- **Social sciences:** survey and regression modelling, text analysis, demographic studies.
- The general workflow is: define the question, collect and clean data, explore, fit, validate, interpret, and report limitations.
- Guard against correlation-versus-causation claims, leakage between training and test data, and biased samples.

**Exam tip:** In a case-study question, state the problem type (regression or classification), the response, the predictors and the validation method.

## Quick self-check
1. Which function fits a linear model in R? — `lm()`.
2. What does a high-leverage point mean? — An observation with an extreme predictor value.
3. Which metric compares nested models while penalising complexity? — Adjusted R², AIC or BIC.
