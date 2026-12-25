# F O U N D A T I O N S O F Machine Learning (CST312) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from single variables to joint behaviour: transforming one variable, describing pairs of variables, and summarising distributions with expected values, variance, covariance and conditional expectation. These are the tools behind estimators, correlation analysis and probabilistic models.

## Functions of a Random Variable
If Y = g(X) and g is monotonic, the distribution of Y follows from a change of variables.

- Discrete case: pY(y) = Σ pX(x) over all x with g(x) = y.
- Continuous case: fY(y) = fX(g⁻¹(y)) · |d/dy g⁻¹(y)|.
- If X is Uniform(0,1), then F⁻¹(X) has distribution F - the basis of inverse-transform sampling.

Tiny example: X ~ Uniform(0,1) and Y = 2X gives fY(y) = 1/2 on (0, 2).

## Joint Distributions
The joint distribution of (X, Y) is given by a joint pmf p(x, y) or pdf f(x, y); marginals are obtained by summing or integrating out the other variable.

- Marginal: fX(x) = ∫ f(x, y) dy.
- X and Y are independent iff f(x, y) = fX(x) fY(y).
- Conditional distribution: f(y|x) = f(x, y) / fX(x).
- Functions of jointly distributed variables (for example Z = X + Y) are handled by convolution or the Jacobian change-of-variables formula: f(U,V)(u,v) = f(X,Y)(x(u,v), y(u,v)) · |det J|.

**Exam tip:** independence is a statement about the joint distribution factorising - not about the shapes of the marginals.

## Expected Values
For a random variable X: E[X] = Σ x p(x) (discrete) or ∫ x f(x) dx (continuous).

- Expectation of a function: E[g(X)] = Σ g(x) p(x) or ∫ g(x) f(x) dx.
- Linearity: E[aX + bY + c] = aE[X] + bE[Y] + c, always - no independence needed.
- E[XY] = E[X] E[Y] when X and Y are independent.
- Variance: Var(X) = E[X²] − (E[X])², with standard deviation σ = √Var(X); Var(aX + b) = a² Var(X).
- Covariance: Cov(X, Y) = E[XY] − E[X]E[Y]; correlation ρ = Cov(X, Y)/(σX σY) lies in [−1, 1].
- Var(X + Y) = Var(X) + Var(Y) + 2 Cov(X, Y).
- Conditional expectation E[X|Y] is itself a random variable in Y; E[X|Y = y] = ∫ x f(x|y) dx, and the tower rule gives E[E[X|Y]] = E[X].
- Law of total variance: Var(X) = E[Var(X|Y)] + Var(E[X|Y]).

Tiny example: for X ~ Bernoulli(p), E[X] = 1·p + 0·(1 − p) = p.

## Quick self-check
1. E[X] = 2 and E[X²] = 13: what is Var(X)? - 13 − 4 = 9.
2. What is Cov(X, Y) if X and Y are independent? - 0; independence implies uncorrelated, but the converse is false.
3. What does the tower rule state? - E[E[X|Y]] = E[X].
