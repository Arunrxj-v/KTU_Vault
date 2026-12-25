# Probability And Statistical Modelling (MAT256) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Hypothesis testing decides whether data provide enough evidence against a claim. This module covers the logic of tests and error types, the standard z, t, proportion and chi-square tests, and the analysis of variance (ANOVA) for comparing several groups.

## Framework and errors

- **Null hypothesis H0:** the status quo (e.g. μ = 1300).
- **Alternative H1:** one-sided (>) or (<) or two-sided (≠).
- **Test statistic:** standardized quantity such as z = (X̄ − μ0)/(σ/√n), t = (X̄ − μ0)/(s/√n), or z = (p̂ − p0)/√(p0(1−p0)/n).
- **Critical region:** values of the statistic for which H0 is rejected; its boundary is the critical value at significance level α.
- **Type I error:** reject H0 when it is true (probability α). **Type II error:** fail to reject H0 when it is false (probability β). **Power** = 1 − β.
- **p-value:** probability, under H0, of a statistic at least as extreme as observed; reject if p ≤ α.

**Past KTU question:** Define Type I error, Type II error and critical region.

**Past KTU question:** Test at the 5 % level of significance.

## Tests for one mean

Use z when σ is known and n is large, t when σ is unknown (df = n − 1).

Procedure: state H0/H1, choose α, compute the statistic, compare with the critical value (or compute the p-value), conclude in context.

**Past KTU question:** The average life of 26 electric bulbs was 1200 hours with a standard deviation of 150 hours. Test whether these bulbs could be considered a random sample from a normal population with mean 1300 hours. (t = (1200−1300)/(150/√26) ≈ −3.40; with 25 df this is significant at 5 %, so reject H0.)

**Past KTU question:** The mean of a production process is known to be 50 with a given standard deviation. After a change, a sample gives a new mean. At the 5 % level, what decision should the manager take? (Compare z with ±1.96.)

## Tests for two means and proportions

- Two-sample z/t: (X̄1 − X̄2) / √(s1²/n1 + s2²/n2).
- One-proportion z-test: z = (p̂ − p0)/√(p0(1−p0)/n); two-proportion version pools p̂.
- **Chi-square goodness of fit:** χ² = Σ(O − E)²/E; tests whether data follow a proposed distribution.
- **Chi-square test of independence:** contingency tables with expected count E = (row total × column total)/n.

**Past KTU question:** A survey found 1705 boys and the rest girls. Do these figures confirm the hypothesis that the sex ratio is 50:50? (Compare the observed split with n/2 and apply a one-proportion chi-square/z test.)

**Past KTU question:** If 6 out of 18 new buildings violate the building code, find the probability that at least a given number of 4 randomly chosen buildings violate it. (Hypergeometric/binomial sampling.)

**Past KTU question:** Two machines produce averages of 200 and 250 articles per day with standard deviations 20 and 15 over 25 days of production. Test whether their outputs differ. (Two-sample z-test; compute z and compare with 1.96.)

## ANOVA

One-way ANOVA compares k group means:

- H0: μ1 = μ2 = ... = μk.
- Between-group sum of squares SSB = Σ n_j(X̄_j − X̄)²; within-group SSW = ΣΣ(X_ij − X̄_j)².
- Mean squares MSB = SSB/(k−1), MSW = SSW/(N−k); F = MSB/MSW with (k−1, N−k) df.
- Large F (beyond the critical value) means at least one mean differs; a post-hoc comparison (e.g. least significant difference) identifies which.

**Past KTU question:** Three crop varieties A, B, C are treated in a randomised block design with four replications and given yields. Test whether the varieties differ, and whether A differs significantly from B. (Build the ANOVA table, compare F with the critical value, then use LSD = t·√(2MSE/r).)

## Quick self-check

1. Define Type I error. - Rejecting H0 when it is true.
2. When is the t-test used instead of the z-test? - When the population SD is unknown and the sample is small.
3. What does a large F statistic indicate in ANOVA? - That at least one group mean differs.

