# Algebra And Number Theory (MAT382) - Module 5
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module connects algebra and number theory to security and communication: public-key cryptography, discrete logarithms, primality testing and error-correcting codes. It shows why abstract structures such as finite fields are practical tools.

## RSA and Public-Key Encryption
- Key generation: n = pq, φ(n) = (p−1)(q−1), e coprime to φ, d ≡ e^(−1) mod φ.
- Public key (n, e), private key d; encryption C = M^e mod n, decryption M = C^d mod n.
- Correctness follows from Euler's theorem; security relies on factoring n being hard.
- Signatures: sign with d, verify with e.
Example: p = 5, q = 11, n = 55, φ = 40, e = 3, d = 27 (3·27 = 81 ≡ 1 mod 40).
**Exam tip:** Never reuse a modulus with two different exponents in exam examples - it breaks security.

## Diffie-Hellman and Discrete Logarithms
- Work in a cyclic group with generator g: Alice sends g^a, Bob sends g^b, shared secret g^(ab).
- Security rests on the discrete logarithm problem: recover a from g^a.
- The group may be Z_p* or an elliptic-curve group.
- A primitive root generates the whole group, maximising the search space.
**Exam tip:** Explain why the shared secret is equal for both parties: (g^b)^a = (g^a)^b.

## Primality Testing and Factoring
- Fermat test: reject n if a^(n−1) ≢ 1 (mod n).
- Miller-Rabin: repeated squaring around n − 1 = 2^s·d; error probability at most 4^(−k) after k bases.
- Factoring methods: trial division, Pollard's rho, quadratic sieve.
- Primality is decidable efficiently; factoring is not known to be.
**Exam tip:** Distinguish testing (is n prime?) from factoring (find p, q).

## Finite Fields in Error-Correcting Codes
- Linear codes are subspaces of F_q^n; codewords are vector additions.
- Hamming distance measures errors; the minimum distance d corrects ⌊(d−1)/2⌋ errors.
- Reed-Solomon codes evaluate polynomials over GF(q).
- Cyclic codes correspond to ideals in F_q[x]/(x^n − 1).
Example: parity check adds one bit so the code detects one error.
**Exam tip:** Count parity bits: a code with k information bits and n total bits has n − k check bits.

## Elliptic Curves (Overview)
- An elliptic curve y² = x³ + ax + b over a field forms an abelian group under point addition.
- Short keys give comparable security to much larger RSA moduli.
- Point counting (Hasse's theorem) bounds the group order: |E(F_q)| = q + 1 − t with |t| ≤ 2√q.
**Exam tip:** Mention the chord-and-tangent rule for adding points.

## Quick self-check
1. In RSA with n = 55 and e = 3, what is d? → 27.
2. What problem secures Diffie-Hellman? → The discrete logarithm problem.
3. What distance d corrects how many errors? → ⌊(d−1)/2⌋.
