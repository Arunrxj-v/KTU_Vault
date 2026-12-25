# Linear Algebra For Communication (HNECT409) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Receivers must estimate unknown parameters from noisy measurements, which is usually an overdetermined linear problem. This module develops least squares, its geometry and its statistical properties.

## Overdetermined Systems and Normal Equations
When A x is approximately b has more equations than unknowns, generally no exact solution exists.
- The least-squares solution minimises ||A x - b||^2.
- Setting the gradient to zero gives the normal equations A^H A x = A^H b.
- With full column rank, the solution is x_hat = (A^H A)^-1 A^H b.
- Geometrically, A x_hat is the orthogonal projection of b onto the column space.
**Exam tip:** Derive the normal equations by expanding the squared norm rather than quoting them.

## QR and the Pseudoinverse
Forming A^H A squares the condition number, so better factorisations are preferred.
- With A = QR (Q orthonormal, R upper triangular), solve R x = Q^H b.
- The Moore-Penrose pseudoinverse A+ = V Sigma+ U^H handles rank-deficient problems.
- Truncated SVD regularises ill-posed estimation by discarding tiny singular values.
- The condition number of R equals that of A, whereas the normal equations see its square.
**Exam tip:** If asked why QR is preferred, mention the squared condition number of A^H A.

## Estimation with Noise
If b = A x + w with zero-mean noise w of covariance C_w, the Gauss-Markov best linear unbiased estimator is x_hat = (A^H C_w^-1 A)^-1 A^H C_w^-1 b.
- For white noise this reduces to ordinary least squares.
- The estimator covariance is (A^H C_w^-1 A)^-1; its trace gives the total error variance.
- Weighting by inverse noise covariance is whitening followed by least squares.
- Bias is zero when the noise is zero-mean; accuracy improves with more or better-conditioned measurements.
**Exam tip:** Distinguish bias from variance; least squares is unbiased only under the stated noise model.

## Wiener Filtering and Regularisation
When the prior distribution of x is known, Bayesian estimation outperforms plain least squares.
- The linear minimum mean square error estimator is C_x A^H (A C_x A^H + C_w)^-1 b.
- Ridge regression adds lambda ||x||^2 to the cost, giving (A^H A + lambda I)^-1 A^H b.
- The MAP estimator with a Gaussian prior is exactly the ridge solution.
- Choosing lambda trades bias for variance: the bias-variance trade-off.
**Exam tip:** Choose lambda by a validation criterion and mention the trade-off explicitly.

## Quick self-check
1. **Write the normal equations.** A^H A x = A^H b.
2. **Why does the normal-equation approach lose numerical accuracy?** It squares the condition number.
3. **What does ridge regularisation add?** A penalty lambda ||x||^2 that trades bias for variance.
