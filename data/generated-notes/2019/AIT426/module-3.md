# Mining Of Massive Datasets (AIT426) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers frequent itemset mining and association rules, the classic "market-basket" problem. It moves from the naive Apriori approach to memory-efficient variants such as PCY and FP-Growth, and closes with how rules are evaluated.

## The market-basket model

- Items are products; baskets are transactions containing sets of items.
- A frequent itemset is a set of items appearing together in at least a minimum fraction of baskets (support threshold s).
- Association rules X → Y are judged by support (how often X ∪ Y appears) and confidence (support(X ∪ Y) / support(X)).

**Exam tip:** Support is a property of an itemset; confidence is a property of a rule.

## The Apriori algorithm

Apriori exploits the anti-monotone property: every subset of a frequent itemset is frequent.

Algorithm outline:

1. Find frequent 1-itemsets by counting all items.
2. Generate candidate (k+1)-itemsets from frequent k-itemsets.
3. Count candidates in one pass over the data and discard those below support.
4. Repeat until no candidates remain.

- The number of passes equals the length of the longest frequent itemset.
- Candidate generation prunes any candidate containing an infrequent subset.

**Exam tip:** Explain why Apriori can be slow: repeated passes and a huge candidate set for low support.

## PCY and FP-Growth

- PCY (Park-Chen-Yu): during pass 1, a hash table counts buckets of item pairs; buckets below the threshold are removed in later passes, saving memory. A second hash table can be used in pass 2.
- FP-Growth compresses the database into an FP-tree and mines it recursively without candidate generation.
  - Build the tree by inserting each basket, sharing common prefixes.
  - Mine from the least frequent item upwards using conditional pattern bases.
- FP-Growth typically needs two passes over the data and avoids costly candidate counting.

**Exam tip:** Compare Apriori vs FP-Growth: candidates and many passes versus a compact tree and divide-and-conquer.

## Evaluating rules

- Lift = confidence(X → Y) / support(Y); lift > 1 indicates positive correlation.
- Interesting rules can be misleading if support is very low.
- Maximal frequent itemsets are frequent but have no frequent superset; closed itemsets have no superset with the same support.

**Exam tip:** A high-confidence rule with low support may be unreliable; always report support alongside confidence.

## Quick self-check

1. State the anti-monotone property. If an itemset is frequent, all its subsets are frequent.
2. What structure does FP-Growth build? A prefix tree (FP-tree) of frequent items.
3. How is confidence of X → Y computed? support(X ∪ Y) divided by support(X).
