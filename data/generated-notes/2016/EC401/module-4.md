# INFORMATION THEORY & CODING (EC401) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats cyclic codes and the classical algebraic families (Hamming, BCH, Reed-Solomon), convolutional codes with trellis decoding by the Viterbi algorithm, and LDPC codes with Tanner graph representation and message-passing decoding over the binary erasure channel.

## Cyclic Codes
A cyclic code is a linear block code in which every cyclic shift of a codeword is also a codeword. It is described by a generator polynomial g(x) dividing xⁿ − 1; codewords are c(x) = m(x)·g(x) mod (xⁿ − 1).

**Polynomial and matrix description:** the generator matrix consists of shifts of the g(x) coefficient vector; the parity-check polynomial h(x) = (xⁿ − 1)/g(x) gives H. The polynomial view and the matrix view are equivalent - multiplying by x corresponds to a shift of rows.

**Systematic encoding:** multiply m(x) by x^{n−k}, divide by g(x), and append the remainder as the parity part: c(x) = x^{n−k} m(x) + r(x).

**Decoding (description only):** divide the received polynomial by g(x); a non-zero remainder (syndrome) indicates an error. The error pattern corresponding to the syndrome is found from the syndrome table. The module requires only this description, not the decoding algorithms.

## Hamming, BCH and Reed-Solomon Codes
- **Hamming codes:** (2^m − 1, 2^m − 1 − m) with dmin = 3, perfect single-error-correcting codes; H's columns are all non-zero m-bit vectors.
- **BCH codes:** a class of cyclic codes with designed distance; binary BCH codes correct multiple errors and are defined by roots in GF(2^m).
- **Reed-Solomon codes:** non-binary cyclic codes over GF(q) with dmin = n − k + 1 (maximum distance separable); excellent burst-error correction and widely used in storage and communication.

## Convolutional Codes
Unlike block codes, convolutional codes have memory: the encoder output depends on the current and previous input bits, described by constraint length and rate 1/n or k/n. The **state diagram** shows the encoder states (contents of the shift register) and transitions; the **trellis diagram** unfolds the state diagram over time and shows all paths.

**Maximum likelihood decoding:** choose the path through the trellis with minimum Hamming distance to the received sequence (for a memoryless channel). The **Viterbi algorithm** performs this efficiently by dynamic programming: at each stage keep, for each state, the surviving path with the smallest accumulated metric, then trace back the best path. Its complexity grows with the number of states.

## LDPC Codes
Low-density parity-check codes have a sparse parity-check matrix H with few ones per row and column, defined by degree distributions. They approach capacity with iterative decoding.

**Tanner graph representation:** a bipartite graph with variable nodes (code bits) and check nodes (parity equations); edges connect each bit to the checks containing it.

**Message-passing decoding over the BEC:** each variable node sends its value (or erasure) to connected check nodes; a check node sends a value to an erased variable if all other connected variables are known (parity determines it). Iterating until no more erasures can be resolved succeeds if the graph is good; performance over the BEC can be analysed exactly with density evolution. Over noisy channels, messages are belief (log-likelihood ratio) values passed by the sum-product algorithm.

**Exam tip:** Explain the difference between the trellis (convolutional, Viterbi) and the Tanner graph (LDPC, message passing) views of decoding - a common comparison question.

## Quick self-check
1. What condition must the generator polynomial of a cyclic code satisfy? - It must divide xⁿ − 1.
2. Which codes are maximum distance separable? - Reed-Solomon codes, with dmin = n − k + 1.
3. What does a check node do in BEC message passing? - It determines an erased variable when all its other neighbours are known.
