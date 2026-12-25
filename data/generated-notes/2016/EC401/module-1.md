# INFORMATION THEORY & CODING (EC401) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the measure of information: entropy and its properties, joint and conditional entropy, mutual information, source coding for discrete memoryless sources, the Kraft inequality, Huffman coding, and Shannon's source coding theorem with its operational meaning.

## Entropy
For a discrete random variable X with probabilities p(x):
H(X) = -Σ p(x)·log₂ p(x) bits.

Properties: H(X) ≥ 0; H(X) = 0 for a deterministic variable; H(X) ≤ log₂|X| with equality for the uniform distribution; entropy is concave in the distribution. Entropy measures the average uncertainty or the minimum average number of bits needed to describe the source.

## Joint and Conditional Entropy
H(X,Y) = -ΣΣ p(x,y)·log₂ p(x,y) = H(X) + H(Y|X) = H(Y) + H(X|Y).
Conditional entropy H(Y|X) = Σ p(x)·H(Y|X=x) measures the remaining uncertainty in Y given X.

## Mutual Information
I(X;Y) = H(X) - H(X|Y) = H(X) + H(Y) - H(X,Y) = H(Y) - H(Y|X).
Properties: I(X;Y) ≥ 0, symmetric, zero iff X and Y are independent, and I(X;Y) ≤ min(H(X), H(Y)). It measures the information shared between X and Y.

## Discrete Memoryless Sources and Source Codes
A discrete memoryless source emits symbols independently with fixed probabilities. A source code maps source symbols to codewords over an alphabet (often binary). The average length is L = Σ p(x)·l(x).

## Bounds on Average Length
H(X) ≤ L < H(X) + 1 for an optimal prefix code, which shows entropy is the fundamental lower bound.

## Uniquely Decodable and Prefix-free Codes
A code is uniquely decodable if every concatenation decodes unambiguously; it is prefix-free (instantaneous) if no codeword is a prefix of another. Every prefix-free code is uniquely decodable.

## Kraft Inequality
For any prefix-free (or uniquely decodable) binary code with codeword lengths l1..lm:
Σ 2^(−li) ≤ 1.
Conversely, given lengths satisfying the inequality, a prefix code exists (construct the tree by placing the largest codeword lengths deepest). Proof sketch: for a D-ary tree, codewords occupy nodes whose descendants are disjoint; summing occupied leaf probabilities gives the bound.

## Huffman Coding
Build a tree by repeatedly merging the two lowest-probability nodes until one root remains; assign 0/1 to branches. Huffman coding is optimal for a given symbol set and produces the shortest average length among prefix codes.

## Shannon's Source Coding Theorem
For a source of entropy H, the average code length L of any uniquely decodable code satisfies L ≥ H (converse), and there exist codes with L < H + ε (achievability). Operationally, H is the minimum number of bits per source symbol needed to represent the source with negligible error as block length grows.

## Quick self-check
1. When is entropy maximum for a discrete variable? - For the uniform distribution over its outcomes.
2. What is the relation between mutual information and entropies? - I(X;Y) = H(X) + H(Y) − H(X,Y).
3. Which code does Huffman coding produce? - An optimal prefix code with minimum average length.
