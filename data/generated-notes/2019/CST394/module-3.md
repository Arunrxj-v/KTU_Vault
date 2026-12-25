# Network Security (CST394) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the general security services to electronic mail: how keys are established between senders and receivers, how mail is made private and authentic, and how the three classic secure-mail systems (PEM, S/MIME and PGP) implement these ideas. Email is store-and-forward, so a message may pass several untrusted hops before the receiver reads it.

## Email security services and key establishment
Email needs confidentiality, authentication, message integrity and non-repudiation.
- Mail is sent over a store-and-forward path, so end-to-end protection is required rather than link protection.
- Keys can be established by symmetric pre-shared keys, by public-key distribution (certificates) or by a hybrid exchange.
- A common pattern is a one-time symmetric message key encrypted under the recipient's public key.
**Exam tip:** Email security is end-to-end; TLS between mail servers protects only individual hops.

## Privacy, authentication, integrity and non-repudiation
- **Privacy:** the message body is encrypted with a symmetric cipher using a random content key.
- **Authentication and integrity:** a hash of the message is computed and protected (MAC or signature), so changes and forgeries are detectable.
- **Non-repudiation:** a digital signature with the sender's private key proves the sender created the message, since the sender cannot deny a private-key operation.
- A sender needs the receiver's public key for privacy; the receiver needs the sender's public key to verify a signature.

## PEM (Privacy Enhanced Mail)
PEM was an early IETF standard for secure email.
- **Encryption:** a random message key encrypts the content, and the key is encrypted with the recipient's public key (DES content encryption, RSA key exchange in the original specification).
- **Source authentication and integrity protection:** an MD2/MD5 digest is signed with the sender's private key (RSA).
- **Message formats:** an encapsulated header block with fields such as `Proc-Type` and `DEK-Info`, followed by base64-encoded content; messages can be `ENCRYPTED`, `SIGNED` or both.
- PEM depends on a strict, hierarchical certificate infrastructure, which limited its adoption.

## S/MIME (Secure/Multipurpose Internet Mail Extensions)
S/MIME secures MIME bodies and is built into most mail clients.
- **Messages:** uses CMS (PKCS#7-style) structures; signed data, enveloped data, and combinations for signed-and-encrypted messages; supports attachment encryption.
- **Differences from PEM:** MIME-aware (protects any content type), flexible algorithms, and relies on a looser PKI with X.509 certificates rather than PEM's rigid hierarchy.
**Exam tip:** S/MIME is MIME-based and X.509-based; PEM is text-based with a strict PKI.

## PGP (Pretty Good Privacy)
PGP is a widely used hybrid email system.
- **Encoding:** symmetric encryption (originally IDEA, later AES/CAST) for the message, public-key encryption (RSA, ElGamal, ECDH) for the session key, and base64 ("ASCII armour") for transport.
- **Certificates and key revocation:** keys are self-certified with signatures from other users in a web of trust; revocation certificates mark a key as invalid after compromise.
- **Anomalies:** ambiguous key ownership, private-key loss, no central authority, and the risk of trusting the wrong signing path.
- **Object formats:** message, detached signature, signed message, private key, public key and compressed objects.
- PGP separates signing and encryption, so a message can be signed, encrypted, or both.

## Quick self-check
1. Why is email security end-to-end rather than hop-by-hop? *The message crosses many untrusted store-and-forward servers before reaching the receiver.*
2. Which component provides non-repudiation in secure email? *A digital signature made with the sender's private key.*
3. How does S/MIME differ from PEM in infrastructure? *S/MIME uses a flexible X.509 PKI and MIME content, while PEM required a strict hierarchical certificate scheme and text-only messages.*
