# Information Theory & Coding (ECT306) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the measure of information: entropy, joint and conditional entropy, and mutual information, followed by source coding for discrete memoryless sources, Kraft's inequality, Huffman coding and Shannon's source coding theorem.

## Entropy
- For a discrete random variable X with pmf p(x): H(X) = −Σ_x p(x)·log2 p(x) bits. It measures average uncertainty, or the minimum average description length.
- Properties: H(X) ≥ 0; H(X) ≤ log2 |X| with equality for a uniform distribution; H(X) = 0 for a deterministic variable; entropy is concave in p.
- Entropy depends only on the probabilities, not on the alphabet labels.

## Joint and conditional entropy; mutual information
- Joint entropy: H(X,Y) = −Σ p(x,y)·log p(x,y).
- Conditional entropy: H(Y|X) = −Σ p(x,y)·log p(y|x); the chain rule gives H(X,Y) = H(X) + H(Y|X).
- Mutual information: I(X;Y) = H(X) − H(X|Y) = H(X) + H(Y) − H(X,Y); it is symmetric, non-negative, and zero iff X and Y are independent.
- Properties: I(X;Y) = I(Y;X); I(X;X) = H(X); I(X;Y) ≤ min(H(X), H(Y)); conditioning reduces entropy.

**Exam tip:** In numericals draw the two-circle Venn diagram of H(X), H(Y), I and H(X|Y); it prevents sign errors.

## Discrete memoryless sources and source codes
- A source emits symbols independently with fixed probabilities (DMS).
- A source code maps each symbol to a codeword over a code alphabet; the average length is L̄ = Σ p_i·l_i.
- Bounds: for a prefix code, H(X) ≤ L̄ < H(X) + 1 when coding one symbol at a time. For blocks of n symbols, H(X) ≤ L̄_n < H(X) + 1/n, so L̄ can approach H.
- Uniquely decodable: every encoded string has at most one decoding. Prefix-free (instantaneous): no codeword is a prefix of another. Prefix-free ⇒ uniquely decodable ⇒ decodable.

## Kraft's inequality
- For a binary prefix code with lengths l_i: Σ_i 2^(−l_i) ≤ 1, which is necessary and sufficient for the existence of a prefix code.
- Proof sketch: take a complete binary tree of depth l_max; a codeword of length l_i occupies 2^(l_max − l_i) leaves; the leaf sets must be disjoint, so Σ 2^(l_max − l_i) ≤ 2^(l_max), giving Σ 2^(−l_i) ≤ 1. Conversely, if the inequality holds, assign codewords from the shortest lengths down, always choosing an available node.

## Huffman coding
- Algorithm: list the probabilities; repeatedly merge the two smallest into a combined node; build the tree backwards; assign 0 and 1 to the branches. It gives the optimal prefix code for a known distribution.
- Example: p = {0.4, 0.3, 0.2, 0.1}. Merge 0.1 + 0.2 = 0.3; merge 0.3 + 0.3 = 0.6; merge 0.4 + 0.6 = 1. One code: 0.4 → 0, 0.3 → 10, 0.2 → 110, 0.1 → 111. Then L̄ = 0.4(1) + 0.3(2) + 0.2(3) + 0.1(3) = 1.9 bits, while H = 1.846 bits.

## Shannon's source coding theorem
- **Achievability:** for any rate R > H(X), there exist lossless codes with error probability tending to zero (block codes over the typical set).
- **Converse:** for R < H(X), no code can achieve arbitrarily small error probability.
- **Operational meaning:** entropy is the fundamental limit of lossless compression; a DMS cannot be compressed below H bits per symbol on average without loss.

## Quick self-check
1. State the chain rule for entropy. — H(X,Y) = H(X) + H(Y|X).
2. When does mutual information vanish? — When X and Y are independent.
3. What does Kraft's inequality guarantee? — The existence of a prefix code with the given lengths.
