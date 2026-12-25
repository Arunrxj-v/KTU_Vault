# F O U N D A T I O N S O F Machine Learning (CST312) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module studies the moment-generating function, the limit theorems that make large samples well behaved, and the sampling distributions derived from the normal - chi-square, t and F. It ends with the sample mean and sample variance, the first estimators of any statistics course.

## Moment-Generating Function
The moment-generating function (mgf) of X is MX(t) = E[e^(tX)], defined wherever the expectation exists.

- Derivatives at zero give moments: MX^(k)(0) = E[X^k].
- For independent X and Y: M(X+Y)(t) = MX(t) · MY(t) - mgfs turn sums into products.
- When it exists near 0, the mgf determines the distribution uniquely.
- Example: X ~ Exponential(λ) has M(t) = λ/(λ − t) for t < λ.

**Exam tip:** the normal mgf is exp(μt + σ²t²/2); recognising it identifies sums of normal variables.

## Limit Theorems
- **Law of Large Numbers (LLN):** for iid X1, ..., Xn with mean μ, the sample mean X̄n converges to μ - in probability (weak law) or almost surely (strong law). It justifies estimating a mean by averaging.
- **Convergence in distribution:** Xn → X if the cdfs converge at every continuity point of the limit cdf.
- **Central Limit Theorem (CLT):** for iid variables with mean μ and variance σ², (X̄n − μ)/(σ/√n) converges in distribution to Normal(0, 1). Averaging produces approximate normality regardless of the original shape.

**Exam tip:** the CLT is why X̄ is approximately Normal(μ, σ²/n) for large n - always state the standardisation explicitly.

## Distributions Derived from the Normal
- **Chi-square:** if Z1, ..., Zk are independent standard normals, then Σ Zi² ~ χ²k with k degrees of freedom; χ²k is the Gamma(k/2, 1/2) distribution.
- **t distribution:** T = Z / √(V/k), with Z standard normal and V ~ χ²k independent, follows Student's t with k degrees of freedom - heavier tails than the normal, approaching it as k grows.
- **F distribution:** F = (U/k1)/(V/k2) for independent chi-squares U ~ χ²k1 and V ~ χ²k2 is F(k1, k2).

## Sample Mean and Sample Variance
For iid X1, ..., Xn with mean μ and variance σ²:

- Sample mean X̄ = (1/n) Σ Xi, with E[X̄] = μ and Var(X̄) = σ²/n.
- Sample variance S² = (1/(n−1)) Σ (Xi − X̄)², with E[S²] = σ² - it is unbiased.
- For a normal sample, (n − 1)S²/σ² ~ χ²(n−1).
- The t-statistic (X̄ − μ)/(S/√n) ~ t(n−1), the basis of the one-sample t-test.

**Exam tip:** the divisor n − 1 in S² is what makes it unbiased - centring on X̄ costs one degree of freedom.

## Quick self-check
1. What does the CLT say about the sample mean? - For large n, X̄ is approximately Normal(μ, σ²/n), whatever the population shape.
2. If MX(t) = e^(3t + 2t²), what are μ and σ²? - μ = 3 and σ² = 4, matching exp(μt + σ²t²/2).
3. Why divide by n − 1 in the sample variance? - Centring on X̄ uses one degree of freedom, and n − 1 makes S² unbiased for σ².
