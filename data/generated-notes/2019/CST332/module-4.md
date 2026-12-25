# Foundations Of Security In Computing (CST332) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from mathematics to practical security: the threat-vulnerability-control model, attacks delivered through browsers, the web and email, and program security covering non-malicious coding oversights and malware.

## Threats, Vulnerabilities and Controls
Computer security protects the confidentiality, integrity and availability (CIA) of assets.
- **Threat** - a potential cause of harm (an attacker, a natural event).
- **Vulnerability** - a weakness that a threat can exploit (unpatched software, weak passwords).
- **Control (countermeasure)** - a safeguard that removes or reduces the risk: preventive, detective or corrective; technical, administrative or physical.
Risk is often described as likelihood × impact. A threat without a vulnerability causes no harm.
**Exam tip:** Questions often ask you to classify a given item (e.g. "SQL injection" is a threat/attack technique, "unvalidated input" the vulnerability, "parameterized queries" the control).

## Browser Attack Types
The browser is a large attack surface because it renders untrusted content.
- **Drive-by downloads** - malicious content installs software without user intent.
- **Malicious extensions/plugins** - add-ons with excessive privileges.
- **Cross-site scripting (XSS)** - injected scripts run in a trusted site's origin.
- **Cross-site request forgery (CSRF)** - the browser is tricked into sending authenticated requests.
- **Clickjacking** - invisible frames capture clicks.
- **Man-in-the-browser** - malware intercepts traffic inside the browser.
Defences: updates, sandboxing, content security policy, disabling unnecessary plugins.

## Web Attacks Targeting Users
- **Phishing** - fake sites or messages harvest credentials.
- **Pharming** - DNS or hosts manipulation redirects users to fake sites.
- **Session hijacking** - stealing cookies/tokens.
- **SQL injection and XSS** - server-side and client-side flaws that harm users' data.
- **Malicious advertisements (malvertising)** - poisoned ad networks.
Defences: HTTPS with certificate validation, multi-factor authentication, input validation, user awareness.

## Email Attack Types
- **Phishing and spear phishing** (targeted, personalised).
- **Malware attachments** and malicious links.
- **Spam** as the delivery channel.
- **Spoofing** of sender addresses, and business email compromise (BEC) requesting fraudulent transfers.
Defences: SPF/DKIM/DMARC, attachment scanning, sandboxing links, user training, out-of-band verification of money requests.

## Program Security: Non-Malicious Oversights
Honest bugs create exploitable weaknesses:
- Buffer overflows (unchecked input length overwrites adjacent memory).
- Integer overflow and off-by-one errors.
- Improper input validation and missing authentication checks.
- Race conditions and time-of-check-to-time-of-use (TOCTOU) flaws.
- Insecure defaults, hard-coded secrets and poor error handling.
Defences: safe languages, bounds checking, code review, static analysis, fuzzing, tests.

## Malware
Malicious software categories:
- **Virus** - attaches to a host program and spreads with it.
- **Worm** - self-propagates across networks without a host.
- **Trojan horse** - disguises itself as useful software.
- **Ransomware** - encrypts data and demands payment.
- **Spyware/keylogger** - collects information covertly.
- **Rootkit** - hides the attacker's presence.
- **Botnet agent** - enrols the machine into a remotely controlled network.
Defences: antivirus/EDR, patching, least privilege, backups, network monitoring. Malware is often polymorphic, so signature detection is combined with behavioural detection.

## Quick self-check
1. Distinguish threat, vulnerability and control. - Threat: potential harm; vulnerability: exploitable weakness; control: safeguard reducing risk.
2. What is the difference between a virus and a worm? - A virus needs a host program to spread; a worm propagates on its own.
3. Name a defence against phishing. - Multi-factor authentication plus user training and email authentication (DMARC).
