# BASIC CONCEPTS IN COMPUTER NETWORKS (PBCCT304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
The network layer delivers packets across links and heterogeneous networks. This module covers the devices that operate at different layers, network-layer protocols and addressing (virtual circuits, IPv4 CIDR, IPv6, NAT, firewalls, VPNs), the two classic routing algorithms, and the Internet's routing protocols RIP, OSPF and BGP.

## Networking Devices: Bridges, Routers, Gateways
- Bridge: a data link layer relay that forwards frames between LAN segments using MAC addresses; transparent bridges learn a forwarding table and spanning tree prevents loops.
- Router: a network layer device that forwards packets by IP destination using a routing table; it connects dissimilar networks and blocks broadcasts.
- Gateway: connects systems with different protocols or architectures and performs protocol conversion. In everyday usage the "default gateway" is the router exiting a subnet.

**Exam tip:** Distinguish gateway as protocol converter from the everyday "default gateway" router.

## Network Layer Protocols: Virtual Circuits and Datagrams
- Virtual circuit: a path is established before data flows; packets carry a short VC identifier; routers keep per-connection state; delivery is in order (ATM, X.25).
- Datagram: every packet carries the full destination address and is routed independently; packets may arrive out of order; no setup (as in IP).
- Trade-off: virtual circuits simplify forwarding but make setup and state harder; datagrams are robust and scalable but leave ordering to transport.

## Principles of Routing
- Routing is finding paths; forwarding is moving each packet along the chosen path.
- A routing table maps a destination prefix to a next hop; algorithms fill the table.
- Common metrics: hop count, delay, bandwidth, cost; desirable properties: correctness, simplicity, robustness, fairness, optimality.

## IPv4 CIDR
- IPv4 addresses are 32 bits, written dotted-decimal; prefix notation is a.b.c.d/n.
- CIDR removes the old class system and allows arbitrary prefix lengths; longest-prefix match is used when forwarding.
- Example: 192.168.1.0/24 has 256 addresses and 254 usable hosts (network and broadcast excluded).
- Subnetting example: a /24 split into /26 blocks yields 4 subnets of 64 addresses each.

**Exam tip:** "How many hosts in a /n" is a near-certain question: usable hosts = 2^(32−n) − 2.

## IPv6
- 128-bit addresses in hexadecimal with :: compression of zero groups; huge address space ending IPv4 exhaustion.
- Fixed 40-byte base header with extension headers; no header checksum; routers do not fragment (the source does).
- Simpler router processing, flow labels and stateless address autoconfiguration.

## Network Address Translation, Firewalls and VPNs
- NAT: private addresses (10/8, 172.16/12, 192.168/16) are translated at the network border; conserves IPv4 space but breaks end-to-end addressing.
- Firewall: filters traffic by header fields or connection state - packet filters, stateful inspection, or application proxies.
- VPN: a secure tunnel (IPsec, TLS) carrying private traffic over the public Internet, providing confidentiality, integrity and authentication.

## Routing Algorithms: Link-State and Distance Vector
- Distance vector (Bellman-Ford): each router knows only its neighbours and exchanges its whole table; suffers count-to-infinity, mitigated by split horizon with poison reverse.
- Link state (Dijkstra): each router floods link-state advertisements, builds a complete topology map and computes shortest paths; more memory/CPU but faster convergence.
- Example: Dijkstra grows a shortest-path tree from the source, always adding the cheapest unvisited node.

**Exam tip:** Run Dijkstra on a small graph and compare DV with LS in a table - a classic 6-mark question.

## Routing on the Internet: RIP, OSPF and BGP
- RIP: distance vector, hop-count metric (maximum 15), updates every 30 s - simple but slow to converge.
- OSPF: link state, intra-AS, organized into areas, bandwidth-based cost, multicast updates and fast convergence.
- BGP: path vector, inter-AS between autonomous systems, policy driven, runs over TCP port 179 - the Internet's inter-domain glue.

**Exam tip:** Match protocol to algorithm and scope: RIP = DV/intra-AS, OSPF = LS/intra-AS, BGP = path vector/inter-AS.

## Quick self-check
1. How many usable host addresses does an IPv4 /27 have? - 30 (2^5 − 2).
2. Which routing algorithm suffers from the count-to-infinity problem? - Distance vector.
3. Which protocol exchanges routes between autonomous systems? - BGP.
