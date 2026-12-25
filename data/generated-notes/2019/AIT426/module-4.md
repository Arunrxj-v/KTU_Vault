# Mining Of Massive Datasets (AIT426) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module applies large-scale techniques to three common problems: grouping data points (clustering), ranking nodes in a graph (link analysis), and predicting user preferences (recommender systems). Each method is described with its intuition, algorithm and scalability concerns.

## k-means clustering

Given n points and k desired clusters:

1. Choose k initial centroids.
2. Assign each point to its nearest centroid.
3. Recompute each centroid as the mean of its assigned points.
4. Repeat until assignments stop changing or a maximum number of iterations is reached.

- Objective: minimise the sum of squared distances to centroids.
- In MapReduce, the map step assigns points and the reduce step recomputes centroids.
- Good initialisation matters; k-means++ spreads initial centroids.

**Exam tip:** k-means is fast but finds local optima and assumes roughly spherical clusters.

## Hierarchical clustering

- Agglomerative approach: start with each point as a cluster and repeatedly merge the two closest clusters.
- Linkage choices: single, complete, average, centroid.
- The result is a dendrogram that can be cut at a chosen height.
- Cost is dominated by maintaining all pairwise distances, O(n²) memory.

**Exam tip:** Single linkage can chain unrelated clusters; complete linkage favours compact clusters.

## Link analysis and PageRank

- The web is modelled as a graph where pages are nodes and hyperlinks are edges.
- PageRank scores a node by the importance of nodes linking to it: PR(p) = (1 − d)/N + d × Σ PR(q)/L(q), summed over pages q linking to p, where L(q) is out-degree and d ≈ 0.85.
- Iterative computation: start with equal scores and repeat until convergence; it is naturally parallelisable in MapReduce.
- Topic-sensitive PageRank uses a bias vector to personalise scores.

**Exam tip:** The damping factor models random jumps and guarantees convergence of the power iteration.

## Recommender systems

- Content-based filtering recommends items similar to those the user liked.
- Collaborative filtering uses the behaviour of many users.
  - User-based: find similar users and average their ratings.
  - Item-based: find similar items, often using cosine similarity on item vectors.
- The cold-start problem: new users or items lack data.
- Evaluation: precision/recall at k, RMSE on held-out ratings.

**Exam tip:** Item-based collaborative filtering scales better than user-based when items are fewer than users.

## Quick self-check

1. What is the k-means objective? Sum of squared distances from points to their cluster centroids.
2. What does the damping factor d do in PageRank? Models random teleportation and ensures convergence.
3. Name one solution to cold start. Use content features or ask new users for preferences.
