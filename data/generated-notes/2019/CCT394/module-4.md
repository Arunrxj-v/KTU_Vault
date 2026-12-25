# Wireless And Email Security (CCT394) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module focuses on email security: how mail is delivered, the main threats against it, the sender-authentication mechanisms SPF, DKIM, and DMARC, and the end-to-end encryption options PGP and S/MIME, plus organisational defences.

## Email architecture and threats

- Mail User Agent (client) → Mail Submission Agent → Mail Transfer Agent (MTA) → recipient's MTA → Mail Delivery Agent → client, using SMTP, IMAP, or POP.
- Threats: phishing, spoofed senders, malicious attachments, business email compromise, spam, and links to credential-harvesting sites.
- SMTP has no built-in authentication or encryption, though STARTTLS protects transport hop by hop.

**Exam tip:** Distinguish transport encryption (TLS between servers) from end-to-end protection (PGP/S/MIME).

## SPF

- Sender Policy Framework publishes which IP addresses may send mail for a domain, as TXT records.
- Receiving servers check the sending IP against the record and return pass, fail, softfail, or neutral.
- Limits: SPF breaks on forwarding and does not protect the visible From header or message content.
- Keep the record under the 10-DNS-lookup limit.

## DKIM

- DomainKeys Identified Mail signs selected headers and the body with a domain key.
- The verifier fetches the public key from DNS and checks the signature.
- It provides integrity and domain authentication, and survives forwarding better than SPF.
- Keys must be managed and rotated; a weak or leaked key undermines trust.

## DMARC

- DMARC builds on SPF/DKIM with an alignment check against the From domain and a published policy (`none`, `quarantine`, or `reject`).
- Reporting addresses receive aggregate and forensic reports.
- It reduces direct domain spoofing; it does not stop look-alike or display-name tricks.
- Start with `p=none` monitoring, then tighten the policy.

**Exam tip:** SPF authenticates the envelope sender's IP; DKIM authenticates content and domain via a signature; DMARC aligns them and sets policy.

## PGP and S/MIME

- PGP (OpenPGP) uses a web-of-trust model; S/MIME uses X.509 certificates from a PKI.
- Both provide end-to-end confidentiality and signing; both depend on key distribution and user discipline.
- They protect content but not metadata such as subject lines or timing.

## Enterprise defences and user practices

- Mail gateways with spam filtering, attachment sandboxing, and link rewriting.
- Enforce DMARC, MTA-STS, and TLS reporting.
- Train users to verify requests out of band; use hardware-key MFA for accounts.
- Encrypt laptops and phones that store mail; avoid opening unexpected attachments.

## Quick self-check

1. Which record does DKIM publish? A public key in DNS.
2. What does DMARC alignment require? SPF or DKIM must match the From domain.
3. Does TLS between mail servers give end-to-end confidentiality? No, it protects only individual hops.
