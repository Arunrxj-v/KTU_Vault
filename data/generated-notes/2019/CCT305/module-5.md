# Systems & Network Security (CCT305) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers cryptography in practice - digital signatures, algorithm openness, steganography and watermarking - plus wireless security issues and the network defences that protect traffic: IPSec, WTLS, and firewalls.

## Digital signatures

**Past KTU question:** Explain the practical aspects of digital signatures?

- The signer hashes the message and encrypts the hash with a private key; anyone can verify with the public key.
- Properties: authenticity, integrity, and non-repudiation.
- Practical aspects: certificate-based public keys (PKI), trusted timestamping, revocation, and legal recognition.
- Common algorithms: RSA signatures, DSA, ECDSA, EdDSA.

## Proprietary and open-source algorithms

**Past KTU question:** Discuss the difference between proprietary and open-source algorithms.

- Proprietary algorithms are closed and controlled by a vendor; open-source algorithms are published for review.
- Open algorithms follow Kerckhoffs's principle: security rests in the key, not the secrecy of the design.
- Public scrutiny tends to find flaws faster, while proprietary designs may rely on obscurity.
- Either way, implementation quality and key management often matter more than the algorithm's origin.

## Steganography and digital watermarking

**Past KTU question:** Describe how steganography is used to hide information, giving an example. Describe the different types of digital watermarking.

- Steganography hides the existence of a message within a cover medium.
- Example: least-significant-bit embedding - replacing the low bits of image pixels with message bits, imperceptible to the eye.
- Watermarking embeds a mark about ownership or authenticity.
- Types: visible vs invisible; robust vs fragile; spatial-domain vs frequency-domain; text, image, audio, and video watermarks.

## Wireless device security issues

**Past KTU question:** What are the common device security issues in wireless networks?

- Default or weak credentials on routers and access points.
- Outdated firmware and weak encryption (WEP, WPS).
- Rogue access points and evil-twin networks.
- Open hotspots enabling interception; lost or stolen devices.

## GPRS security issues

**Past KTU question:** Discuss the major security issues in GPRS.

- Weak encryption in early GPRS (GEA algorithms) and cipher negotiation weaknesses.
- Identity and location exposure; interception over the radio link.
- IP-address reachability exposes devices to Internet attacks.
- Mitigations: VPNs, TLS at higher layers, and operator hardening.

## IPSec

**Past KTU question:** Explain the working of IP Security.

- IPSec authenticates and/or encrypts IP packets using security associations established by IKE.
- AH provides integrity and authentication; ESP provides confidentiality plus integrity.
- Transport mode protects the payload; tunnel mode protects the whole packet (used in VPNs).
- It operates at the network layer, so it protects all upper-layer traffic transparently.

## Firewalls

**Past KTU question:** Compare and contrast the different categories of firewalls.

- Packet-filtering: inspects headers; fast but stateless and limited.
- Stateful inspection: tracks connections; more secure but heavier.
- Application proxy/gateway: deep inspection at the application layer; slower.
- Next-generation firewall: adds IPS, application awareness, and TLS inspection.
- Personal/host-based: protects a single endpoint.

## WTLS

**Past KTU question:** Explain Wireless Transport Layer Security (WTLS) and the features provided by WTLS.

- WTLS is the security layer of WAP, adapted from TLS for wireless devices.
- Features: datagram support, compression, lightweight handshake, key refresh, and optional client authentication.
- Trade-offs: it terminates at the WAP gateway, so end-to-end security needs a higher layer such as HTTPS.

## Quick self-check

1. Which property do digital signatures provide that MACs do not? Non-repudiation.
2. What is LSB embedding? Hiding data in the least-significant bits of a cover file.
3. Difference between AH and ESP? AH authenticates but does not encrypt; ESP can encrypt as well.
