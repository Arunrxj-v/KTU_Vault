# Foundations Of Data Science (ADT301) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Unsupervised learning finds structure without labels, and association rule mining finds co-occurrence patterns in transactional data. This module covers distance-based clustering, DBSCAN, and support/confidence in the Apriori framework with a worked example.

## Clustering and distance measures

Clustering groups similar objects so that within-group similarity is high and between-group similarity is low.

- **Euclidean distance:** $\sqrt{\sum_i (x_i - y_i)^2}$ - straight-line distance, common for numeric data.
- **Manhattan distance:** $\sum_i |x_i - y_i|$ - robust to outliers, grid-like paths.
- **Cosine similarity:** $\frac{x \cdot y}{\|x\|\|y\|}$ - angle-based, used for text.
- **Jaccard:** intersection over union for binary sets.

**Example:** points A(1,2), B(4,6): Euclidean $=\sqrt{9+16}=5$; Manhattan $=3+4=7$. Scaling matters: an income in thousands dominates a height in metres, so normalise first.

**Past KTU questions:** Describe how distance measures are used in clustering algorithms with an example; discuss at least two common distance measures.

## Common clustering methods

- **K-means:** choose $k$ centroids, assign points to the nearest, recompute centroids, repeat until stable. Fast but needs $k$ and assumes convex clusters.
- **Hierarchical:** agglomerative (merge) or divisive (split) builds a dendrogram; no fixed $k$ needed but costs $O(n^2)$.
- **DBSCAN:** density-based, with eps and minPts parameters. It finds core points (≥ minPts neighbours within eps), expands clusters from them, labels sparse points as noise, and can find arbitrary shapes without specifying $k$. **Advantages:** robust to outliers, arbitrary shapes. **Limitation:** sensitive to eps and struggles with varying density.

**Past KTU questions:** What is DBSCAN? Explain how it identifies clusters based on density and discuss its advantages. List clustering methods.

## Association rule mining

Association rules express "if X then Y": $X \Rightarrow Y$, with metrics:

- **Support:** fraction of transactions containing $X \cup Y$ - how common the pattern is: $\text{supp}(X \Rightarrow Y) = \frac{|\{t: X \cup Y \subseteq t\}|}{|T|}$.
- **Confidence:** how reliably Y follows X: $\frac{\text{supp}(X \cup Y)}{\text{supp}(X)}$.
- **Lift:** confidence divided by support of Y; > 1 means positive association.

Support measures *importance*; confidence measures *certainty*. A rule with high confidence but low support may be a coincidence.

**Apriori:** any subset of a frequent itemset is frequent. Iteratively generate candidate itemsets of size k, count support, prune below minimum support, repeat until no candidates. Then generate rules from frequent itemsets and keep those above minimum confidence.

**Worked example:** transactions: {Milk, Bread, Butter} repeated in 5 of 10 baskets, with Milk in 8 baskets and Bread in 6. Then supp(Milk ⇒ Bread) = 0.5, confidence = 5/8 = 62.5%, lift = 0.625/0.6 ≈ 1.04 - a weak positive association. With minimum support 30% and confidence 60%, the rule is strong enough to keep.

**Past KTU questions:** Differentiate between support and confidence in association rule mining; describe the process of generating association rules from frequent itemsets; what is meant by support and confidence in the Apriori algorithm? Given a transaction dataset with minimum support count 3 and confidence 60%, find all frequent itemsets and strong rules.

## Quick self-check

1. **Which distance is used for text vectors?** Cosine similarity.
2. **What does DBSCAN label points outside clusters?** Noise.
3. **What does lift > 1 mean?** The rule's antecedent increases the likelihood of the consequent.

Note: support and confidence thresholds control the number of rules; lower thresholds yield more but weaker rules.
