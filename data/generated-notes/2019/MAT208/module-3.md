# Probability (MAT208) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Real problems usually involve several random quantities at once - strength and load, rainfall and runoff, two dimensions of a measurement. This module treats joint distributions, marginal and conditional distributions, independence, covariance and correlation, and functions of random variables.

## Joint distributions

For two random variables X and Y:

- **Discrete:** joint pmf p(x, y) = P(X = x, Y = y), with ΣΣ p(x, y) = 1.
- **Continuous:** joint pdf f(x, y) with ∫∫ f(x, y) dx dy = 1 and P((X,Y) ∈ A) = ∬_A f(x,y)dxdy.
- The joint CDF is F(x, y) = P(X ≤ x, Y ≤ y).
- A pair (X, Y) can be visualised as a scatter over the plane; the density is the "height" surface.

**Exam tip:** To find an unknown constant in a joint pdf, integrate over the full region and set the result to 1.

## Marginal and conditional distributions

- **Marginals:** p_X(x) = Σ_y p(x,y), or f_X(x) = ∫ f(x,y)dy (and symmetrically for Y).
- **Conditional:** f_{X|Y}(x|y) = f(x,y)/f_Y(y), defined where f_Y(y) > 0.
- Conditional expectation E[X|Y=y] is a function of y - the basis of regression and prediction.
- Bayes' rule extends to densities: f_{X|Y}(x|y) = f_{Y|X}(y|x)f_X(x)/f_Y(y).

**Exam tip:** A standard question gives a joint density and asks for marginals, then conditionals, then independence - work them in that order.

## Independence, covariance and correlation

- X and Y are **independent** iff f(x,y) = f_X(x)f_Y(y) for all x, y (equivalently, the support is a product set and the density factorizes).
- Cov(X, Y) = E[XY] - E[X]E[Y] = E[(X-μ_X)(Y-μ_Y)].
- Var(X ± Y) = Var(X) + Var(Y) ± 2Cov(X, Y).
- Correlation coefficient: ρ = Cov(X,Y)/(σ_X σ_Y), with -1 ≤ ρ ≤ 1.
- ρ = 0 means uncorrelated; independence implies uncorrelated, but the converse is not generally true.
- Positive ρ suggests a linear increasing relation; ρ measures only linear association.

**Exam tip:** Compute E[X], E[Y], E[XY] and the variances from the joint table or density, then substitute into ρ - show each step.

## Functions of random variables

- If Y = g(X) and g is monotone, the density transforms as f_Y(y) = f_X(x)|dx/dy| with x = g^{-1}(y).
- For non-monotone g, sum contributions from each branch.
- For several variables, use the Jacobian of the transformation: f_{U,V}(u,v) = f_{X,Y}(x(u,v), y(u,v))|J|.
- Common results: sums of independent normals are normal; sums of independent Poissons are Poisson; the ratio of two normals can be heavy-tailed.
- **Convolution:** f_{X+Y}(z) = ∫ f_X(x)f_Y(z-x)dx for independent X, Y.

**Exam tip:** Remember the absolute value of the Jacobian determinant - a frequent lost mark.

## Quick self-check

1. How do you get the marginal of X from a joint density? - Integrate out y: f_X(x) = ∫f(x,y)dy.
2. Does zero correlation imply independence? - No, only absence of linear association.
3. State the density transformation for Y = g(X), g monotone. - f_Y(y) = f_X(g^{-1}(y))·|d/dy g^{-1}(y)|.
