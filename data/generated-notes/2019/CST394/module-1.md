# Network Security (CST394) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the goals and threat landscape of network security: what a secure system must provide, why security is hard, and how security services fit into a communication model. It then surveys malicious software, intrusion detection and digital signatures, which are the building blocks used in the later modules.

## Security requirements
Security requirements (services) describe what protection a system must offer.
- **Confidentiality** – data is not disclosed to unauthorised parties.
- **Integrity** – data is not altered or destroyed undetected.
- **Availability** – services remain accessible when needed.
- **Authentication, access control, accountability and non-repudiation** – parties are identified and cannot deny their actions.
**Exam tip:** Remember the C-I-A triad, and be ready to distinguish it from the extra services (authentication, access control, non-repudiation) in a short-answer question.

## Challenges of security
Security is difficult because the defender must cover every weakness while the attacker needs only one.
- Networks are open, heterogeneous and shared, so trust boundaries are unclear.
- Users are often the weakest link (weak passwords, phishing, misconfiguration).
- Attacks are cheap to launch, evolve quickly and may hide inside normal-looking traffic.
- Security has to be balanced against cost, usability and performance.

## Network security model
The general security model has five parts: a principal that sends a message, an opponent that may read or modify it, the communication channel, the receiver, and trusted security mechanisms (cryptographic algorithms and protocols).
- The message is transformed with a key, wrapped in protocol information and sent over the channel.
- The receiver reverses the transformation and verifies authenticity.
- Security rests on the secrecy of keys, not on the secrecy of the algorithm (Kerckhoffs' principle).

## Malicious programs
Malicious software ("malware") is code designed to harm or exploit a system.
- **Virus:** attaches to a host program or file and spreads when the host runs; it needs a carrier.
- **Worm:** a standalone program that self-replicates across networks, often by exploiting service vulnerabilities.
- **Trojan:** appears useful but hides malicious behaviour; it does not self-replicate.
- **Spyware:** secretly collects information such as keystrokes, browsing history or credentials.
- **Adware:** displays unwanted advertisements, often bundled with other software.
**Exam tip:** Distinguish virus (needs a host), worm (self-replicating over the network) and Trojan (disguised, no replication) – a very common short-answer question.

## Intrusion detection systems (IDS)
An IDS monitors hosts or network traffic and raises alerts on suspicious activity.
- **Uses:** detecting attacks and policy violations, logging forensic evidence, acting as a deterrent, and supporting incident response.
- **Techniques:** signature-based detection (matches known patterns – few false positives, but misses new attacks) and anomaly-based detection (models normal behaviour and flags deviations – catches novel attacks, but produces more false alarms).
- IDS can be host-based (HIDS) or network-based (NIDS).

## Digital signatures
A digital signature binds a document to the signer's private key so anyone can verify it with the public key; it gives integrity, authentication and non-repudiation.
- **ElGamal signature:** works in a group with generator g and prime p. The signer picks a random k, computes r = g^k mod p and s from the message hash, the private key x and k; verification checks a relation in the group.
- **Schnorr signature:** uses a prime-order subgroup and a challenge e = H(r || M). It produces shorter signatures than ElGamal and is efficient and provably hard to forge under standard assumptions.
- **Digital Signature Standard (DSS):** the US FIPS 186 standard built on the DSA algorithm over a prime-order subgroup; it signs a hash of the message using a random per-message k.
**Exam tip:** Never reuse the random k in ElGamal or DSA – reusing it leaks the private key.

## Quick self-check
1. Which security service prevents a sender from denying an action? *Non-repudiation.*
2. What distinguishes a worm from a virus? *A worm self-replicates without a host program; a virus needs a host.*
3. What are the two main IDS detection techniques? *Signature-based and anomaly-based detection.*
