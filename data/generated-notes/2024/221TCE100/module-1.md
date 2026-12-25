# Probability And Statistics (221TCE100) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
How to summarise data with numbers and graphs before modelling it probabilistically. These descriptive tools are the first step of every statistical analysis and are examined directly as well as used later.
## Measures of central tendency
- **Mean:** xbar = (1/n) sum x_i. For grouped data use class marks weighted by frequency.
- **Median:** the middle value when data is ordered; robust to outliers and skew.
- **Mode:** the most frequent value; useful for categorical data.
In right-skewed data the mean is pulled toward the tail (mean > median); the median is preferred when data is skewed or has outliers.
## Measures of dispersion
Range, interquartile range (Q3 - Q1), variance s^2 = sum (x_i - xbar)^2 / (n - 1), standard deviation s, and coefficient of variation CV = s / xbar, which allows comparison across different units or scales.
- Chebyshev's inequality: at least 1 - 1/k^2 of observations lie within k standard deviations of the mean.
- Empirical rule for roughly normal data: about 68%, 95% and 99.7% within 1, 2 and 3 sd.
**Exam tip:** Distinguish population parameters (mu, sigma) from sample statistics (xbar, s), and know why n - 1 is used: it makes the sample variance unbiased.
## Graphical summaries
Histogram for distribution shape, box plot for the five-number summary (min, Q1, median, Q3, max), stem-and-leaf for small data sets, Q-Q plot to check normality, and scatter plot for association between two variables. The 1.5 x IQR rule flags potential outliers.
## Shape and association
Skewness measures asymmetry and kurtosis measures tail weight. The Pearson correlation coefficient r measures the strength of linear association only; it says nothing about causation and can be near zero even for a strong curved relationship.
## Robust statistics
When outliers are genuine but unrepresentative, use the median, the interquartile range, the median absolute deviation (MAD = median |x - median|) or a trimmed mean that discards a fixed percentage from each tail. These summaries have a high breakdown point, unlike the mean and standard deviation, which are sensitive to a single extreme value. Winsorizing clips extremes instead of removing them. Report both robust and classical summaries when data quality is doubtful.

## Quick self-check
1. When is the median preferred over the mean? - For skewed data or data with outliers.
2. What does the coefficient of variation let you compare? - Variability of data sets with different units or very different means.
3. What does a Q-Q plot show? - Whether sample quantiles follow a theoretical distribution, commonly the normal.
