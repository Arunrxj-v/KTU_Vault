# Computer Networks (CST303) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module goes inside the Internet layer: the IP protocol and addressing, the support protocols ICMP, ARP, RARP, BOOTP and DHCP, the routing protocols OSPF and BGP, multicasting, and the transition to IPv6 with ICMPv6.

## IP Protocol (IPv4)
IP is a connectionless, best-effort datagram service - no guarantees of delivery, ordering or error reporting.
- **Header fields:** version, IHL, type of service/DSCP, total length, identification, flags, fragment offset, TTL, protocol, header checksum, source and destination address, options.
- Fragmentation and reassembly: a datagram larger than the MTU is split; the identification and offset fields allow reassembly.
- TTL limits loops; the header checksum covers only the header.
- Encapsulated in link-layer frames; carries TCP/UDP/ICMP above.

## IP Addresses
- 32-bit addresses, written dotted decimal (e.g. 192.168.1.10).
- Historically classful: A (/8), B (/16), C (/24), D multicast, E reserved.
- Now classless (CIDR): an address plus prefix length, e.g. 10.0.0.0/8; a subnet mask identifies the network and host parts.
- Special addresses: 127.0.0.0/8 loopback, private ranges (10/8, 172.16/12, 192.168/16), 0.0.0.0, broadcast addresses.
- Subnetting divides a network into smaller ones; supernetting aggregates them.
- NAT lets many private hosts share one public address, at the cost of end-to-end transparency.

**Exam tip:** Practise subnetting - given 192.168.10.0/26, list usable hosts and broadcast address.

## ICMP, ARP, RARP, BOOTP, DHCP
- **ICMP (Internet Control Message Protocol):** error and diagnostic messages carried inside IP - destination unreachable, time exceeded, echo request/reply (used by `ping`), redirect. It reports; it does not repair.
- **ARP (Address Resolution Protocol):** maps an IP address to a link-layer MAC address by broadcasting "who has IP X?" and caching the reply.
- **RARP (Reverse ARP):** the opposite - a diskless host asks for its own IP address given its MAC; superseded by BOOTP/DHCP.
- **BOOTP (Bootstrap Protocol):** static, per-host configuration (IP, gateway, server) from a server - requires a table of MAC-to-configuration mappings.
- **DHCP (Dynamic Host Configuration Protocol):** extends BOOTP with dynamic lease allocation - discover → offer → request → ack - plus options (DNS, default gateway, lease time). Relies on relays to cross subnets.

## OSPF (Open Shortest Path First)
An intradomain (interior) link-state routing protocol for IP:
- Each router floods link-state advertisements; all routers build the same topology database and run Dijkstra.
- Hierarchical: the AS is divided into **areas** (area 0 is the backbone) to limit flooding and table size.
- Supports equal-cost multipath, authentication, and multiple metrics (bandwidth-based costs).
- Messages: HELLO, database description, link-state request/update/ack.
- Faster convergence and no count-to-infinity compared to RIP.

## BGP (Border Gateway Protocol)
The interdomain (exterior) routing protocol between autonomous systems:
- Path-vector protocol: an advertisement carries the full AS path, which both prevents loops and provides reachability.
- Policy-based rather than shortest-path: ASes choose routes by commercial and administrative policy (e.g. prefer customers over peers), not just hop count.
- Runs over TCP (port 179); eBGP between ASes, iBGP inside one.
- Sessions exchange UPDATE messages with prefix, AS path, next hop and attributes.

## Internet Multicasting and IPv6
- **Internet multicasting:** class D addresses (224.0.0.0/4), IGMP for group membership, DVMRP/PIM for routing; used by streaming media and conferencing.
- **IPv6:** 128-bit addresses in eight hex groups (e.g. 2001:db8::1), fixed 40-byte header with extension headers, no router fragmentation (path MTU discovery), flow labels, built-in autoconfiguration (SLAAC), and simpler processing. Transition mechanisms: dual stack, tunnelling, translation.
- **ICMPv6:** combines ICMP functions with neighbour discovery (solicitation/advertisement), router discovery, and duplicate address detection - it replaces ARP's role.

## Quick self-check
1. **What does ARP resolve?** - IP address → MAC address on the local link.
2. **Why is BGP called a path-vector protocol?** - Advertisements carry the complete list of ASes on the path, which detects loops and supports policy decisions.
3. **For 192.168.10.0/26, what are the usable hosts?** - Mask 255.255.255.192 → network .0, broadcast .63, usable .1-.62 (62 hosts).
