# Cryptography and Network Security (CS409) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the three pillars of modern cryptography beyond encryption: hash functions and MACs, public-key cryptosystems (RSA, ElGamal, Diffie-Hellman), and digital signatures. It emphasizes both the constructions and their security assumptions - one-wayness, trapdoors, discrete logarithms, and the attacks that can break careless use.

## Cryptographic hash functions
A hash $h=H(M)$ maps an arbitrary message to a fixed-length digest. Required properties:
- **Preimage resistance** - given $h$, it is hard to find $M$.
- **Second preimage resistance** - given $M$, hard to find $M'\ne M$ with $H(M')=H(M)$.
- **Collision resistance** - hard to find any pair $M\ne M'$ with equal hashes.
- **Avalanche effect** - small input changes alter many output bits.

**SHA-512:** pad the message (append 1, zeros, and the 128-bit length) to a multiple of 1024 bits. Initialize eight 64-bit words from fixed constants. Each 1024-bit block is expanded into 80 words $W_t$, and 80 rounds update the state using bitwise functions ($Ch$, $Maj$) and rotations ($\Sigma$), combined with round constants. The final state is the 512-bit digest.

**MAC (Message Authentication Code):** a keyed digest providing integrity and authentication, e.g. HMAC $= H((K\oplus opad)\|H((K\oplus ipad)\|M))$.

**Exam tip:** A hash alone gives integrity but not authentication; a MAC adds the shared key.

## Public-key cryptosystems
PKC types are classified by the underlying hard problem: factorization (RSA), discrete logarithm (ElGamal, DH), and elliptic-curve discrete log (ECC). A **trapdoor one-way function** is easy to compute but hard to invert without secret trapdoor information.

**RSA:** choose primes $p,q$, $n=pq$, $\varphi=(p-1)(q-1)$, and $e$ with $\gcd(e,\varphi)=1$; compute $d\equiv e^{-1}\pmod\varphi$. Encrypt $C=M^e\bmod n$; decrypt $M=C^d\bmod n$. The trapdoor is the factorization of $n$.

**ElGamal:** with prime $p$, generator $g$, private $x$, public $y=g^x$. Encrypt with random $k$: $c_1=g^k$, $c_2=M\cdot y^k$; decrypt $M=c_2(c_1^x)^{-1}$.

**Diffie-Hellman key exchange:** Alice sends $g^a$, Bob sends $g^b$; both compute $K=g^{ab}$. A **man-in-the-middle** intercepts and establishes separate keys with each party unless the messages are authenticated - the classic motivation for certificates.

## Digital signatures
A signature binds a message to a signer. Signing uses the private key, verification the public key. Requirements: authentic, unforgeable, non-repudiable, and verifiable.

**Forgery types:** existential (forge any signature for some message), selective (forge for a chosen message), universal (forge for any message).

- **RSA signature:** $s=M^d\bmod n$; verify $s^e\equiv M$. Hash the message first to avoid multiplicative forgeries.
- **ElGamal signature:** choose random $k$ with $\gcd(k,p-1)=1$; $r=g^k\bmod p$; $s=(M-xr)k^{-1}\bmod(p-1)$; verify $y^r r^s\equiv g^M$.
- **ECDSS/ECDSA:** the elliptic-curve analogue - shorter keys for equivalent security; it operates over a curve group with a point $G$ of prime order.

**Exam tip:** A signature provides authentication, integrity, and non-repudiation, but not confidentiality (the message may still need encryption).

## Quick self-check
1. Which hash property is the hardest to satisfy, and why does it matter for signatures?
   - Collision resistance; a collision could let an attacker transfer a signature to a different message.
2. In RSA, what is the trapdoor?
   - The prime factorization of $n$.
3. Which attack defeats unauthenticated Diffie-Hellman?
   - Man-in-the-middle.
