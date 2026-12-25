# Cryptography and Network Security (CS409) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module establishes the language of information security - goals, services, mechanisms, and design principles - and then reviews the number theory that every later cryptographic construction depends on. It covers integer and modular arithmetic, algebraic structures, primes, Fermat's and Euler's theorems, factorization, the Chinese Remainder Theorem, congruences, and discrete logarithms.

## Security goals, services and mechanisms
The classic goals are confidentiality (no unauthorized disclosure), integrity (no unauthorized modification), and availability (timely access), often extended with authentication and non-repudiation.

Security **services** realize these goals: confidentiality, integrity, authentication (peer and data origin), non-repudiation, and access control. Security **mechanisms** implement services: encipherment, data integrity checks, digital signatures, authentication exchange, traffic padding, routing control, notarization, and access control.

**Security principles** include least privilege, separation of duties, defense in depth, fail-safe defaults, economy of mechanism, open design (no security through obscurity), psychological acceptability, and least common mechanism. **Exam tip:** Kerckhoffs's principle - the system should be secure even if everything except the key is public - is the bridge to Module 2.

## Integer and modular arithmetic
The division algorithm writes $a=qn+r$, $0\le r<n$. The greatest common divisor satisfies $\gcd(a,b)=\gcd(b,a\bmod b)$ (Euclid's algorithm), and the extended version returns $x,y$ with $ax+by=\gcd(a,b)$, which also gives modular inverses.

In $\mathbb{Z}_n$, $a\equiv b \pmod n$ means $n \mid (a-b)$. Addition and multiplication are well defined; $a$ has an inverse modulo $n$ iff $\gcd(a,n)=1$. Congruences solve like equations except that division requires an invertible divisor.

## Algebraic structures, primes, Fermat and Euler
A **group** is a set with an associative operation, an identity, and inverses; commutative groups are abelian. A **ring** adds a second operation (e.g. $\mathbb{Z}_n$), and a **field** has inverses for every nonzero element (e.g. $\mathbb{Z}_p$ for prime $p$).

The fundamental theorem of arithmetic says every integer $>1$ factors uniquely into primes. Fermat's little theorem: for prime $p$ and $p\nmid a$, $a^{p-1}\equiv1\pmod p$. Euler's generalization: if $\gcd(a,n)=1$, $a^{\varphi(n)}\equiv1\pmod n$, where $\varphi(n)$ counts integers coprime to $n$ (for $n=pq$, $\varphi(n)=(p-1)(q-1)$).

**Exam tip:** These theorems give quick computations (e.g. $2^{100}\bmod 13 = (2^{12})^8\cdot2^4 \equiv 16\equiv3$) and underpin primality tests.

## Factorization and the Chinese Remainder Theorem
Factorizing large integers is hard for classical computers; trial division, Pollard's rho, and Fermat's method are standard tools, and RSA's security rests on this hardness. The Chinese Remainder Theorem: if moduli $n_1,\dots,n_k$ are pairwise coprime, the system $x\equiv a_i \pmod{n_i}$ has a unique solution modulo $N=\prod n_i$, computable as $x=\sum a_i N_i m_i$ with $N_i=N/n_i$ and $m_i=N_i^{-1}\bmod n_i$.

## Linear and quadratic congruences, discrete logarithms
A linear congruence $ax\equiv b\pmod n$ is solvable iff $d=\gcd(a,n)\mid b$, giving $d$ solutions modulo $n$. A quadratic congruence $x^2\equiv a\pmod p$ is analysed with the Legendre symbol $\left(\frac{a}{p}\right)$: $a$ is a quadratic residue iff $a^{(p-1)/2}\equiv1\pmod p$ (Euler's criterion).

The **discrete logarithm** problem asks for $x$ given $g^x\equiv h\pmod p$. It is believed hard in suitable groups and is the basis of Diffie-Hellman, ElGamal, and DSA. **Exam tip:** Compare the two hard problems: factoring (RSA) vs discrete log (DH/ElGamal).

## Quick self-check
1. State Fermat's little theorem.
   - For prime $p\nmid a$, $a^{p-1}\equiv1\pmod p$.
2. Solve $x\equiv2\pmod3$, $x\equiv3\pmod5$.
   - $x\equiv8\pmod{15}$.
3. When does $ax\equiv b\pmod n$ have a solution?
   - When $\gcd(a,n)$ divides $b$.
