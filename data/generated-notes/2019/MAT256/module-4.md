# Probability And Statistical Modelling (MAT256) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Correlation and regression describe how two (or more) variables move together and allow prediction. This module covers scatter plots, the correlation coefficient and its properties, simple linear regression with residuals, and the basics of multiple regression and model assessment.

## Correlation

For paired data (x_i, y_i):

r = Σ(x_i − x̄)(y_i − ȳ) / √[Σ(x_i − x̄)² Σ(y_i − ȳ)²]

Key properties:
- −1 ≤ r ≤ 1; r = ±1 means an exact linear relation.
- r has the same sign as the slope of the regression line.
- r is symmetric in x and y and is unaffected by changes of scale or origin.
- r measures only linear association - a strong curved relation can give r near 0.
- Correlation does not imply causation.

**Past KTU question:** Write any three properties of the correlation coefficient.

**Past KTU question:** X = current density (µA/cm²) and Y = rate of deposition (µm/min). Calculate the coefficient of correlation.

## Simple linear regression

Fit the line ŷ = b0 + b1x by least squares, minimizing Σ(y_i − ŷ_i)²:

b1 = Sxy/Sxx = Σ(x_i − x̄)(y_i − ȳ)/Σ(x_i − x̄)²,  b0 = ȳ − b1x̄.

- The regression line always passes through (x̄, ȳ).
- Slope interpretation: the expected change in y per unit increase in x.
- r² = proportion of the variance in y explained by the linear model.
- The regression line of y on x differs from that of x on y; they intersect at the means.

**Past KTU question:** Calculate the regression coefficient and obtain the line of regression for the given data.

**Past KTU question:** For BOD loading x (kg/ha/day) and BOD removed y (kg/ha/day), obtain the least-squares line and interpret it.

**Past KTU question:** In the data X = current density, Y = rate of deposition, fit the simple linear regression and examine the residuals.

## Residuals and model checking

Residual e_i = y_i − ŷ_i. They should look like random noise with mean 0 and constant variance.

- **Residual plots** versus fitted values reveal curvature (model misfit) and fanning (heteroscedasticity).
- Outliers have large standardized residuals.
- The standard error of estimate is s = √(Σe_i²/(n−2)).
- Inference on the slope: b1 ± t_{α/2,n−2}·s/√Sxx; testing b1 = 0 is equivalent to testing r = 0.

**Past KTU question:** For the five given x values and y values, compute the simple linear regression and the five residuals.

## Multiple regression and applications

With several predictors, y = Xβ + ε and the least-squares solution is β̂ = (X^T X)^{-1} X^T y (or numerically via QR/SVD). Concepts: adjusted R², multicollinearity, and prediction intervals.

Applications in engineering and data science: demand forecasting, process yield, material strength versus mix, and feature importance in machine learning.

**Exam tip:** For any regression question, show the table of x, y, xy, x², y², the sums, and then substitute - examiners give method marks even if arithmetic slips.

## Quick self-check

1. What range can r take and what does r = 0 mean? - −1 to 1; no linear association.
2. Give the least-squares slope formula. - b1 = Sxy/Sxx.
3. Why inspect residuals? - To check linearity, constant variance and outliers.

