# Advanced Computer Networks (221ECS006) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from Layer-2 switching fundamentals to modern data center fabrics. It covers VLANs and inter-VLAN routing, the spanning-tree family and its guard features, then compares traditional and modern data center architectures and their design trade-offs.

## Data link layer switching and VLANs
A switch learns source MAC addresses into a forwarding table and forwards only to the relevant port, which separates collision domains. A **VLAN** is a logical LAN implemented on switches: it creates separate broadcast domains even on shared hardware.
- 802.1Q inserts a 4-byte tag (VLAN ID) into the Ethernet frame; access ports belong to one VLAN, trunk ports carry several tagged VLANs.
- Inter-VLAN routing is needed because VLANs are isolated Layer-2 domains: use router-on-a-stick subinterfaces or Layer-3 switch SVIs (switched virtual interfaces).
- Benefits: segmentation, security, reduced broadcast traffic, flexible topology.
**Exam tip:** Explain why two hosts in different VLANs cannot communicate without a Layer-3 device, and name both routing options.

## Spanning Tree Protocol: STP, RSTP, MSTP
**STP (IEEE 802.1D)** prevents Layer-2 loops by building a loop-free tree. Switches elect one root bridge (lowest bridge ID), then each switch selects a root port, each segment a designated port, and blocks the rest. BPDUs carry topology information; convergence takes roughly 30-50 seconds.
**RSTP (IEEE 802.1w)** speeds convergence with new port roles (alternate, backup), edge ports, and the proposal/agreement handshake; states collapse to discarding, learning and forwarding.
**MSTP (IEEE 802.1s)** maps groups of VLANs to multiple spanning-tree instances (MSTIs), allowing different topologies for load sharing while using one common instance.
**Exam tip:** Memorise STP port states (blocking, listening, learning, forwarding) and RSTP's three-state equivalent - a frequent 3-mark question.

## STP enhancements: BPDU Guard, Root Guard, Loop Guard
- **BPDU Guard:** on a port with PortFast, receiving any BPDU shuts the port down (err-disabled); protects against rogue switches connected to access ports.
- **Root Guard:** on ports facing other switches, refuses superior BPDUs so a downstream device cannot become root bridge, preserving the intended topology.
- **Loop Guard:** if BPDUs stop arriving on a non-designated port, it blocks the port instead of letting it move to forwarding, preventing loops caused by unidirectional links.
**Exam tip:** Match each guard to its failure scenario - rogue BPDU, root takeover, lost BPDUs - rather than defining them vaguely.

## Data Center Network Architectures
**Traditional data center design** is hierarchical: access (ToR), aggregation and core. It is easy to understand but suffers oversubscription, east-west bottlenecks and reliance on spanning tree, which blocks half the links.
**Modern designs** replaced it with **spine-leaf (Clos) networks**: every leaf switch connects to every spine, servers attach to leaves, and routing/ECMP keeps all paths active with predictable latency and easy scale-out.
**Ethernet fabrics and TRILL:** TRILL (Transparent Interconnection of Lots of Links) uses IS-IS to route frames at Layer 2 over RBridges, providing multipath forwarding without STP; VXLAN achieves similar flexibility by encapsulating Layer-2 frames in UDP over an IP underlay.
**Exam tip:** Explain how Clos/spine-leaf removes STP's limitation - all links stay active because forwarding is routed with equal-cost multipath.

## Data center design considerations
- **Scalability:** scale-out (more leaf/spine switches) rather than scale-up; oversubscription ratio = downstream capacity / upstream capacity.
- **Redundancy:** duplicate power feeds, devices, links and paths so no single failure disconnects a server.
- **Latency:** fewer hops, short cables and non-blocking fabric reduce server-to-server delay; buffer size matters for bursts.
- Secondary concerns include security segmentation, manageability, power/cooling and cost.
**Exam tip:** Be ready to define oversubscription ratio and give an example (e.g., 3:1 means hosts can send 3 Gbps for every 1 Gbps uplink).

## Quick self-check
1. **What is a trunk port?** A switch port that carries multiple VLANs using 802.1Q tags.
2. **What does MSTP map VLANs onto?** Multiple spanning-tree instances (MSTIs), one per group of VLANs.
3. **Why does a spine-leaf fabric use ECMP?** Because many equal-cost paths exist from each leaf to each destination through different spines.
