# Advanced Computer Networks (221ECS006) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module rebuilds the networking foundation for the course. It revisits layered models, addressing, routing and QoS, then introduces MPLS, security controls, VPNs and data center networks.

## OSI and TCP/IP models
The **OSI model** is a seven-layer reference architecture: Physical, Data Link, Network, Transport, Session, Presentation, Application. The **TCP/IP model** condenses it into four practical layers: Network Access, Internet, Transport, Application.
- OSI is a reference model; TCP/IP is the implemented stack.
- Each layer serves the one above and uses the one below; encapsulation adds headers at every step.
- Mapping: Ethernet → link; IP/ICMP → Internet; TCP/UDP → transport; HTTP/DNS → application.
**Exam tip:** Be ready to map a protocol or device (switch, router, firewall) to its layer.

## IP addressing and subnetting
IPv4 addresses are 32-bit dotted-decimal numbers split into network and host parts by a subnet mask (CIDR /n); IPv6 uses 128 bits.
- Usable hosts = 2^(32-n) - 2 (network and broadcast addresses are reserved).
- Example: 192.168.10.0/24 → 256 addresses, 254 usable, range .1-.254, broadcast .255.
**Exam tip:** Practise finding network address, broadcast address and host range from an arbitrary IP/prefix.

## Routing protocols: RIP, OSPF, BGP
- **RIP** - distance-vector, metric = hop count (max 15), updates over UDP 520; simple but slow to converge.
- **OSPF** - link-state, floods LSAs, runs Dijkstra SPF, uses areas and cost; an interior gateway protocol.
- **BGP** - path-vector, connects autonomous systems, exchanges AS paths over TCP 179; policy-driven inter-domain routing.
**Exam tip:** Compare interior vs exterior and distance-vector vs link-state - a favourite short question.

## QoS in IP networks
- **RED (Random Early Detection):** queue management at routers. Between minimum and maximum average-queue thresholds it drops arriving packets with increasing probability, signalling TCP to slow down early and avoiding global synchronization and tail-drop bursts.
- **RSVP:** signalling that reserves bandwidth and buffers along a path - the basis of Integrated Services.
- **RTP:** real-time media transport over UDP, adding sequence numbers, timestamps and payload types.
**Exam tip:** RED is congestion *avoidance*, RSVP is *signalling*, RTP is *media transport* - keep the roles separate.

## MPLS
MPLS forwards packets using short fixed-length **labels** instead of longest-prefix IP lookup.
- Edge routers push a label for a forwarding equivalence class; core routers swap labels; the egress router pops it.
- A label-switched path (LSP) is a pre-established tunnel used for traffic engineering, fast reroute and Layer-3 VPNs.
- Labels can be stacked, nesting services such as a VPN label under a transport label.
**Exam tip:** Explain push/swap/pop plus one advantage.

## Network security basics: firewalls, ACLs and NAT
- **Firewall:** filters traffic between zones; stateless filters inspect each packet, stateful firewalls track connections.
- **ACL:** ordered permit/deny rules on an interface; standard matches source only, extended matches source, destination, protocol and port. First match wins.
- **NAT:** rewrites addresses/ports at a boundary. SNAT changes source, DNAT destination, PAT multiplexes hosts over one public IP. It conserves IPv4 space but is not security by itself.
**Exam tip:** Explain NAT table entries (inside local/global, outside local/global).

## Virtual Private Networks
A VPN is a private encrypted tunnel over a public network.
- **Site-to-site** connects networks via gateways; **remote-access** connects users.
- Technologies: IPsec (AH integrity, ESP encryption, IKE key exchange), SSL/TLS VPNs, MPLS Layer-3 VPNs.
- Design factors: encryption, authentication, endpoints, latency, split tunnelling.
**Exam tip:** Compare IPsec transport mode (payload protected) with tunnel mode (whole packet protected).

## Overview of Data Center Networks
- Components: servers and racks, top-of-rack switches, aggregation/core switches, load balancers, storage fabrics.
- Classic designs are multi-tier; modern **spine-leaf** connects every leaf to every spine for uniform latency and easy east-west scaling.
- Traffic is dominated by east-west (server-to-server) flows, unlike north-south Internet traffic.
**Exam tip:** Justify spine-leaf: predictable latency, full bisection bandwidth, simple scale-out.

## Quick self-check
1. **Which TCP/IP layer carries IP?** The Internet layer.
2. **What does RED do?** Drops packets probabilistically before queues fill, avoiding global TCP synchronization.
3. **What metric and transport does BGP use?** Path-vector with AS paths over TCP 179.
