# Wireless And Email Security (CCT394) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module introduces wireless security: the threat landscape created by broadcasting over open air, the basic cryptographic mechanisms used to protect wireless traffic, and the security objectives that wireless systems must meet.

## Why wireless is different

- Communication is broadcast, so anyone in range can capture frames.
- Physical boundaries do not protect the network; range may extend outside a building.
- Devices are often mobile, lost, or unpatched.
- Common threats: eavesdropping, injection, rogue access points, denial of service, and device theft.

**Exam tip:** Contrast with wired networks - wireless removes the physical access barrier but still needs authentication and encryption.

## Radio fundamentals and their security impact

- Wi-Fi uses the 2.4 GHz and 5/6 GHz bands; interference and signal spill-over affect confidentiality.
- SSIDs identify networks but are not secret; hiding them is not security.
- MAC addresses can be spoofed, so MAC filtering is only a deterrent.
- Directional antennas can extend an attacker's reach.

## Authentication and encryption concepts

- Authentication verifies the device or user; encryption protects content.
- Symmetric ciphers (AES) protect bulk data; key distribution is the hard problem.
- Pre-shared keys (PSK) suit homes; enterprise authentication uses 802.1X with EAP and a RADIUS server.
- Integrity checks (MIC) prevent frame tampering and replay.

**Exam tip:** Know the difference between PSK and 802.1X/EAP models.

## Security objectives for wireless networks

- Confidentiality: only authorised parties read traffic.
- Integrity: frames cannot be modified undetected.
- Availability: the network resists jamming and DoS.
- Authentication and access control: only approved devices join.
- Non-repudiation and accounting: activity can be attributed and logged.

## Operational considerations

- Inventory radio devices, disable unused radios, and change default credentials on every access point.
- Monitor for unauthorised APs and unusual client behaviour.
- Keep firmware updated, as wireless drivers and access points have had serious vulnerabilities.
- Train users not to join open networks without a VPN or HTTPS.

## Quick self-check

1. Why is hiding an SSID not security? The SSID is still visible in management frames and can be discovered easily.
2. What does 802.1X provide? Port-based network access control with centralised authentication.
3. Name two wireless threats. Eavesdropping and rogue access points.
