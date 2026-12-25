# Wireless And Email Security (CCT394) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module traces the evolution of Wi-Fi security from WEP to WPA3, explains enterprise authentication with 802.1X, and covers attacks against access points and the countermeasures that defend them.

## WEP

- Wired Equivalent Privacy was the original 802.11 security mechanism.
- It used RC4 with a short, reused IV and a CRC-based integrity check.
- Weaknesses: IV collisions, weak key scheduling, and no protection against replay; tools can recover keys quickly.
- It provides no meaningful security today and must not be used.

**Exam tip:** WEP's failure illustrates why encryption without proper key management and integrity is insufficient.

## WPA and WPA2

- WPA introduced TKIP as an interim fix: per-packet key mixing, sequence counters, and a message integrity code.
- WPA2 uses AES with CCMP, providing stronger encryption and integrity.
- Two modes: personal (PSK, derived via PBKDF2 from a passphrase) and enterprise (802.1X).
- WPA2 remains widely deployed but is vulnerable to offline dictionary attacks on weak passphrases and to key reinstallation (KRACK) without patches.

## WPA3

- Simultaneous Authentication of Equals (SAE) replaces the PSK handshake, resisting offline dictionary attacks.
- Forward secrecy protects past sessions if a key leaks.
- Opportunistic Wireless Encryption in open networks; 192-bit enterprise mode.
- Devices must support it, and early implementations had flaws that were patched.

## 802.1X and EAP

- 802.1X authenticates a supplicant through an authenticator (AP) to an authentication server (RADIUS).
- EAP methods include PEAP, EAP-TLS, and EAP-TTLS; server certificate validation prevents evil-twin attacks.
- Credentials are per user or device, enabling revocation and accounting.

**Exam tip:** Enterprise Wi-Fi is stronger mainly because credentials are unique and the server is authenticated.

## Rogue access points and other attacks

- Rogue AP: an unauthorised AP on the network; evil twin: an AP impersonating a legitimate SSID.
- Deauthentication attacks force reconnection and capture handshakes.
- Mitigations: WPA3 or WPA2-Enterprise, certificate validation, wireless IDS/IPS, monitoring for unknown APs, and disabling WPS.
- Bluetooth and other radios on the same device should also be hardened.

## Quick self-check

1. Why is WEP insecure? It reuses short IVs and has a weak integrity check, making key recovery easy.
2. What does SAE add in WPA3? Resistance to offline dictionary attacks and forward secrecy.
3. What stops an evil-twin AP in enterprise Wi-Fi? Validating the RADIUS server certificate.
