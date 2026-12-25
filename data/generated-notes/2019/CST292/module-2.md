# Number Theory (CST292) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces congruences and linear congruences, applies them to divisibility tests, modular designs and check digits, and solves systems of congruences with the Chinese remainder theorem. It closes with Wilson's theorem and Fermat's little theorem.

## Congruences
- Definition: a ≡ b (mod m) iff m | (a - b); congruence is an equivalence relation, and arithmetic preserves it: if a ≡ b and c ≡ d (mod m), then a ± c ≡ b ± d and ac ≡ bd (mod m).
- Each residue class has a representative in {0, 1, ..., m - 1}; there are m classes.
- Cancellation needs care: ac ≡ bc (mod m) implies a ≡ b (mod m/d) where d = gcd(c, m), and only if gcd(c, m) = 1 can we cancel fully.
- **Linear congruence** ax ≡ b (mod m) has solutions iff d = gcd(a, m) divides b, in which case there are d solutions modulo m.

## Applications of congruences
- **Divisibility tests:** because 10 ≡ 1 (mod 9), a number is divisible by 9 (or 3) iff its digit sum is; because 10 ≡ -1 (mod 11), the alternating digit sum tests divisibility by 11.
- **Modular designs:** residue arithmetic underlies calendars, clock arithmetic, round-robin schemes and error-correcting layouts.
- **Check digits:** ISBN-10 uses the weighted sum Σ (10 - i)·d_i ≡ 0 (mod 11); credit-card numbers use the Luhn check; the check digit catches single-digit errors and most transpositions.

## Systems of linear congruences
- **Chinese remainder theorem (CRT):** if m1, ..., mk are pairwise coprime, the system x ≡ a_i (mod m_i) has a unique solution modulo M = m1·...·mk.
- Construction: M_i = M/m_i, find inverse y_i of M_i mod m_i, then x = Σ a_i M_i y_i (mod M).
- General systems (moduli not coprime) are consistent only if a_i ≡ a_j (mod gcd(m_i, m_j)) for every pair; merge equations pairwise.
- 2×2 case: x ≡ a (mod m), x ≡ b (mod n) gives x = a + m·t where t ≡ (b - a)·m^{-1} (mod n) when gcd(m, n) = 1.

**Exam tip:** For CRT problems, verify the coprime condition first and state the modulus of the final answer - it is worth a mark.

## Wilson's theorem
- Statement: for prime p, (p - 1)! ≡ -1 (mod p).
- Idea of proof: pair each residue 2, ..., p - 2 with its inverse modulo p; only 1 and p - 1 are self-inverse, so the product is 1·(p - 1) ≡ -1.
- Converse: if (n - 1)! ≡ -1 (mod n) and n > 1, then n is prime - a theoretical, very slow primality test.

## Fermat's little theorem
- Statement: if p is prime and p ∤ a, then a^(p-1) ≡ 1 (mod p); equivalently a^p ≡ a (mod p) for all integers a.
- Proof: the numbers a, 2a, ..., (p - 1)a are distinct modulo p and none is 0, so they are a permutation of 1, ..., p - 1. Multiplying gives a^(p-1)(p - 1)! ≡ (p - 1)!, and Wilson or cancellation of (p - 1)! yields a^(p-1) ≡ 1.
- Uses: computing powers mod p (reduce the exponent mod p - 1), and the Fermat primality test. The converse fails for Carmichael numbers (e.g. 561), so it is not a sufficient test.

## Quick self-check
1. Solve x ≡ 2 (mod 3), x ≡ 3 (mod 5). x ≡ 8 (mod 15).
2. What does 10 ≡ -1 (mod 11) give? The alternating digit-sum test for divisibility by 11.
3. Why is 561 a counterexample to the converse of Fermat's little theorem? It is composite but satisfies a^560 ≡ 1 (mod 561) for all a coprime to it.
