# Wireless And Email Security (CCT394) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module extends wireless security beyond Wi-Fi to personal-area and cellular networks: Bluetooth, mobile operating systems, GSM/UMTS/LTE/5G, GPRS, and the WAP security layer WTLS.

## Bluetooth security

- Pairing establishes a shared link key; older pairing modes were vulnerable to eavesdropping and MITM.
- Attacks: bluesnarfing (data theft), bluebugging (control), and bluejacking (unsolicited messages).
- Secure Simple Pairing with numeric comparison, keeping devices non-discoverable, and updating firmware reduce risk.
- Use Bluetooth only when needed and remove old pairings.

## Mobile operating system security

- Android and iOS use sandboxed apps, permission models, code signing, and encrypted storage.
- Risks: malicious or over-privileged apps, rooting/jailbreaking, insecure third-party stores, and out-of-date OS versions.
- Enterprise controls: MDM/MAM, containerisation, remote wipe, and policy enforcement.
- Users should review app permissions and enable screen locks.

**Exam tip:** Compare app sandboxing and the permission model as the primary defences.

## Cellular network security: GSM, UMTS, LTE, 5G

- GSM: authentication with A3/A8 and encryption A5; known weaknesses include lack of network authentication and weak ciphers.
- UMTS: mutual authentication and stronger KASUMI-based encryption.
- LTE: improved cryptography and integrity, though IMSI catchers and downgrade attacks remain concerns.
- 5G: stronger encryption, subscriber identity concealment (SUCI), and network slicing security.
- All generations still rely on the operator's trust; end-to-end encryption belongs at the application layer.

## GPRS and WAP/WTLS

- GPRS adds packet data to GSM; early GEA ciphers had weaknesses, and always-on IP exposure increased attack surface.
- WTLS protects WAP traffic but terminates at the WAP gateway, creating a plaintext gap unless end-to-end TLS is used.
- Prefer HTTPS and VPNs over trusting operator gateways.

## Mobile hotspots and public Wi-Fi

- A phone hotspot inherits the phone's security; use WPA3 or WPA2 with a strong passphrase.
- Public Wi-Fi is untrusted: use HTTPS, a VPN when appropriate, and disable auto-join.
- Captive portals can be spoofed, so verify the network name and avoid entering sensitive credentials.

## Quick self-check

1. Which layer protects your message end to end on mobile? The application layer (e.g., TLS/HTTPS).
2. What is bluebugging? Taking control of a Bluetooth-enabled device.
3. Why is WTLS not end-to-end? It ends at the WAP gateway, where content may be decrypted.
