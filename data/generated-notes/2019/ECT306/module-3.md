# Information Theory & Coding (ECT306) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the algebra needed for coding (groups, rings, finite fields, vector spaces) and then develops block codes: parameters, error-detection and correction limits, linear block codes, generator and parity-check matrices, maximum-likelihood and bounded-distance decoding, syndromes and standard arrays.

## Algebraic preliminaries
- **Group:** a set with an associative binary operation, an identity and inverses; abelian if commutative.
- **Ring:** a set with addition forming an abelian group and multiplication that is associative and distributive over addition; a field adds multiplicative inverses for non-zero elements.
- **Finite fields (Galois fields):** GF(q) exists iff q = p^m with p prime. GF(2) = {0,1} with XOR and AND. GF(2^m) is built from polynomials modulo an irreducible primitive polynomial, e.g., GF(4) = {0, 1, α, α+1} with α² = α + 1.
- **Polynomial rings:** GF(q)[x] is a ring; residues modulo an irreducible polynomial form a field.
- **Vector spaces:** a set closed under addition and scalar multiplication over a field; a basis spans the space and the dimension is the number of basis vectors. GF(q)^n is n-dimensional with q^n vectors.

## Block codes and parameters
- A block code of length n over an alphabet of size q has M codewords; rate R = (log2 M)/n; for linear codes M = q^k and R = k/n.
- **Hamming distance** d(c1,c2) = number of differing positions; **minimum distance** d_min is the smallest distance between distinct codewords.
- **Error detection:** a code with d_min detects up to d_min − 1 errors.
- **Error correction:** it corrects up to t = ⌊(d_min − 1)/2⌋ errors.
- Weight is distance from 0; for a linear code d_min equals the minimum non-zero weight.
- Singleton bound: d_min ≤ n − k + 1. Hamming (sphere-packing) bound: Σ_{i=0}^{t} C(n,i)(q−1)^i ≤ q^(n−k).

## Linear block codes
- A linear block code C is a k-dimensional subspace of GF(q)^n; it contains the zero codeword and is closed under addition and scalar multiplication.
- **Repetition code (n,1):** each bit repeated n times, d_min = n, corrects (n−1)/2 errors.
- **Single parity-check code (n,n−1):** one bit appended so that total parity is even, d_min = 2, detects one error.

## Generator and parity-check matrices
- **Generator matrix G (k×n):** C = {mG}, its rows form a basis of the code; rank k.
- **Parity-check matrix H ((n−k)×n):** orthogonal to C, G·H^T = 0; C = {c : H·c^T = 0}; rank n−k.
- **Systematic form:** G = [I_k | A], then H = [−A^T | I_(n−k)] (over GF(2), minus equals plus).
- Systematic encoding leaves the message bits transparent in the codeword.

## Decoding
- **Maximum likelihood (ML):** choose the codeword c maximising P(r|c); on a BSC this equals minimum Hamming distance (nearest codeword).
- **Bounded-distance decoding:** correct only when a codeword lies within t errors; otherwise declare an error.
- **Syndrome:** s = r·H^T for received r = c + e; s = e·H^T depends only on the error pattern. If s = 0, r is a codeword (it may still be an undetected error).
- **Standard array:** form cosets by adding each coset leader (the most likely error) to the code; the syndrome identifies the coset; decode by subtracting the leader. There are q^(n−k) cosets.

**Exam tip:** For a decoding numerical, compute H, then the syndrome of r, then find the coset leader with that syndrome, and subtract it.

## Quick self-check
1. How many errors can a code with d_min = 5 correct? — Two (t = 2).
2. What is the relation between G and H? — G·H^T = 0.
3. What does the syndrome depend on? — Only the error pattern, not the transmitted codeword.
