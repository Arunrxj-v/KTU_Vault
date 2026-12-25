# Cryptography and Network Security (CS409) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module applies cryptography to real systems: email and IP security, intrusion and denial-of-service threats, electronic payment and firewalls, and two modern applications - blockchain and secure multiparty computation. It connects the primitives of earlier modules to the protocols that protect everyday communication.

## Electronic mail security
**PGP (Pretty Good Privacy)** uses hybrid encryption: a random session key encrypts the message with a symmetric cipher, and the session key is encrypted with the recipient's public key (RSA/ElGamal). Its message format has a session-key component, a signature component (hash signed with the sender's private key), and an encrypted message component, all often radix-64 encoded. Reception reverses the process: decrypt the session key, decrypt the message, verify the signature.

**S/MIME** provides similar services (signing, encryption) using MIME and X.509 certificates, typically with CMS structures (enveloped-data, signed-data). It integrates with enterprise mail clients, while PGP is decentralized (web of trust).

**Exam tip:** Both are hybrid schemes; the difference is mainly certificate model (X.509 vs web of trust) and format.

## IP security
**IPSec** secures traffic at the network layer for both IPv4 and IPv6. It uses **security associations (SAs)** negotiated by **IKE**, and two protocols:
- **AH (Authentication Header)** - integrity and authentication of the packet, no confidentiality.
- **ESP (Encapsulating Security Payload)** - confidentiality (encryption), with optional authentication.

Modes: **transport** (protects the payload, hosts) and **tunnel** (protects the whole packet, gateways). Architecture elements: SAs, security policy database, key management, and processing rules.

## Intruders, intrusion detection and DDoS
Intruders are often classified as masqueraders (illicit use of a legitimate account), misfeasors (legitimate users abusing access), and clandestine users (those evading controls). **IDS** come in host-based and network-based forms and use signature detection (known attacks) or anomaly detection (deviation from normal behavior) - with false positives as the classic trade-off.

**DDoS** floods a target from many compromised hosts (a botnet), exhausting bandwidth or connections. Defenses include rate limiting, traffic scrubbing, anycast distribution, ingress filtering, and redundancy.

## Electronic payment, SET and firewalls
**SET (Secure Electronic Transaction)** coordinates a cardholder, merchant, payment gateway, and certificate authorities. **Dual signature** binds the order information (hidden from the bank) and payment information (hidden from the merchant) in one signature the bank/merchant can verify, preserving privacy. Payment processing flows: purchase request -> authorization -> capture -> settlement.

**Firewalls** enforce an access policy between networks. Types: packet filters, stateful inspection, and application-level proxies. Design principles: default-deny, defense in depth, a DMZ for public servers, least privilege, and logging/auditing.

## Blockchain fundamentals
A blockchain is a distributed, append-only ledger of transactions grouped into blocks linked by cryptographic hashes, maintained by consensus without a central authority. Generic elements: nodes, transactions, blocks, a consensus mechanism (proof of work, proof of stake), and often smart contracts. Benefits: tamper-evidence, decentralization, transparency. Limitations: scalability, energy use (for PoW), privacy, governance and irrevocability of errors. Types: public (permissionless), private, permissioned, and consortium.

## Secure multiparty computation
SMPC lets $n$ parties compute $f(x_1,\dots,x_n)$ without revealing their inputs beyond what the output implies. Building blocks include secret sharing (e.g. Shamir), garbled circuits, and homomorphic encryption. Variants include outsourced computation (a server computes on encrypted data). Applications: private auctions, joint statistics, privacy-preserving machine learning, and secure voting.

**Exam tip:** The security property is "input privacy + correctness"; the ideal-model comparison is the standard definition.

## Quick self-check
1. What is the difference between AH and ESP?
   - AH provides authentication/integrity only; ESP adds confidentiality.
2. What does a dual signature protect in SET?
   - It links order and payment information while hiding each from the other party.
3. In blockchain, what links a block to its predecessor?
   - The hash of the previous block.
