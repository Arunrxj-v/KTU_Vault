# Programming in R (AIT362) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers statistical analysis and the graphical presentation of results in R. It moves from summary statistics and hypothesis tests to probability distributions, base graphics, lattice graphics and ggplot2.

## Introduction to Data Analytics and Summary Statistics
Data analytics is the process of inspecting, summarising and modelling data to support conclusions. Descriptive statistics summarise the sample; inferential statistics generalise to a population.
- Central tendency: `mean()`, `median()`, `Mode()` from a table of counts.
- Dispersion: `sd()`, `var()`, `range()`, `IQR()`, `quantile()`.
- Shape and frequency: skewness and kurtosis packages, `table()`, `prop.table()`, `summary()`.
- Always pair a summary with a plot; the same mean can hide very different distributions.

**Exam tip:** The median is robust to outliers, the mean is not.

## Statistical Tests – Continuous and Discrete Data
A test compares an observed statistic with its sampling distribution under a null hypothesis; the p-value is the probability of a result at least as extreme when the null is true.
- **Continuous data:** one-sample and two-sample t-tests, paired t-test, ANOVA for several means, Wilcoxon tests when normality fails, and F-test or Levene test for variances. Check normality with a QQ plot or `shapiro.test()`.
- **Discrete data:** chi-square goodness of fit and independence, Fisher's exact test for small counts, binomial test and McNemar test for paired proportions.
- Test statistics: t = (x̄ - μ) / (s / √n) and χ² = Σ (O - E)² / E.
- Errors: type I (rejecting a true null) and type II (failing to reject a false null).

**Exam tip:** Choose the test from the data type, number of groups and independence, and state the assumptions.

## Probability Distributions and Common Arguments
R names distributions with a prefix: `d` density, `p` cumulative probability, `q` quantile, `r` random generation.
```r
dnorm(0); pnorm(1.96); qnorm(0.975); rnorm(10, mean = 50, sd = 5)
```
- The normal distribution is parameterised by `mean` and `sd`; z = (x - μ) / σ.
- About 68% of values lie within one standard deviation, 95% within two and 99.7% within three.
- Other distributions use their own arguments, e.g. `rbinom(n, size, prob)` and `rpois(n, lambda)`.

**Exam tip:** Match the prefix to the task: probability density, cumulative area, critical value, or simulation.

## R Graphics
Base graphics distinguish high-level plotting functions, which start a plot, from low-level functions, which add to it.
- High-level: `plot()`, `hist()`, `boxplot()`, `barplot()`, `pie()`, `matplot()`.
- Low-level: `points()`, `lines()`, `text()`, `legend()`, `abline()`, `segments()`.
- `par()` sets graphical parameters such as `mfrow` (grid of panels), `mar`, `cex`, `lwd`, `lty`, `pch` and `col`.
- Titles and labels come from `main`, `xlab` and `ylab`.

**Exam tip:** `par(mfrow = c(2, 2))` arranges four plots; reset with `par(mfrow = c(1, 1))`.

## Lattice Graphics
The lattice package produces multi-panel Trellis displays directly from formulas.
- Main functions: `xyplot()`, `bwplot()`, `histogram()`, `barchart()`, `dotplot()` and `levelplot()`.
- The conditioning formula `y ~ x | factor` draws one panel per level of the factor.
- `panel` functions customise what is drawn inside each panel.
- `auto.key`, `par.settings`, `main` and `xlab` customise appearance.

**Exam tip:** Lattice is formula-based and conditions on grouping variables; base graphics are procedural.

## ggplot2
ggplot2 implements the grammar of graphics: a plot is data plus aesthetic mappings plus geometric layers.
```r
ggplot(df, aes(x = age, y = income)) +
  geom_point() + facet_wrap(~ city) + labs(title = "Income by age")
```
- `aes()` maps variables to x, y, colour, shape and size; `geom_*()` chooses the layer (point, line, bar, boxplot, histogram).
- Facets (`facet_wrap`, `facet_grid`) split the plot by group; `scale_*()` controls axes and legends.
- The `+` operator adds layers, and themes control styling.

**Exam tip:** A quick histogram is `ggplot(df, aes(x = value)) + geom_histogram()`.

## Quick self-check
1. Which prefix gives a cumulative probability? — `p`, as in `pnorm()`.
2. Which graphical parameter creates a 2 x 2 panel layout? — `par(mfrow = c(2, 2))`.
3. What is the lattice conditioning operator? — `|`, as in `y ~ x | group`.
