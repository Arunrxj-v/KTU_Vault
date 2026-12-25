# INFORMATION THEORY & CODING (EC401) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the algebraic background for coding (groups, rings, fields, vector spaces) and then treats block codes - parameters, error-detecting and correcting capability, linear block codes, generator and parity-check matrices, and decoding by maximum likelihood, bounded distance, syndrome and standard array.

## Algebraic Preliminaries
- **Group:** a set with an associative operation, an identity and inverses for every element. If the operation is commutative it is abelian.
- **Ring:** a set with two operations (addition forming an abelian group, multiplication associative) linked by distributivity.
- **Field:** a commutative ring in which every non-zero element has a multiplicative inverse. A finite field GF(q) exists for q = p^m (p prime, m ≥ 1).
- **Construction of finite fields from polynomial rings:** GF(p^m) is built as GF(p)[x]/(f(x)) where f(x) is an irreducible polynomial of degree m over GF(p); elements are polynomials of degree < m and arithmetic is modulo f(x).
- **Vector space:** a set of vectors over a field closed under addition and scalar multiplication; dimension is the number of basis vectors.

## Block Codes and Parameters
A block code (n, k) maps k message symbols to n codeword symbols over GF(q); the code rate is R = k/n. The Hamming weight is the number of non-zero symbols in a codeword, and the Hamming distance is the number of positions in which two words differ. The minimum distance dmin is the smallest distance between distinct codewords.

**Error-detecting and correcting capability:** a code detects up to (dmin − 1) errors and corrects up to t = ⌊(dmin − 1)/2⌋ errors. The Hamming bound states |C| ≤ qⁿ / Σ_{i=0}^{t} C(n,i)(q−1)ⁱ.

## Linear Block Codes
A linear block code is a k-dimensional subspace of the n-dimensional vector space over GF(q). The sum of two codewords is a codeword and the all-zero word is included.

**Examples:**
- Repetition code: repeats each bit n times - corrects floor((n−1)/2) errors.
- Single parity-check code: appends one bit so the total number of ones is even - detects all single errors.

## Generator and Parity-check Matrices
A linear block code is described by a generator matrix G (k × n): c = m·G. The parity-check matrix H ((n−k) × n) satisfies G·Hᵀ = 0, so a word c is a codeword iff c·Hᵀ = 0. In systematic form G = [I_k | P] and H = [−Pᵀ | I_{n−k}] (over GF(2), H = [Pᵀ | I]).

## Decoding
- **Maximum likelihood decoding:** choose the codeword c with maximum P(r|c); for a binary symmetric channel this minimises the Hamming distance to the received word.
- **Bounded distance decoding:** correct only if the received word lies within t of a codeword.
- **Syndrome:** s = r·Hᵀ = e·Hᵀ - it depends only on the error pattern, not on the transmitted codeword.
- **Standard array decoding:** arrange the 2ⁿ words into rows: the first row is the code, subsequent rows are cosets formed by adding the lowest-weight not-yet-listed word (coset leader). The received word's column and row identify the error pattern (row) and the codeword (column); decoding r gives c = r + e.

**Exam tip:** For a (7,4) Hamming code, dmin = 3, so it corrects one error; the syndrome of a single error equals the corresponding column of H.

## Quick self-check
1. Why is GF(p^m) constructed with an irreducible polynomial? - The quotient ring is a field only when the polynomial has no factors.
2. How many errors does a code with dmin = 5 correct? - Two.
3. On what does the syndrome depend? - Only on the error pattern.
