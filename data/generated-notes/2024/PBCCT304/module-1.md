# BASIC CONCEPTS IN COMPUTER NETWORKS (PBCCT304) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces what computer networks are, how they evolved and how they are classified. It then examines layered network design through service interfaces, service primitives and the OSI and TCP/IP reference models, and closes with the quality-of-service metrics used to measure packet-switched network performance.

## History of Computer Networks and the Internet
- The ARPANET (1969) was the first packet-switching network, connecting universities and proving that data could be split into packets routed independently.
- TCP/IP (Cerf and Kahn, 1970s-80s) let dissimilar networks interconnect - the "network of networks" that became the Internet.
- The World Wide Web (Berners-Lee, 1989-91) brought hypertext to a mass audience; Ethernet LANs and later Wi-Fi extended connectivity to homes and mobile devices.
- Each generation shifted use: research terminals, then email and file sharing, then the web and cloud.

**Exam tip:** Be ready to name milestones (ARPANET, TCP/IP, WWW) and explain what each contributed, rather than memorizing dates alone.

## Types of Networks
- PAN (Personal Area Network): a few metres, e.g., Bluetooth between a phone and a headset.
- LAN (Local Area Network): a single building or campus, high speed and privately owned (Ethernet, Wi-Fi).
- MAN (Metropolitan Area Network): spans a city, often cable TV or municipal networks.
- WAN (Wide Area Network): country scale, built on leased lines or public infrastructure; the Internet is the largest WAN.

**Exam tip:** Classify networks by scale and ownership - that, not just distance, distinguishes a LAN from a WAN.

## Client-Server and Peer-to-Peer Architecture
- Client-server: dedicated servers provide services (web, mail, database) and clients request them. Centralized administration and security, but server bottleneck and cost.
- Peer-to-peer (P2P): every host acts as both client and server; capacity grows with participants (BitTorrent). Harder to manage and secure.
- Hybrid models exist, e.g., BitTorrent trackers combined with peer exchange.

## Design Issues for the Layers: Interface and Service
- A layer offers a *service* to the layer above through an *interface* (service access points).
- A service describes what a layer does, not how - implementations stay hidden (information hiding).
- Issues recurring in every layer: addressing, error control, flow control, multiplexing, fragmentation and routing.
- Connection-oriented service (like a phone call) versus connectionless service (like a postcard).

## Service Primitives
A service is specified by primitives; for connection-oriented service:
- CONNECT.request / CONNECT.indication / CONNECT.response / CONNECT.confirm
- DATA.request / DATA.indication
- DISCONNECT.request / DISCONNECT.indication

**Exam tip:** The four-phase connect handshake (request → indication → response → confirm) is a favourite short-answer question.

## Reference Models: OSI and TCP/IP
- OSI (7 layers): Physical, Data Link, Network, Transport, Session, Presentation, Application - a teaching model that was never widely implemented.
- TCP/IP (4 layers): Link (network access), Internet, Transport, Application - the pragmatic model the Internet actually uses.
- Mapping: OSI Session and Presentation collapse into TCP/IP Application; OSI Data Link and Physical map to the TCP/IP Link layer.
- OSI is protocol-independent and prescriptive; TCP/IP was built around working protocols.

**Exam tip:** Draw both stacks side by side with mapping arrows - a common 6-mark question.

## Quality of Service Metrics
For packet-switched networks:
- **Throughput**: bits per second actually delivered, limited by the bottleneck link.
- **Delay (latency)**: processing + queueing + transmission + propagation; propagation delay = distance / speed in the medium.
- **Packet loss**: packets dropped when buffers overflow or due to corruption; expressed as a loss rate.
- **Jitter**: variation in delay between consecutive packets; harmful to voice and video, which use a play-out buffer.

Example: an 8 Mbit file over a 1 Mbit/s link needs 8 s of transmission time plus propagation delay.

**Exam tip:** Know the four delay components and how each is computed.

## Quick self-check
1. Which architectural model centralizes resources on dedicated hosts? - Client-server (peers serve each other in P2P).
2. Name the four phases of a connection-establishment primitive sequence. - Request, indication, response, confirm.
3. Which QoS metric most damages real-time voice, and what mitigates it? - Jitter; a play-out buffer.
