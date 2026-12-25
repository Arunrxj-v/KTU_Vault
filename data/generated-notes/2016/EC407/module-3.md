# Computer Communication (EC407) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the network layer - logical addressing, subnetting, supporting protocols and networking devices - and the transport layer with UDP, TCP, congestion control and quality of service.

## Network Layer: Logical Addressing
- **IPv4:** 32-bit addresses written in dotted decimal, with network and host portions. **IPv6:** 128-bit addresses in hexadecimal, with a simplified header, larger address space and flow labels.
- **ARP** maps an IP address to a MAC address on a local link; **RARP** did the reverse (now largely replaced by DHCP).
- **Subnetting:** borrowing host bits to create subnets; a mask defines the network portion.
- **Classless routing (CIDR):** prefixes like 192.168.1.0/24 replace classes and allow route aggregation.
- **ICMP:** error and query messages (e.g. ping, unreachable).
- **IGMP:** manages IPv4 multicast group membership.
- **DHCP:** dynamically assigns addresses, masks, gateways and DNS servers via discover/offer/request/ack.

## VLANs and Networking Devices
- **Hub:** physical-layer multiport repeater; one collision domain.
- **Bridge/switch:** data-link devices that learn MAC addresses and forward frames selectively; switches give one collision domain per port.
- **Router:** network-layer device connecting different networks.
- **VLAN:** logically groups switch ports into separate broadcast domains; inter-VLAN traffic needs a router or layer-3 switch.

## Transport Layer: UDP and TCP
- **UDP:** connectionless, unreliable datagram service with ports and checksum; low overhead, used for DNS, streaming and real-time traffic.
- **TCP:** connection-oriented, reliable byte stream with sequence numbers, ACKs, retransmission, flow control (window) and three-way handshake. Its header includes source/destination ports, sequence, acknowledgment, flags and window.
TCP connection management: SYN, SYN-ACK, ACK; termination uses FIN/ACK exchanges.

## Congestion Control and QoS
- **Congestion:** offered load exceeds network capacity, increasing delay and loss.
- **Congestion control:** TCP slow start (exponential growth), congestion avoidance (additive increase), fast retransmit/fast recovery; modern variants include Reno, Cubic and BBR. Explicit notification (ECN) and network policing also help.
- **Data traffic and flow characteristics:** burstiness, peak rate, average rate - described by token-bucket parameters.
- **QoS:** scheduling (FIFO, priority, weighted fair queueing), traffic shaping, admission control and differentiated services provide delay, jitter and loss guarantees.
**Exam tip:** sketch the TCP congestion window and explain slow start vs congestion avoidance.

## Quick self-check
1. Which protocol maps IP to MAC? - ARP.
2. What does a switch do that a hub does not? - It learns MAC addresses and forwards frames only to the needed port.
3. Name the phases of TCP congestion control. - Slow start, congestion avoidance, fast retransmit and recovery.
