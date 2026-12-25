# Computer Communication (EC407) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers application-layer protocols and services, security at the application, transport and network layers, and routing - forwarding concepts, algorithms and protocols including MPLS.

## Application Layer Protocols
- **DNS:** hierarchical name-to-IP resolution using resource records and root/TLD/authoritative servers.
- **Telnet:** remote login over TCP port 23 (plaintext).
- **SMTP:** electronic mail transfer between mail servers; **POP3** retrieves mail from a server.
- **FTP:** file transfer with separate control and data connections.
- **WWW and HTTP:** request/response protocol for web resources; stateless with methods such as GET and POST.
- **MIME:** extends mail to support multimedia content types.
- **SNMP:** monitors and manages network devices through an agent/manager model and MIB.

## Security at Different Layers
- **Application layer (e-mail):** PGP provides end-to-end confidentiality, authentication and digital signatures; S/MIME is the standard-based alternative using certificates.
- **Transport layer:** SSL/TLS sits above TCP and offers encryption, integrity and authentication; HTTPS is HTTP over TLS.
- **Network layer:** IPSec secures IP packets using AH (authentication) and ESP (encryption), in transport or tunnel mode.
Core concepts: symmetric and asymmetric encryption, hash functions, digital signatures and certificates.

## Routing: Concepts and Algorithms
- **Routing vs forwarding:** routing builds the table (control plane); forwarding moves a packet (data plane).
- **Static routing:** manually configured, no overhead, but no adaptation.
- **Dynamic routing:** protocols exchange information and adapt to topology changes.
- **Distance vector routing:** each router advertises its distance vector to neighbours and updates by the Bellman-Ford equation; slow convergence can cause count-to-infinity (split horizon and poison reverse mitigate it).
- **Link state routing:** routers flood link-state advertisements and each runs Dijkstra's algorithm on the topology. Dijkstra repeatedly selects the unvisited node with the smallest tentative distance and relaxes its neighbours, giving O(n²) or O(n log n) implementations.

## Routing Protocols and MPLS
- **RIP:** distance-vector, hop count metric, maximum 15 hops.
- **OSPF:** link-state interior gateway protocol; areas, cost metric based on bandwidth, fast convergence.
- **BGP:** path-vector exterior gateway protocol between autonomous systems, using policy-based path selection.
- **MPLS:** label-switched forwarding; packets are assigned labels that routers use for fast lookup, supporting traffic engineering, VPNs and QoS.
**Exam tip:** be ready to run Dijkstra on a small graph and show the distance vector update.

## Quick self-check
1. What port does DNS use? - UDP/TCP port 53.
2. Which IPSec protocol provides encryption? - ESP (Encapsulating Security Payload).
3. What metric does RIP use? - Hop count, with a maximum of 15.
