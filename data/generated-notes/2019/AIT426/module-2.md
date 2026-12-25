# Mining Of Massive Datasets (AIT426) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module focuses on finding similar items in huge collections: representing documents as sets, measuring similarity, and using hashing to make the search scalable. It also compares common distance measures used for different data types.

## Shingling and Jaccard similarity

- A k-shingle is every substring of length k in a document; a document becomes a set of shingles.
- Jaccard similarity of sets A and B is J(A,B) = |A ∩ B| / |A ∪ B|.
- Choosing k balances specificity and robustness: larger k reduces accidental matches but may miss paraphrases.

**Exam tip:** Worked example: A = {a,b,c,d}, B = {c,d,e} gives |A ∩ B| = 2, |A ∪ B| = 5, so J = 0.4.

## MinHash

MinHash estimates Jaccard similarity cheaply.

- Apply a random permutation to the shingle universe; the minhash value is the first element of the set under that permutation.
- Key property: P(minhash(A) = minhash(B)) = J(A,B).
- Using h independent hash functions yields a signature of length h; the fraction of matching positions estimates J.

**Exam tip:** With 100 hash functions and 74 matching positions, the estimate is J ≈ 0.74.

## Locality-sensitive hashing (LSH)

LSH finds candidate pairs without comparing every pair.

- Band the signature into b bands of r rows each, with h = b × r.
- Two documents become a candidate pair if they agree in all rows of at least one band.
- Increasing b raises recall but also false positives; increasing r raises precision.
- The probability that a pair with similarity s becomes a candidate is 1 − (1 − s^r)^b.

**Exam tip:** Remember the trade-off: many bands means more candidates; more rows per band means stricter matching.

## Distance measures

- Euclidean distance suits dense numeric vectors.
- Cosine distance measures angle and suits sparse text vectors.
- Edit distance suits strings and sequences.
- Manhattan distance is useful in grid-like spaces.

**Exam tip:** Normalise vectors before using cosine similarity so magnitude does not dominate the angle.

## Quick self-check

1. Why is MinHash valid? Because the probability that the minimum under a random permutation is the same for both sets equals their Jaccard similarity.
2. What does a band in LSH require? Agreement on all r rows of that band.
3. Which distance suits sparse text vectors? Cosine distance.
