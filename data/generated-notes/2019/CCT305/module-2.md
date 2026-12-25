# Systems & Network Security (CCT305) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module examines core network-layer operation and the security implications of each protocol: addressing and subnetting, address translation, ARP, and DHCP. Understanding normal behaviour is essential for spotting attacks such as spoofing and rogue services.

## Subnetting

**Past KTU question:** Explain the concept of subnetting.

- Subnetting divides a network into smaller logical networks by borrowing bits from the host portion of an IP address.
- A subnet mask (or CIDR prefix) defines network and host bits: /24 = 255.255.255.0.
- Example: 192.168.1.0/24 split into /26 gives four subnets of 64 addresses each (.0, .64, .128, .192), with 62 usable hosts per subnet.
- Benefits: reduced broadcast domains, simpler management, and traffic isolation.

**Exam tip:** Usable hosts = 2^(host bits) − 2 (network and broadcast addresses excluded).

## Network Address Translation (NAT)

**Past KTU question:** Explain the concept of Network Address Translation (NAT) and describe its primary functions.

- NAT rewrites source or destination IP addresses as packets cross a router boundary.
- Primary functions: conserve public IPv4 addresses, allow many internal hosts to share one public address (with PAT), and hide internal topology.
- It keeps a translation table mapping internal sockets to external ones.
- Limitations: it breaks end-to-end connectivity and complicates some protocols; it is not a security boundary by itself.

## ARP

**Past KTU question:** Explain the steps involved in the Address Resolution Protocol (ARP) when a host needs to communicate with another host on the same network.

1. The sender checks its ARP cache for the destination IP.
2. If absent, it broadcasts "Who has IP X? Tell MAC Y".
3. The owner replies unicast with its MAC address.
4. The sender caches the mapping and sends frames to that MAC.

- ARP has no authentication, so ARP spoofing can enable man-in-the-middle attacks; mitigation includes static entries, Dynamic ARP Inspection, and port security.

## DHCP

**Past KTU question:** Explain the working of DHCP (Dynamic Host Configuration Protocol) with a neat diagram.

DHCP assigns IP configuration automatically using the DORA exchange:

1. Discover - client broadcasts on UDP 67.
2. Offer - server proposes an address and options.
3. Request - client asks for the offered address.
4. Acknowledge - server confirms the lease.

- Leases have durations; relay agents forward requests across subnets.
- Security risks: rogue DHCP servers and starvation attacks; use DHCP snooping and port security.
- Diagram: client → server: Discover; server → client: Offer; client → server: Request; server → client: ACK.

## Quick self-check

1. How many usable hosts are in a /26? 62.
2. What makes ARP spoofable? It has no authentication mechanism.
3. Name the four DHCP messages. Discover, Offer, Request, Acknowledge.
