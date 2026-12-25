# Network Security (CST394) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module looks at security for wireless LANs and for the network perimeter. It covers the architecture and services of IEEE 802.11, the security evolution from WEP to WPA2 and the 802.11i framework, the Wireless Application Protocol, and the different kinds of firewall used to control traffic into a network.

## IEEE 802.11 wireless LAN: components and architecture
802.11 defines wireless local-area networking.
- **Network components:** stations (STA), access points (AP), the distribution system (DS), basic service sets (BSS) and extended service sets (ESS).
- **Architectural model:** infrastructure mode (stations talk through an AP) and ad-hoc mode (stations talk directly, an IBSS).
- **Services:** association, disassociation, reassociation, authentication, deauthentication, distribution, integration, MSDU delivery, and privacy.
**Exam tip:** Distinguish the SS (station) services, which occur at the station, from DS (distribution system) services.

## IEEE 802.11i wireless LAN security
802.11i (WPA2) is the standard framework for robust WLAN security.
- **Services:** authentication, access control, confidentiality, integrity and key management.
- **Phases of operation:** (1) discovery and capability negotiation, (2) the 802.1X authentication phase, (3) key management via a four-way handshake, (4) the secure data phase using CCMP/AES.
- It uses 802.1X with an authentication server (RADIUS) and replaces the weak WEP design.

## WEP, WPA and WPA2
- **WEP (Wired Equivalent Privacy):** RC4 with a short IV and CRC-32 checksum; weak key management and IV reuse allow attacks, so it does not provide real security.
- **WPA (Wi-Fi Protected Access):** an interim fix using TKIP (per-packet keys, a stronger MIC) and 802.1X authentication; still based on RC4.
- **WPA2:** full 802.11i with AES-CCMP, providing stronger encryption and integrity.
**Exam tip:** Remember the progression WEP (RC4, static keys) → WPA (TKIP) → WPA2 (AES-CCMP) and the attack that broke WEP (IV reuse plus CRC weaknesses).

## Wireless Application Protocol (WAP)
WAP was designed for constrained mobile devices.
- **Services:** a microbrowser environment, wireless telephony integration, and a push service.
- **Protocol architecture:** a WAP gateway bridges the mobile network and the Internet; the stack includes WAE (application environment), WSP (session), WTP (transaction), WTLS (security, TLS-like), WDP (transport) and bearer layers such as GSM.
- WTLS provides confidentiality and integrity over the air; the gateway translates between WTLS and TLS, which is a security consideration.
- WAP has largely been superseded by HTML over mobile data, but its layered design is still a standard exam topic.

## Firewalls
A firewall sits between a trusted network and an untrusted one.
- **Need:** to enforce an access control policy, block unwanted traffic, log activity and protect internal services.
- **Packet filters:** inspect individual IP/TCP/UDP headers (address, port, flags) and accept or drop each packet; stateless filters cannot track connections.
- **Circuit-level firewalls:** monitor TCP handshakes and permit sessions without inspecting application content (e.g. SOCKS).
- **Application-layer firewalls:** act as a proxy, understanding the application protocol (HTTP, SMTP) and enforcing content-aware policy, at a higher cost.
**Exam tip:** Compare packet filters (fast, coarse), circuit-level (session-aware), and application-layer (content-aware, slow but thorough).

## Quick self-check
1. What is the core weakness of WEP? *IV reuse with a weak checksum and static keys, which allows key recovery.*
2. Which encryption does WPA2 use? *AES with CCMP.*
3. How does a stateful packet filter differ from a stateless one? *It tracks connection state, so it can admit reply packets belonging to an allowed session.*
