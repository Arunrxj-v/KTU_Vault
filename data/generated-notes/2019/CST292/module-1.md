# Number Theory (CST292) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the arithmetic foundations of the course: figurate number sequences, divisibility and its basic theorem, prime and composite numbers, and the greatest common divisor with the Euclidean algorithm. It ends with least common multiples and linear Diophantine equations.

## Figurate numbers
- **Polygonal numbers:** the n-th k-gonal number counts dots arranged in a regular k-gon, P_k(n) = ((k - 2)n² - (k - 4)n)/2. Examples: triangular T_n = n(n+1)/2, square n², pentagonal n(3n - 1)/2.
- **Pyramidal numbers:** sums of polygonal layers, e.g. the tetrahedral number is the sum of the first n triangular numbers, n(n+1)(n+2)/6.
- **Catalan numbers:** C_n = (1/(n+1))·binom(2n, n), counting balanced parentheses, binary trees and Dyck paths: 1, 1, 2, 5, 14, 42, ...
- These sequences illustrate recurrence relations and closed forms.

## Divisibility
- **Division algorithm:** for a, b ∈ Z with b > 0 there are unique q, r with a = bq + r and 0 ≤ r < b; q is the quotient and r the remainder.
- Notation b | a means b divides a (a = bq). Properties: if a | b and b | c then a | c; if a | b and a | c then a | (bx + cy); if a | b then |a| ≤ |b| for b ≠ 0.
- **Prime and composite:** p > 1 is prime if only 1 and p divide it, otherwise composite. Every integer n > 1 has a prime factorization, unique up to order (Fundamental Theorem of Arithmetic).
- **Fibonacci numbers:** F_n = F_{n-1} + F_{n-2}, F_0 = 0, F_1 = 1; **Lucas numbers:** L_n = L_{n-1} + L_{n-2}, L_0 = 2, L_1 = 1. Both satisfy L_n = F_{n-1} + F_{n+1} and many divisibility identities.
- **Fermat numbers:** F_n = 2^(2^n) + 1; pairwise coprime, F_0 = 3, F_1 = 5, F_2 = 17, F_3 = 257, F_4 = 65537. Fermat conjectured all were prime, but 2^32 + 1 = 641 · 6700417.

**Exam tip:** State the division algorithm with its uniqueness and bounds; it is the proof engine for almost every congruence result later.

## Greatest common divisor
- gcd(a, b) is the largest positive integer dividing both; defined up to sign for negative inputs.
- **Euclidean algorithm:** gcd(a, b) = gcd(b, a mod b) until the remainder is 0: the last nonzero remainder is the gcd. Example: gcd(48, 18): 48 = 2·18 + 12, 18 = 1·12 + 6, 12 = 2·6 + 0, so gcd = 6.
- Extended Euclidean algorithm also returns x, y with ax + by = gcd(a, b) (Bezout's identity).
- a, b are relatively prime iff gcd(a, b) = 1.
- **LCM:** lcm(a, b) = |ab| / gcd(a, b); e.g. lcm(12, 18) = 36. Also gcd · lcm = |ab|.

## Linear Diophantine equations
- ax + by = c has integer solutions iff d = gcd(a, b) divides c.
- If (x0, y0) is one solution, all solutions are x = x0 + (b/d)t, y = y0 - (a/d)t for t ∈ Z.
- Solve by finding one solution with the extended Euclidean algorithm, then scaling by c/d.
- Example: 6x + 10y = 4: d = 2 divides 4; 2 = 2·6 - 1·10, so x = 2, y = -1 works, and x = 2 + 5t, y = -1 - 3t.

## Quick self-check
1. What is the gcd of 252 and 105? 21.
2. When does ax + by = c have integer solutions? Exactly when gcd(a, b) divides c.
3. What is the 5th Catalan number? C_4 = 14 (with C_0 = 1).
