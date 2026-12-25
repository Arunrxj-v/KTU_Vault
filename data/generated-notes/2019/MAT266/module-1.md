# Mathematical Foundations For Security Systems (MAT266) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module builds the arithmetic foundation used throughout security mathematics: divisibility, greatest common divisors, modular arithmetic and prime factorisation. These tools underpin key generation, digital signatures and every primality or factorisation algorithm studied later.

## Divisibility and the Division Algorithm
**Definition.** For integers a and b with b > 0, there exist unique integers q and r such that a = bq + r, 0 ≤ r < b.
- b | a means a = bk for some integer k.
- If b | a and b | c then b | (ax + cy) for any integers x, y.
- The remainder r is written a mod b.
Example: 47 = 5·9 + 2, so 47 mod 5 = 2.
**Exam tip:** Every congruence argument starts by rewriting a as bq + r.

## Greatest Common Divisor and the Euclidean Algorithm
**Definition.** gcd(a,b) is the largest positive integer dividing both a and b.
Algorithm: repeatedly replace (a,b) by (b, a mod b) until the remainder is 0; the last nonzero remainder is the gcd.
Example: gcd(320,84): 320 = 3·84 + 68; 84 = 1·68 + 16; 68 = 4·16 + 4; 16 = 4·4 + 0, so gcd = 4.
**Exam tip:** The Euclidean algorithm runs in O(log min(a,b)) steps.

## The Extended Euclidean Algorithm
**Definition.** It returns d = gcd(a,b) together with integers x, y such that ax + by = d (Bézout's identity).
Procedure: run the Euclidean algorithm, then back-substitute each remainder.
Example: 4 = 68 − 4·16 = 68 − 4(84 − 68) = 5·68 − 4·84 = 5(320 − 3·84) − 4·84 = 5·320 − 19·84.
**Past KTU question:** Using the extended Euclidean algorithm, express gcd(320,84) as a linear combination of 320 and 84; describe the algorithm.
**Exam tip:** The coefficients x, y are exactly what you need to compute modular inverses.

## Modular Arithmetic and Congruences
**Definition.** a ≡ b (mod n) iff n | (a − b). Congruence is an equivalence relation compatible with +, − and ×.
- a has an inverse mod n iff gcd(a,n) = 1; the inverse comes from extended Euclid.
- Cancellation needs care: ac ≡ bc (mod n) implies a ≡ b only when gcd(c,n) = 1.
Example: 7·5 = 35 ≡ 3 (mod 8), and 5 is its own inverse mod 8 since 5·5 = 25 ≡ 1.
**Exam tip:** Never divide in a congruence unless you have checked the gcd condition.

## Primes and the Fundamental Theorem of Arithmetic
**Definition.** A prime p > 1 has only divisors 1 and p; every n > 1 factors uniquely into primes up to order.
- Euclid's lemma: if p | ab then p | a or p | b.
- There are infinitely many primes (Euclid's contradiction argument).
- Trial division tests primality in O(√n), too slow for cryptographic sizes.
**Exam tip:** Unique factorisation is the assumption that makes RSA-style systems meaningful.

## Quick self-check
1. What is gcd(320,84)? → 4.
2. Why does a have a modular inverse only when gcd(a,n) = 1? → Because ax + ny = 1 is solvable exactly then.
3. Give the quotient and remainder for a = −7, b = 3. → q = −3, r = 2, since −7 = 3(−3) + 2.
