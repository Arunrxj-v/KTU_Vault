# Probability And Statistics (221TCE100) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
Modelling relationships between variables with regression, then applying statistics to reliability, quality control and simulation.
## Simple linear regression
Model Y = beta0 + beta1 X + error. Least squares minimises the sum of squared residuals, giving b1 = Sxy / Sxx and b0 = ybar - b1 xbar. Residuals are e_i = y_i - yhat_i, and R^2 = 1 - SSE/SST is the fraction of variation explained. Inference on the slope uses t = b1 / SE(b1).
## Correlation and multiple regression
The correlation coefficient is r = Sxy / sqrt(Sxx Syy) with -1 <= r <= 1; in simple regression r^2 = R^2. Multiple regression in matrix form is Y = X beta + error with least-squares estimate beta_hat = (X'X)^(-1) X'Y.
Practical concerns: multicollinearity, adjusted R^2, the overall F-test, and residual diagnostics (non-constant variance, non-normality, outliers, leverage and influence).
**Exam tip:** Correlation does not imply causation. A strong r may be produced by a lurking variable, so interpret regression as prediction, not proof of mechanism.
## Reliability and quality control
- Reliability R(t) = P(T > t) = 1 - F(t); hazard rate h(t) = f(t) / R(t); the bathtub curve combines infant mortality, random failures and wear-out.
- The Weibull distribution is widely used for life data; shape < 1 means decreasing hazard, shape = 1 constant, shape > 1 increasing.
- Control charts (Xbar-R) separate common and special cause variation; process capability Cp = (USL - LSL) / (6 sigma).
- Monte Carlo simulation propagates uncertainty by repeatedly sampling inputs.
## ANOVA and categorical factors
One-way ANOVA tests equality of k means with F = MS_between / MS_within. Two-way ANOVA tests main effects and interaction. Dummy variables let categorical predictors enter regression.
## Logistic regression
For a binary response, logistic regression models log(p/(1-p)) = beta0 + beta1 x, so predictions stay in (0, 1) via p = 1/(1 + exp(-(beta0 + beta1 x))). Coefficients are estimated by maximum likelihood (no closed form; use Newton-Raphson or gradient descent), and exp(beta1) is an odds ratio. Multi-class extensions use multinomial or one-vs-rest logistic regression. Evaluate with deviance, AIC, calibration and classification metrics rather than R^2.

## Quick self-check
1. What does R^2 = 0.81 mean? - 81% of the variation in the response is explained by the fitted model.
2. What is a least-squares estimate? - The coefficient values minimising the sum of squared residuals.
3. What does Weibull shape below 1 indicate? - A decreasing hazard rate, typical of infant mortality.
