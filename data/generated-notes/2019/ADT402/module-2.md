# Business Analytics (ADT402) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the statistical foundation of business analytics: probability distributions, sampling, the normal, binomial and Poisson models, and measures of central tendency, symmetry and correlation. It then applies these ideas to time-series analysis and to forecasting for management decisions.

## Probability distributions and sampling
- A **random variable** maps outcomes to numbers; a **probability distribution** gives the probability of each value (discrete) or the density over values (continuous).
- A **sample** is a subset drawn from a population; the distribution of a statistic (mean, proportion) over repeated samples is its **sampling distribution**.
- **Central Limit Theorem:** for sufficiently large samples, the sampling distribution of the mean is approximately normal with mean `μ` and standard error `σ/√n`, regardless of the population shape.
- This underpins confidence intervals (`x̄ ± z·σ/√n`) and hypothesis tests.

## Standard statistical distributions
- **Binomial:** number of successes in `n` independent trials with success probability `p`:
  `P(X = k) = C(n,k) · p^k · (1-p)^(n-k)`, mean `np`, variance `np(1-p)`.
- **Poisson:** counts of rare events in a fixed interval with average rate `λ`:
  `P(X = k) = e^(-λ) · λ^k / k!`, mean = variance = `λ`.
- **Normal:** symmetric bell curve `N(μ, σ²)`; standardise with `z = (x - μ)/σ`. About 68% of values lie within `μ ± σ`, 95% within `μ ± 2σ`, 99.7% within `μ ± 3σ`.

**Exam tip:** Binomial needs fixed `n` and constant `p`; Poisson is the limiting case when `n` is large and `p` small (`λ = np`). State the assumptions to score full marks.

## Central tendency, symmetry and correlation
- **Mean** `x̄ = Σx/n` (uses all data, sensitive to outliers); **median** (middle value, robust); **mode** (most frequent).
- **Dispersion:** range, variance `s² = Σ(x - x̄)²/(n-1)`, standard deviation, coefficient of variation `CV = s/x̄`.
- **Symmetry (skewness):** mean = median = mode for a symmetric distribution; positively skewed has mean > median (tail to the right), negatively skewed the reverse. Kurtosis measures peakedness/tail weight.
- **Correlation:** Pearson's `r = cov(X,Y)/(σx·σy)`, ranging −1 to +1. Correlation measures linear association only - it does not prove causation.

## Time-series analysis
- A **time series** is data observed in chronological order.
- **Steps to analyse:** plot the series → identify components → clean/stationarise → select a model → estimate → validate residuals → forecast.
- **Importance:** demand planning, inventory, finance, budgeting, capacity planning.
- **Components:** trend (long-term T), seasonal (S, fixed period), cyclical (C, multi-year), irregular/random (I).
- **Models:** additive `Y = T + S + C + I` (constant seasonal amplitude) and multiplicative `Y = T × S × C × I` (amplitude proportional to level).
- **Techniques:** moving average, exponential smoothing, decomposition, ARIMA, regression.

## Forecasting
- **Forecasting for management decisions** supplies the expected future values needed for planning, budgeting and inventory decisions.
- **Data patterns** (level, trend, seasonality) determine the **choice of technique**: moving average for stable series, exponential smoothing for level/trend, Holt-Winters for seasonality, regression for cause-effect relationship.
- **Data collection and analysis:** consistent time buckets, enough history (at least two full seasonal cycles), and hold-out validation using MAD, MAPE or MSE.
- **Smoothing techniques:** moving average `F(t+1) = (Y_t + Y_(t-1) + ...)/n`; simple exponential smoothing `F(t+1) = α·Y_t + (1-α)·F_t`, with `0 < α < 1` controlling responsiveness.
- **Forecasting with regression:** fit `Y = a + bX` (or multiple regression) by least squares and use the equation to predict, keeping an eye on `R²` and residual diagnostics.

**Exam tip:** A higher `α` reacts faster to recent changes but is noisier; a lower `α` is smoother but lags. Justify your choice.

## Quick self-check
1. When does a binomial distribution approach a Poisson? — Large `n`, small `p`, with `λ = np`.
2. What does a positive skew imply about mean and median? — Mean is greater than median.
3. Give the additive time-series model. — Y = T + S + C + I.
