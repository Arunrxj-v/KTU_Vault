# Business Analytics (ADT402) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module surveys web analytics and data-science toolkits: A/B testing, market basket analysis, classification and regression trees, Monte Carlo simulation, clickstream and social-media analytics, sentiment analysis, clustering, decision trees, factor analysis and spreadsheet modelling.

## Web analytics foundations
- **Web analytics** is the measurement, collection and analysis of web data to understand and optimise usage.
- **Clickstream analytics:** the sequence of pages and events a visitor generates; used for funnels, path analysis and drop-off points.
- **Anonymous vs registered users:** anonymous visitors are tracked by cookie/session IDs only; registered users can be linked to profile and purchase history, enabling richer segmentation (with privacy obligations).
- **Data collection:** **page tagging** (JavaScript tag sends events to an analytics server) versus **server log files** (web server records requests). Tagging is flexible and captures client-side events; logs are complete and hard to block but miss caching and client-side interactions.
- **Data abstractions:** hits, sessions, visitors, page views, bounce rate, conversion rate - aggregated metrics built from raw events.

## Testing and analytical techniques
- **A/B testing:** randomly split users into control (A) and variant (B), compare a metric (e.g., conversion rate), and test whether the difference is significant (two-proportion z-test). Guard against peeking, sample-ratio mismatch and novelty effects.
- **Market basket analysis:** finds products bought together. Metrics: `support(A) = P(A)`, `confidence(A→B) = P(B|A)`, `lift(A→B) = P(B|A)/P(B)` (lift > 1 indicates positive association). Used for cross-selling and store layout.
- **Classification and regression tree (CART):** recursive binary splitting maximising node homogeneity (Gini impurity for classification, variance reduction for regression), then pruning.
- **Monte Carlo simulation:** sample uncertain inputs repeatedly from their distributions, run the deterministic model each time, and summarise the output distribution (mean, percentiles, risk of loss).

## Social media analytics and sentiment analysis
- **User-generated content (UGC):** reviews, comments, tweets, posts - text-rich and unstructured.
- **Sentiment analysis** classifies text as positive, negative or neutral, using lexicons, machine learning or deep learning; challenges include sarcasm, negation, domain slang and code-mixing.
- **Decoding consumer intent:** move from sentiment to intent (complaint, purchase interest, churn risk) by combining text with behavioural signals.
- **Text mining from opinion platforms:** tokenisation, stop-word removal, stemming, term-frequency/inverse-document-frequency (TF-IDF), topic models and word clouds.
- **Decoding customer sentiments from comments:** aggregate polarity by product/time and correlate with sales or ratings.

**Exam tip:** Sentiment ≠ intent. A negative review may still indicate strong purchase intent; explain both.

## Data-science toolkits
- **K-Means clustering:** choose `k`, initialise centroids, assign each point to the nearest centroid, recompute centroids, repeat until stable. Sensitive to initial seeds and scale; uses Euclidean distance; chooses `k` with elbow method or silhouette.
- **DBSCAN:** density-based; core points have at least `minPts` neighbours within radius `eps`; finds arbitrary shapes and labels noise. No need to choose `k`.
- **Agglomerative and hierarchical clustering:** start with each point as a cluster, repeatedly merge the closest pair (single, complete, average linkage or Ward), and read the dendrogram to choose the cut level.
- **Decision tree ID3:** splits on the attribute with maximum **information gain** = `Entropy(parent) - Σ (n_i/n)·Entropy(child)`, where `Entropy(S) = -Σ p_i log2(p_i)`; categorical attributes, recursive splitting.
- **Factor analysis:** explains correlations among many observed variables through a smaller number of latent factors (eigenvalues, loadings, rotation).
- **Segmentation analysis:** groups customers/markets by behaviour or value for targeted strategies.

## Spreadsheet models
- **What-if analysis:** change inputs (scenarios, data tables, goal seek) and observe outputs; supports scenario manager and sensitivity tables.
- **Break-even analysis:** `Break-even quantity = Fixed cost / (Price - Variable cost per unit)`; the break-even revenue is the quantity times price. Contribution margin per unit is `Price - Variable cost`.

**Exam tip:** Be able to compute a break-even point and interpret lift in market basket analysis numerically.

## Quick self-check
1. Which clustering method does not require `k` in advance? — DBSCAN.
2. Give the ID3 split criterion. — Maximum information gain (entropy reduction).
3. Break-even quantity formula? — Fixed cost / (price − variable cost per unit).
