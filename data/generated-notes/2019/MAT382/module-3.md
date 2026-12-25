# Algebra And Number Theory (MAT382) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*
## Module overview
This module develops classical number theory: divisibility, primes, congruences, the Chinese Remainder Theorem and the theorems of Fermat, Euler and Wilson. These results are the computational heart of public-key cryptography.

## Divisibility, GCD and the Euclidean Algorithm
**Definition.** b | a if a = bk for some integer k.
- Division algorithm: a = bq + r with 0 ≤ r < b.
- gcd(a,b) is computed by repeated remainders: (a,b) → (b, a mod b).
- Bézout: there exist x, y with ax + by = gcd(a,b).
Example: gcd(252,105): 252 = 2·105 + 42; 105 = 2·42 + 21; 42 = 2·21 + 0, so gcd = 21.
**Exam tip:** The extended algorithm gives modular inverses when the gcd is 1.

## Primes and Unique Factorisation
- A prime p has no divisors except 1 and itself; the fundamental theorem of arithmetic gives unique factorisation.
- Euclid's lemma: p | ab implies p | a or p | b.
- Infinitely many primes; the sieve of Eratosthenes lists primes up to n.
- Trial division needs only primes up to √n.
**Exam tip:** In proof questions, invoke Euclid's lemma rather than assuming it.

## Congruences and the Chinese Remainder Theorem
**Definition.** a ≡ b (mod n) iff n | (a − b).
- Linear congruence ax ≡ b (mod n) is solvable iff gcd(a,n) | b.
- CRT: for pairwise coprime moduli, the system x ≡ a_i (mod n_i) has a unique solution mod the product.
Example: x ≡ 1 (mod 3), x ≡ 2 (mod 5) gives x ≡ 7 (mod 15).
**Exam tip:** CRT converts one computation modulo a product into independent smaller computations.

## Fermat, Euler and Wilson Theorems
- Fermat: for prime p not dividing a, a^(p−1) ≡ 1 (mod p).
- Euler: for gcd(a,n) = 1, a^φ(n) ≡ 1 (mod n).
- Wilson: p is prime iff (p − 1)! ≡ −1 (mod p).
- Corollary: a^(φ(n)+1) ≡ a (mod n) when gcd(a,n) = 1.
Example: 2^10 mod 11 = 1 by Fermat, so 2^100 = (2^10)^10 ≡ 1.
**Exam tip:** These theorems reduce enormous exponents to small remainders.

## Linear Diophantine Equations
**Definition.** ax + by = c with integer unknowns.
- Solvable iff gcd(a,b) | c.
- One solution from extended Euclid; the general solution is x = x_0 + (b/d)t, y = y_0 − (a/d)t.
Example: 12x + 15y = 3 → divide by 3: 4x + 5y = 1; x = −1, y = 1 and x = −1 + 5t, y = 1 − 4t.
**Exam tip:** Divide by the gcd first to simplify.

## Quick self-check
1. Find gcd(252,105). → 21.
2. Solve x ≡ 2 (mod 3), x ≡ 3 (mod 4). → x ≡ 11 (mod 12).
3. Compute 3^100 mod 7. → 4 (φ(7) = 6 and 100 ≡ 4 mod 6).
