# INTRODUCTION TO DATA SCIENCE (PBADT304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the mathematical and statistical foundations of data science: matrix representations and decompositions (SVD, PCA), descriptive statistics, probability, inference, modelling and hypothesis testing.

## Matrices to represent relations between data and linear algebraic operations
**Definition:** A matrix is a rectangular array of numbers. Rows usually represent samples and columns features, so each entry encodes a value or a relation between them.
- Basic operations: addition, scalar multiplication, matrix multiplication, transpose, inverse, rank, dot product and norms.
- Example: two records with three features form a 2×3 matrix A = [[1, 2, 3], [4, 5, 6]].
- Matrix product: (AB)ij = Σk Aik·Bkj.
**Exam tip:** state dimensions before multiplying - an m×n matrix times an n×p matrix gives m×p.

## Approximate representation by decompositions: SVD and PCA
**SVD:** any m×n matrix A can be written as A = UΣVᵀ, with U and V orthogonal and Σ diagonal, holding singular values in descending order. Keeping the top-k singular values gives the best rank-k approximation, useful for compression and noise removal.
**PCA:** finds orthogonal directions of maximum variance.
1. Centre the data by subtracting the mean.
2. Compute the covariance matrix.
3. Find its eigenvalues and eigenvectors.
4. Project the data onto the top-k components.
Explained variance ratio = λi / Σλ. **Exam tip:** PCA on centred data is equivalent to SVD of the data matrix; PCA is unsupervised dimensionality reduction, not classification.

## Descriptive statistics: distributions and probability
- Central tendency: mean, median, mode.
- Spread: variance, standard deviation, range, interquartile range.
- Probability basics: 0 ≤ P(A) ≤ 1; P(A∪B) = P(A) + P(B) − P(A∩B); conditional probability P(A|B) = P(A∩B)/P(B).
- A distribution describes how values are spread; visualise it with a histogram.

## Statistical inference: populations and samples
**Definition:** Inference uses a sample to draw conclusions about a population.
- The population is every unit of interest; the sample is the observed subset.
- A statistic (e.g., sample mean x̄) estimates a parameter (e.g., population mean μ).
- Sampling methods: simple random, stratified, systematic.
- Standard error SE = s/√n; the central limit theorem makes x̄ approximately normal for large n.
- Confidence interval: x̄ ± z·SE (95% uses z ≈ 1.96).
**Exam tip:** a parameter is fixed but unknown; a statistic is computed from the sample and varies between samples.

## Statistical modeling
**Definition:** A statistical model expresses data as a function of parameters plus random error, e.g., y = f(x; θ) + ε.
- Goals: explanation, prediction, or both.
- Model choice balances bias and variance.

## Probability distributions
- Discrete: Bernoulli(p), Binomial(n, p), Poisson(λ).
- Continuous: Uniform(a, b), Normal(μ, σ²), Exponential(λ).
- Discrete distributions use a PMF; continuous ones a PDF.
- Each is summarised by expectation and variance; the normal is symmetric and bell-shaped, and many statistics approach it by the central limit theorem.

## Fitting a model
**Definition:** Fitting estimates parameters so that the model matches the observed data.
- Least squares minimises Σ(yi − ŷi)²; maximum likelihood maximises P(data | θ).
- For simple linear regression, β1 = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)² and β0 = ȳ − β1·x̄.
- Evaluate on training and held-out test data to detect overfitting.

## Hypothesis testing
**Definition:** A procedure for deciding whether evidence supports a claim about a population.
1. State H0 (null) and H1 (alternative).
2. Choose the significance level α.
3. Compute a test statistic, e.g., t = (x̄ − μ0)/(s/√n).
4. Compare with a critical value or p-value.
Reject H0 when p-value < α.
- Type I error: rejecting a true H0 (rate α); Type II error: not rejecting a false H0.
**Exam tip:** the p-value is P(data at least this extreme | H0), not P(H0 is true).

## Quick self-check
1. Which decomposition writes A = UΣVᵀ? - The singular value decomposition (SVD).
2. What does a 95% confidence interval mean? - Repeated sampling would capture the true parameter about 95% of the time.
3. When is H0 rejected? - When the p-value is less than the chosen α.
