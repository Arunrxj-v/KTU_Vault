# Pattern Recognition (EC467) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers methods that do not assume a parametric density: Parzen-window and k-nearest-neighbour density estimation, decision-tree classifiers for nominal data, and the perceptron as a linear discriminant algorithm.

## Parzen-Window Density Estimation
The Parzen-window method estimates a density by placing a kernel (window) of width h around every sample:
p̂(x) = (1/(n·h^d)) Σi φ((x−xi)/h).
The kernel φ is a valid density (Gaussian, uniform cube or window function), d is the dimension and h is the smoothing parameter. A small h gives a spiky, high-variance estimate; a large h over-smooths (high bias). The estimate converges to the true density as n → ∞ if h → 0 with n·h^d → ∞. It is simple and non-parametric but computationally heavy (all samples are kept) and suffers in high dimensions.

## K-Nearest-Neighbour Method
Instead of fixing the window width, fix the number of neighbours k: grow a region around x until it contains k training samples, then estimate
p̂(x) = k / (n·V),
where V is the volume of that region. For classification, assign x the majority class among its k nearest neighbours (a tie is resolved by a distance-weighted vote). k = 1 gives the nearest-neighbour rule. Occupancy and kNN rules both approach the Bayes error asymptotically as n → ∞ with k/√n → 0. Choose k odd to avoid ties; scale features because distances are sensitive to units. Advantages: no training, arbitrary decision boundaries. Drawbacks: storage and slow testing, sensitivity to k and irrelevant features.

## Decision Trees
Decision trees classify non-numeric or nominal data by recursively partitioning the attribute space. Each internal node tests an attribute, each branch an attribute value, and each leaf a class.
- **Construction:** top-down recursive splitting until a stopping criterion.
- **Splitting of nodes:** choose the attribute that best separates classes.
  - Information gain: IG = H(parent) − Σ (|child|/|parent|)·H(child), with entropy H = −Σ p log2 p.
  - Gain ratio normalises by split information; Gini index is an alternative.
- **Choosing attributes:** highest information gain/gain ratio.
- **Overfitting:** a large tree fits noise; symptoms are poor validation accuracy.
- **Pruning:** pre-pruning (stop early) or post-pruning (grow fully, then remove weak subtrees) improves generalisation. ID3, C4.5 and CART are classic algorithms.

## Perceptron
The perceptron is the simplest linear classifier: y = sign(wᵀx + b). Training uses the perceptron rule: for each misclassified sample, w ← w + η·y·x (and b ← b + η·y). If classes are linearly separable, it converges in a finite number of steps (Novikoff bound); otherwise it oscillates. It cannot solve XOR - a limitation overcome by multilayer networks. **Exam tip:** compute information gain for a small table; show that XOR is not linearly separable.

## Quick self-check
1. What does the Parzen window width h control? - The smoothness/bias-variance trade-off of the density estimate.
2. What is the kNN class decision rule? - Majority class among the k nearest training samples.
3. Why can't a perceptron learn XOR? - XOR is not linearly separable.
