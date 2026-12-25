# Network Security (CST394) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module studies authentication and secure-channel protocols: Kerberos for key distribution inside a network, public key infrastructure for managing public keys, the special requirements of real-time communication, and IPSec for protecting IP traffic. It connects the concepts of Module 1 to working protocols.

## Kerberos v4
Kerberos is a trusted-third-party authentication service (from MIT, based on the Needham–Schroeder protocol) that uses tickets and symmetric keys.
- **Configuration:** an authentication server (AS), a ticket-granting server (TGS), and principals (clients and services), each sharing a secret key with the KDC.
- **Authentication:** the client authenticates to the AS and receives a ticket-granting ticket (TGT); the TGS issues service tickets; the client presents the ticket plus an authenticator to the service.
- **Encryption:** DES-based symmetric encryption; session keys protect client–service traffic.
- **Message formats:** the Ticket (server, client, validity, client address, session key, encrypted under the server key), the Authenticator (client id, timestamp, checksum), and the KRB_AS_REQ/REP, KRB_TGS_REQ/REP and KRB_AP_REQ/REP exchanges.
**Exam tip:** Kerberos needs roughly synchronised clocks – replay protection depends on timestamps.

## Kerberos v5
Kerberos v5 (RFC 4120) is the improved, widely deployed version.
- **Cryptographic algorithms:** supports negotiated encryption types (for example DES, AES and HMAC-based integrity checks) instead of being tied to DES, and allows public-key extensions.
- **Message formats:** the same AS/TGS/AP exchange (AS-REQ/AS-REP, TGS-REQ/TGS-REP, AP-REQ/AP-REP), but encoded in ASN.1 DER with explicit realms, forwardable/proxiable tickets and renewal options.
- v5 also fixes replay and padding weaknesses of v4 and adds multi-realm support.

## Public key infrastructure (PKI)
PKI manages public keys and X.509 certificates so that parties can trust keys belonging to entities they have never met.
- Components: certificate authority (CA), registration authority, certificate repository and revocation service.
- **Trust models:** hierarchical (a single root CA), web of trust (as in PGP), and hybrid or bridge models.
- **Revocation:** certificate revocation lists (CRLs) and online status checking (OCSP); reasons include key compromise, superseded keys and changed affiliation.
**Exam tip:** Keep certificate expiry and revocation distinct – expiry is scheduled, revocation is an explicit decision about a still-valid certificate.

## Real-time communication security
Interactive traffic has requirements beyond ordinary message security:
- **Perfect forward secrecy (PFS):** compromise of long-term keys does not expose past session keys (for example ephemeral Diffie–Hellman).
- **Denial-of-service (DoS) protection:** cheap stateless checks, puzzles or cookies before committing expensive state.
- **Endpoint identifier hiding:** addresses and identities are hidden from eavesdroppers, often through relays or cloaking.
- **Live partner reassurance:** assurance that the peer is online and the message is fresh (nonces, timestamps) rather than a replay.
**Exam tip:** PFS protects past sessions; it does not protect the current session once its key is compromised.

## IPSec
IPSec secures IP packets at the network layer.
- **Authentication Header (AH):** provides integrity, origin authentication and anti-replay for the packet; it does not encrypt the payload.
- **Encapsulating Security Payload (ESP):** provides confidentiality plus optional authentication; it works in transport or tunnel mode.
- **Internet Key Exchange (IKE) phases:** phase 1 establishes an ISAKMP SA (main or aggressive mode); phase 2 (quick mode) negotiates the IPSec SAs for AH/ESP using the phase-1 key.
**Exam tip:** AH authenticates the outer IP header as well, while ESP protects the payload but not the outer header.

## Quick self-check
1. Which ticket does a Kerberos client present to the TGS? *The ticket-granting ticket (TGT).*
2. Which IPSec protocol provides encryption? *ESP (Encapsulating Security Payload).*
3. What does perfect forward secrecy guarantee? *Past session keys stay secret even if long-term keys are later compromised.*
