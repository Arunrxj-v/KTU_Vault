# BASIC CONCEPTS IN COMPUTER NETWORKS (PBCCT304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
The transport layer provides process-to-process communication between hosts. This module covers multiplexing and demultiplexing, the principles of reliable data transfer and end-to-end flow control, the two main transport protocols TCP and UDP, and the principal application-layer protocols: HTTP/HTTPS, FTP, SMTP with S/MIME, DNS and peer-to-peer file sharing.

## Introduction to the Transport Layer
- Provides end-to-end, process-to-process delivery rather than host-to-host delivery.
- Services include reliable or unreliable delivery, flow control, congestion control and error recovery.
- Port numbers identify processes; the socket pair (IP address, port) identifies an endpoint.

## Multiplexing and Demultiplexing
- Multiplexing at the sender: data from several sockets is wrapped with port numbers and handed to IP.
- Demultiplexing at the receiver: the port number selects the correct socket.
- Connectionless demux (UDP) uses only the destination port; connection-oriented demux (TCP) uses the 4-tuple (source IP, source port, destination IP, destination port).

**Exam tip:** Be able to contrast destination-port-only demux with 4-tuple demux.

## Principles of Reliable Data Transfer
- Progression of designs: rdt1.0 (perfect channel) → rdt2.0 (bit errors, ACK/NAK) → rdt2.2 (NAK-free, sequence numbers) → rdt3.0 (lossy channel, timers).
- The alternating-bit protocol keeps one packet outstanding.
- Pipelining raises utilization: Go-Back-N and Selective Repeat.
- Checksums detect corruption, sequence numbers detect duplicates, and timers detect loss.

**Exam tip:** Trace the rdt3.0 state diagram - the alternating-bit protocol with timer is commonly asked.

## End-to-End Flow Control Mechanisms
- Sliding window with a receiver-advertised window (TCP's rwnd) prevents the sender from overflowing the receiver.
- Stop-and-wait is the trivial window-1 case; larger windows keep the pipe full.
- Flow control is end-to-end; congestion control is network-wide (slow start, congestion avoidance).

## Connection-Oriented Transport: TCP
- Header includes source/destination ports (16 bits), sequence and acknowledgement numbers, flags (SYN, FIN, RST, PSH, URG), window, checksum.
- Connection setup: three-way handshake (SYN, SYN-ACK, ACK); teardown: FIN/ACK exchange.
- Reliability: cumulative ACKs, retransmission on timeout (RTT estimated by Jacobson/Karels), fast retransmit after three duplicate ACKs.
- Flow control uses the receive window; congestion control uses slow start, AIMD and fast recovery.

## Connectionless Transport: UDP
- 8-byte header: source port, destination port, length, checksum - minimal overhead.
- No connection setup, reliability, ordering or congestion control; it sends datagrams immediately.
- Used by DNS, DHCP, VoIP, streaming and TFTP, where low latency matters more than loss.

## Application Layer Protocols
### HTTP and HTTPS
- HTTP is a request/response text protocol over TCP port 80; methods include GET, POST and HEAD; it is stateless (cookies add state) and HTTP/1.1 keeps connections persistent.
- HTTPS is HTTP carried over TLS on port 443, adding confidentiality, integrity and server authentication.

### FTP
- File transfer over TCP: a persistent control connection on port 21 and a separate data connection (active port 20, or passive negotiated). Commands include USER, PASS, RETR, STOR.

### SMTP and S/MIME
- SMTP pushes mail from client to server and between servers over TCP (port 25; 587/465 with authentication/TLS); envelope commands are HELO, MAIL FROM, RCPT TO, DATA.
- Mail is retrieved with POP3 (110) or IMAP (143).
- S/MIME secures mail bodies with encryption and digital signatures using MIME content types and X.509 certificates.

### DNS
- A distributed hierarchical database: root → top-level domain → authoritative servers, with recursive and iterative resolution.
- Resource records: A, AAAA, MX, CNAME, NS; normally UDP port 53 (TCP for large responses); caching is bounded by TTL.

### Peer-to-Peer File Sharing
- Architectures evolved from Napster (centralized index) to Gnutella (flooding) and BitTorrent (tracker plus chunk exchange with tit-for-tat).
- P2P scales distribution with the number of users but is hard to police and secure.

## Quick self-check
1. What identifies a TCP connection at the receiver? - The 4-tuple (source IP, source port, destination IP, destination port).
2. Which transport protocol does DNS normally use, and on which port? - UDP, port 53.
3. What is the purpose of TCP's three-way handshake? - To establish the connection and synchronize sequence numbers.
