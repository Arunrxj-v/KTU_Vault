# Cyber Forensics (CCT304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the legal and security context of cyber forensics - cybercrime types, protections, the IT Act, and investigation of email and social media - plus anti-forensics, the techniques used to defeat investigation, and how they are detected.

## Cyber security: cybercrimes and their types
Cybercrime is a criminal act involving computers or networks, either as target or tool. Types include hacking, data theft, identity fraud, phishing, ransomware and malware distribution, cyberstalking and harassment, online financial fraud, child exploitation, and DDoS attacks. Motivations range from profit and activism to espionage and vandalism.

## Cyber security steps to protect ICT and prevent misuse of the internet
Protective measures include strong authentication and access control, patching and vulnerability management, network segmentation and firewalls, encryption, endpoint protection, backups, monitoring and logging, user awareness training, and incident response plans. Regulation, law enforcement and international cooperation complement technical controls.

## IT Act 2000 and amendments
India's Information Technology Act, 2000 provides the legal framework for electronic records, digital signatures, and cyber offences, with sections on unauthorised access, damage, identity theft, publishing obscene material, and data protection. The 2008 amendment added offences such as cheating by personation and cyber terrorism, strengthened interception provisions, and defined intermediaries' responsibilities. Investigators must follow its admissibility and procedure requirements.

## Email and social media investigations
Email investigation examines headers (Received chains, sender IP, Message-ID), body content, attachments, and server logs to trace origin and authenticate messages; forged headers and spoofing must be detected. Social media investigation collects profiles, posts, messages, metadata and IP logs, respecting platform terms and legal process (subpoenas, preservation requests), while documenting evidence with screenshots and hashes.

## Cyber technology: technological, governance, judicial and legal aspects
Cyber forensics operates within technological realities, organisational governance, judicial expectations of reliability, and legal constraints (privacy, warrants, admissibility). Evidence must be authentic, complete, reliable and legally obtained; expert witnesses must explain their methods in plain terms.

## Cyber-attack frameworks: MITRE framework
The MITRE ATT&CK framework catalogues adversary tactics (why) and techniques (how) - initial access, execution, persistence, privilege escalation, credential access, exfiltration, impact - mapped from real incidents. Investigators use it to structure findings, identify gaps in coverage, and communicate with threat-intelligence teams.

## Cryptocurrency
Cryptocurrency investigations trace blockchain transactions: wallets, transaction graphs, exchanges with KYC records, mixers and bridges complicate attribution. Investigators combine chain analysis with device evidence and exchange requests.

## Anti-forensics
Anti-forensics denotes methods that impair the availability, integrity or usefulness of evidence. They include data hiding, wiping, trail obfuscation, encryption, and attacks on forensic tools or processes.

## Anti-forensic practices: data wiping and shredding, data remanence, degaussing
Wiping overwrites data (single- or multi-pass) and shredding destroys media physically; data remanence is residual data left after deletion or overwrite. Degaussing uses a strong magnetic field to erase magnetic media (ineffective for SSDs and optical discs). Case studies: USB Oblivion (clears USB device traces from the Windows registry) and Eraser (secure overwrite utility).

## Trail obfuscation: spoofing, data modification, timestamp modification, encryption
Attackers spoof IP addresses, MAC addresses or user agents; modify or delete logs and files; alter timestamps (timestomping); and encrypt data or communications. Case studies: Timestamp (a tool for altering file times) and VeraCrypt (full-disk encryption). Investigators counter this with memory capture, external logs, hash verification, and timeline anomaly analysis.

## Anti-forensics detection techniques
Detection looks for inconsistencies: timestamp anomalies (MAC times that contradict each other), registry traces of wiping tools, gaps in logs, SSD TRIM effects, residual artefacts in slack space, and known tool signatures. Corroborating multiple sources and validating with hashes are the best defences.

## Quick self-check
1. What is data remanence? Residual data left on media after deletion or overwrite.
2. Why is degaussing ineffective on SSDs? SSDs store data in flash memory cells, not magnetic domains.
3. How can timestamp manipulation be detected? By comparing creation, modification and access times for impossible orderings or inconsistencies with other artefacts.
