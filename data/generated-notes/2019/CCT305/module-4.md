# Systems & Network Security (CCT305) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module addresses host security for Windows and Linux systems: malware protection, patching, password hygiene, hardening, physical security, backups, and when to re-evaluate a system's security posture.

## Protecting against malware on Windows

**Past KTU question:** Explain the protection mechanisms against malcode in a Windows workstation.

- Antivirus/EDR with real-time scanning and behavioural detection.
- Exploit mitigations: ASLR, DEP, Control Flow Guard.
- User Account Control (UAC) and least-privilege accounts.
- Windows Firewall, SmartScreen, and reputation-based download blocking.
- Timely patching, application allow-listing, and safe browsing habits.

## System upgrades and patches

**Past KTU question:** Explain the different types of system upgrades and patches with suitable examples.

- Hotfix: a small fix for a specific bug (e.g., a Windows KB update).
- Security patch: closes a vulnerability, often urgent.
- Service pack / cumulative update: a tested bundle of fixes.
- Feature update / major upgrade: new functionality and kernel changes (e.g., Windows 10 → 11, Ubuntu LTS upgrade).
- Best practice: test before wide deployment, keep backups, and patch regularly.

## Password security

**Past KTU question:** What measures should be followed to create and maintain secure passwords in Windows systems?

- Use long passphrases; avoid reuse and personal information.
- Enable multi-factor authentication.
- Use a password manager and never store passwords in plaintext.
- Configure account lockout, minimum length, and history policies; audit privileged accounts.
- Prefer Windows Hello or smart cards where available.

**Exam tip:** Length beats complexity; MFA beats both.

## Linux hardening

**Past KTU question:** Explain the process of Linux system hardening and its importance in maintaining security.

- Install only needed packages and disable unused services.
- Keep the kernel and packages updated; use unattended security updates.
- Configure a firewall (ufw/nftables) with default-deny inbound.
- Use sudo with least privilege, disable direct root login, and prefer SSH keys.
- Enable SELinux or AppArmor, audit logs, and file-integrity monitoring.
- Hardening reduces the attack surface and limits damage after a compromise.

## Physical security and backups

**Past KTU question:** Discuss the best practices for maintaining the physical security of a Linux system. Highlight the importance of backups and operating Linux securely.

- Lock and monitor server rooms; control access; use BIOS/UEFI passwords and secure boot.
- Encrypt disks (LUKS) to protect data if hardware is stolen.
- Follow the 3-2-1 backup rule: three copies, two media, one off-site.
- Test restores regularly; an untested backup is a hope, not a plan.
- Operating securely means patching, least privilege, monitoring, and documented recovery.

## When to re-evaluate security posture

**Past KTU question:** List any four appropriate times when the security posture of a Windows system should be re-evaluated.

- After a security patch or major upgrade.
- After installing new software or changing configuration.
- After a personnel change or lost device.
- After any suspected incident or alert.
- Following a network change or compliance audit.

## Quick self-check

1. Name two Windows exploit mitigations. ASLR and DEP.
2. What is the 3-2-1 backup rule? Three copies, two media types, one off-site.
3. Why is a tested restore important? Backups can be corrupt; only a restore proves recovery works.
