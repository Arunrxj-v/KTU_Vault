# Pattern Recognition (EC467) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers neural network classifiers (multilayer perceptrons and backpropagation), classifier ensembles (bagging and boosting/AdaBoost), and unsupervised learning through clustering (k-means, hierarchical methods and cluster validation).

## Artificial Neural Networks and Multilayer Perceptrons
An artificial neuron computes a weighted sum followed by an activation: y = f(Σ wi xi + b). Common activations are sigmoid, tanh, ReLU and softmax. A single layer is a linear boundary; a **multilayer perceptron (MLP)** with at least one hidden layer can approximate arbitrary continuous functions (universal approximation) and form non-linear decision regions.

## Learning by Gradient Descent and Backpropagation
Training minimises a loss E (e.g. mean squared error or cross-entropy) by gradient descent:
- The error at the output is δ = ∂E/∂net.
- **Backpropagation:** propagate δ backwards, δj = f'(netj)·Σk wkj δk, then update wji ← wji + η·δj·yi.
- Use mini-batches, learning rate schedules and regularisation (weight decay, early stopping, dropout).
Backpropagation is efficient but may get stuck in local minima or suffer vanishing gradients; careful initialisation and activation choice help.

## Classifier Ensembles
- **Bagging (bootstrap aggregating):** train the same classifier on many bootstrap samples and vote/average; it reduces variance and is robust to overfitting. Random forests add random feature subsets.
- **Boosting/AdaBoost:** train weak learners sequentially, reweighting misclassified samples; the final classifier is a weighted vote. It reduces bias and typically achieves low error, but is sensitive to label noise. The AdaBoost weight update is αt = ½ln((1−εt)/εt) with sample weight update wi ← wi·exp(−αt yi ht(xi)).

## Unsupervised Learning and Clustering
Clustering groups samples by similarity without labels.
- **K-means:** initialise k centroids; assign each point to the nearest centroid; recompute centroids; repeat until stable. It minimises within-cluster sum of squares, converges to a local optimum, and needs k chosen in advance (elbow method, silhouette). Sensitive to initialisation - k-means++ helps.
- **Hierarchical clustering:** agglomerative (merge the closest clusters, bottom-up) or divisive (top-down). Linkage options are single, complete, average and Ward; the result is a dendrogram whose cut gives clusters.
- **Cluster validation:** internal indices (silhouette, Davies-Bouldin, within/between-cluster distances), external indices (purity, Rand index, adjusted Rand) and stability checks assess whether the clustering is meaningful. **Exam tip:** trace k-means for two iterations on a small point set.

## Quick self-check
1. What is the role of the hidden layer in an MLP? - It transforms inputs into a feature space where classes become separable, enabling non-linear boundaries.
2. How does bagging reduce error? - By averaging many high-variance models, reducing variance.
3. How do you choose k in k-means? - Try several k and compare inertia with the elbow method or silhouette score.
