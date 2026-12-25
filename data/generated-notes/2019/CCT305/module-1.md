# Systems & Network Security (CCT305) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces the vocabulary of security: what an attack is, the types of attacks, the CIA triad, the distinction between privacy and security, how attackers target users, and how penetration testing verifies defences.

## What is an attack?

**Past KTU question:** What do you understand by the term attack? Mention the different types of attacks.

An attack is any action that compromises the confidentiality, integrity, or availability of a system or its information.

- Passive attacks: eavesdropping, traffic analysis, capture of credentials.
- Active attacks: masquerade, replay, message modification, denial of service.
- Implementation attacks: malware, phishing, password guessing, man-in-the-middle.

**Exam tip:** Classify by goal (interception, modification, fabrication, interruption) as well as by activity.

## Privacy and security

**Past KTU question:** What is meant by Privacy and Security?

- Security protects systems and data from unauthorised access, modification, or destruction.
- Privacy is the individual's control over personal information - what is collected, used, and shared.
- They overlap: encryption supports both. But a privacy breach can occur through legitimate access (misuse), without any security breach.

## The CIA triad and steganography

**Past KTU question:** Explain how confidentiality, integrity and availability are related to steganography?

- Confidentiality: information is hidden from unauthorised parties.
- Integrity: information is accurate and unaltered.
- Availability: information is accessible when needed.
- Steganography hides the existence of a message inside a cover medium, supporting confidentiality. Its cover file's integrity matters, and it cannot guarantee availability. Watermarking, a related technique, supports integrity and authenticity.

## Attacker methods targeting users

**Past KTU question:** Explain the common methods employed by attackers to target users.

- Social engineering: pretexting, impersonation, urgency and authority cues.
- Phishing and smishing: fake messages and websites that harvest credentials.
- Malicious attachments and drive-by downloads.
- Credential stuffing using leaked and reused passwords.
- Mitigations: user awareness, multi-factor authentication, patching, and least privilege.

## Penetration testing phases

**Past KTU question:** Explain the different phases of penetration testing.

1. Reconnaissance (footprinting, OSINT).
2. Scanning and enumeration of hosts, ports, and services.
3. Vulnerability analysis.
4. Exploitation.
5. Post-exploitation and privilege escalation.
6. Reporting and remediation.

- Engagements may be black-box, grey-box, or white-box, and must be authorised in writing.

## Quick self-check

1. Difference between passive and active attack? Passive observes without altering systems; active alters or disrupts them.
2. Which CIA property does steganography mainly support? Confidentiality.
3. Name two penetration testing phases. Reconnaissance and exploitation.
