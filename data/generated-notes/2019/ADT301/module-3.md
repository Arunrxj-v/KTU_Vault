# Foundations Of Data Science (ADT301) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Supervised learning builds a model from labelled examples to predict a target for new data. This module distinguishes classification from regression and surveys the core algorithms: k-NN, decision trees, Naive Bayes, SVM, neural networks and case-based reasoning.

## Classification vs regression

Both are supervised tasks, differing in the target:

- **Classification** predicts a discrete label: spam/not spam, disease/no disease, digit class. Metrics: accuracy, precision, recall, F1.
- **Regression** predicts a continuous value: house price, temperature, demand. Metrics: MSE, RMSE, MAE, $R^2$.

Logistic regression is a classifier despite its name because its output is a class probability.

**Past KTU question:** Differentiate between classification and regression. Is regression a supervised learning technique? Justify.

## K-nearest neighbours and lazy learning

K-NN stores the training set and, at prediction time, finds the $k$ closest examples by a distance measure (Euclidean: $\sqrt{\sum (x_i - y_i)^2}$), then votes (classification) or averages (regression).

- **Lazy learning:** no model is built during training; all computation happens at query time. It adapts instantly to new data but prediction is slow on large sets.
- Choice of $k$: small $k$ is sensitive to noise; large $k$ smooths boundaries.
- Feature scaling is essential.

**Past KTU question:** Define lazy learning and explain how K-NN works as a lazy learner.

## Decision tree induction

A decision tree splits data recursively on attributes that best separate classes. The process:

1. Select the best attribute by a splitting criterion.
2. Create a branch for each value (or a binary threshold for numeric attributes).
3. Partition the data and recurse on each subset.
4. Stop when a node is pure, depth limits are reached, or too few samples remain.
5. Prune to reduce overfitting.

**Criteria:** information gain (entropy reduction), gain ratio, or Gini index. Entropy $H(S) = -\sum p_i \log_2 p_i$; information gain $= H(S) - \sum \frac{|S_v|}{|S|}H(S_v)$. Trees are interpretable and handle mixed data, but are unstable and prone to overfitting.

**Past KTU question:** Describe the process of decision tree induction, including the criteria used for splitting nodes.

## Naive Bayes classification

Naive Bayes applies Bayes' theorem assuming conditional independence of features:

$$P(C \mid x) \propto P(C)\prod_i P(x_i \mid C)$$

**Tiny example:** classify a fruit as apple or orange using colour and shape. Training data give priors (6 apples, 4 oranges) and likelihoods (e.g. apples red 5/6). For a red round object: score(apple) ∝ 0.6 × (5/6) × (4/6); score(orange) ∝ 0.4 × (1/4) × (3/4); choose the larger. Laplace smoothing handles zero counts. It is fast, works well on text, but the independence assumption is often false.

## Support vector machines

An SVM finds the hyperplane $w \cdot x + b = 0$ that maximises the margin between classes. The nearest points determine it - these are the **support vectors**, satisfying $y_i(w \cdot x_i + b) = 1$. Training minimises $\frac{1}{2}\|w\|^2$ subject to $y_i(w \cdot x_i + b) \ge 1$ (soft margin adds slack for noise). Kernels (polynomial, RBF) map data into higher dimensions for non-linear separation.

**Advantages:** effective in high dimensions, strong margin-based generalisation. **Limitation:** costly on large datasets, sensitive to kernel and parameter choice, and less interpretable.

**Past KTU question:** What is an SVM and how does it find the optimal hyperplane? Discuss one advantage and one limitation and describe support vectors.

## Multilayer feed-forward neural networks

A multilayer feed-forward network has an input layer, hidden layers and an output layer, each fully connected with non-linear activations (ReLU, sigmoid). For classification, the output layer uses softmax to produce class probabilities, and training minimises cross-entropy by back-propagation and gradient descent. Such networks learn non-linear decision boundaries and scale well with data, though they need substantial data and tuning and are hard to interpret.

**Past KTU question:** Describe a multilayer feed-forward neural network and its role in classification tasks.

## Case-based reasoning

Case-based reasoning (CBR) solves new problems by reusing past cases: *retrieve* the most similar cases, *reuse* their solutions, *revise* the proposed solution, and *retain* the new case in the library. It is useful when knowledge is experiential rather than rule-based - medical diagnosis, legal reasoning, help-desk support and design.

**Past KTU question:** What is case-based reasoning? Explain how it works and a scenario in which it is useful.

## Quick self-check

1. **Why is k-NN called lazy?** It does no training work and computes at prediction time.
2. **Which attribute does a decision tree split on?** The one giving the highest information gain (or lowest Gini).
3. **What are support vectors?** The training points closest to the margin that define the separating hyperplane.
