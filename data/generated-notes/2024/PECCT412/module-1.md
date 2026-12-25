# Introduction to Blockchain Technologies (PECCT412) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Blockchain combines cryptography, distributed systems and economics to maintain a shared, tamper-evident ledger. This module covers cryptography basics - plaintext, cipher text, substitution and transposition, symmetric and asymmetric keys - then introduces blockchain: its elements, types, applications, benefits and limitations.

## Cryptography: concepts
**Plaintext** is the original message; **cipher text** is the encrypted form; **encryption** converts one to the other and **decryption** reverses it using a key.

**Substitution techniques** replace each symbol with another: the Caesar cipher (shift by 3), monoalphabetic substitution (a key alphabet), and polyalphabetic ciphers like Vigenere that defeat frequency analysis.
- Example: "CAT" with Caesar shift 3 -> "FDW".

**Transposition techniques** keep the symbols but reorder them: simple columnar transposition writes the text in rows under a key word and reads columns in key order, or a rail fence writes alternately on two or more rows.

Modern cryptography adds confusion (substitution) and diffusion (transposition) many times over in block ciphers such as AES.

**Symmetric key cryptography** uses one shared secret key for both directions (AES, DES) - fast, but key distribution is the problem.

**Asymmetric key cryptography** uses a mathematically related pair: the public key encrypts or verifies, the private key decrypts or signs (RSA, ECC). It solves key distribution and enables **digital signatures**: hash the message, sign the hash with the private key; anyone can verify with the public key. Hash functions (SHA-256) are one-way and collision-resistant - the link between blocks.

## Introduction to blockchain
A **blockchain** is a distributed ledger: records (transactions) are grouped in blocks, each block contains its data, a timestamp, and the hash of the previous block, chained cryptographically. Changing any old block changes all later hashes - the basis of immutability.

**Generic elements:**
- **Transaction** - a record of value or state change.
- **Block** - a batch of transactions plus a header (previous hash, Merkle root, nonce, timestamp).
- **Merkle tree** - hashes transaction pairs, so any transaction can be verified efficiently.
- **Node/peer** - a computer holding a copy of the ledger.
- **Consensus mechanism** - rules on which block is valid.
- **Wallet and keys** - identity and signing.
- **Smart contract** - program logic on some platforms.

## Types of blockchain
- **Public (permissionless):** anyone can read, join, validate - e.g. Bitcoin, Ethereum. Open but slower and pseudonymous.
- **Private (permissioned):** a single organisation controls participation - fast, confidential, but less decentralized.
- **Hybrid:** combines a permissioned validation set with public visibility or anchoring.
- **Consortium** (often classed under hybrid): several organisations share control.

Comparison axes: access (read), participation (write/validate), speed, cost, trust model, privacy, decentralization.

## Applications
- **E-Governance:** tamper-evident records, voting prototypes, transparent registries, digital identity, benefit delivery.
- **Land registration:** an immutable chain of title reduces fraud and disputes; property records with hashes and timestamps.
- **Medical information systems:** auditable access to health records with patient-controlled permissions; keeps a hash of the record on-chain and the data off-chain.
- Others: supply chain provenance, trade finance, energy certificates, certificates and diplomas, payments.

## Benefits and limitations
**Benefits:** immutability, transparency and auditability, distributed trust (no single point of failure), disintermediation, automation with smart contracts, provenance.
**Limitations:** scalability (throughput and latency), energy use of proof of work, privacy (pseudo-anonymity, data on-chain is permanent), regulatory uncertainty, storage growth, key loss, governance and forks, and the oracle/training-data problem - garbage on chain is still garbage.

**Exam tip:** Describe a blockchain application by naming the participants, what is stored on-chain vs off-chain, and why the trust improvement matters.

## Quick self-check
1. What links consecutive blocks? - The hash of the previous block in each header.
2. Symmetric vs asymmetric cryptography? - Symmetric uses one shared key; asymmetric uses a public/private key pair.
3. Give one scenario where a private blockchain beats a public one. - A bank consortium needing confidentiality, high throughput and known validators.
