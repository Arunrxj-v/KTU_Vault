# Introduction To Mobile Computing (CST415) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module examines how a moving node stays reachable: addressing, Mobile IP, transport behaviour over wireless links, and routing in mobile ad hoc networks.

## Mobile IP
Mobile IP keeps a node's identity stable while its point of attachment changes.

Definitions: a **home network** owns the node's permanent **home address**; a **home agent** forwards packets while the node is away; a **foreign agent** (or the node itself) provides a **care-of address** in the visited network.

- Packets sent to the home address are tunnelled by the home agent to the care-of address.
- **Binding updates** tell the home agent the current location.
- Triangular routing through the home agent adds latency; route optimisation can reduce it.

**Exam tip:** Draw home agent, foreign agent, and care-of address - a small correct diagram earns easy marks.

## Addressing and mobility management
- DHCP assigns addresses dynamically.
- Location management separates *location update* (reporting position) from *paging* (finding a node on demand).
- Link-level handoff (radio association) differs from network-level mobility (reachability across subnets).

## Transport protocols over wireless
TCP assumes loss means congestion, but wireless links also drop packets because of errors, fading, and handoffs. TCP can therefore shrink its window unnecessarily.

Mitigations:
- **Indirect TCP:** split the connection at the base station.
- **Snooping TCP:** the base station caches and retransmits locally.
- **Modern transports:** SCTP, QUIC, and multipath or link-aware variants.

## Wireless application protocol
WAP is a layered stack (WAE, WSP, WTP, WTLS) designed for constrained devices and gateways. A WAP gateway bridges to the web and adapts content. It is largely historical but illustrates gateway-based adaptation.

## Mobile ad hoc networks (MANETs)
Nodes form a network without infrastructure and forward packets for each other.

- **Proactive routing** (e.g. DSDV) maintains routes continuously.
- **Reactive routing** (AODV, DSR) discovers routes on demand.
- **Hybrid schemes** combine both.
- Challenges: changing topology, limited energy, and securing forwarding.

## Quick self-check
1. What is a care-of address? - The temporary address a mobile node uses in a visited network.
2. Why can TCP behave poorly over wireless links? - It interprets non-congestion losses as congestion and reduces its window.
3. Proactive versus reactive routing? - Proactive keeps routes continuously; reactive discovers them on demand.
