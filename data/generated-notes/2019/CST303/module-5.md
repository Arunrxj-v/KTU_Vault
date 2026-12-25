# Computer Networks (CST303) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the transport layer - the end-to-end service, its primitives, UDP and the details of TCP (header, connection management, retransmission, congestion control) - and then the application layer protocols that users actually interact with: FTP, DNS, email with MIME, SNMP and the World Wide Web.

## Transport Service
The transport layer provides end-to-end communication between processes on different hosts, filling the gap left by the network layer's host-to-host, best-effort service.
- Services to upper layers: connection-oriented or connectionless, reliable or unreliable, flow control, multiplexing, error detection.
- **Transport service primitives** (connection-oriented model): LISTEN, CONNECT (request/indication/response/confirm), SEND, RECEIVE, DISCONNECT.
- Addressing: a transport address is (IP address, port) - a socket endpoint.
- Unlike the network layer, transport is process-to-process, not host-to-host.

## UDP (User Datagram Protocol)
A thin, connectionless wrapper over IP:
- Header: source port, destination port, length, checksum - only 8 bytes.
- No reliability, ordering, flow control or congestion control; datagrams may be lost, duplicated or reordered.
- Fast and simple - used for DNS queries, DHCP, streaming, VoIP, games, and as the base for QUIC.
- Checksum covers a pseudo-header (IP addresses, protocol, length) plus the payload.

## TCP Overview
TCP provides a reliable, connection-oriented, byte-stream service between two endpoints:
- Full duplex, point-to-point, with flow control and congestion control.
- Sequencing and acknowledgements make the stream reliable over unreliable IP.
- Ports multiplex many connections per host; a connection is identified by the 4-tuple (source IP, source port, destination IP, destination port).

## TCP Segment Header
Fields: source port, destination port, sequence number, acknowledgement number, data offset, reserved, flags (URG, ACK, PSH, RST, SYN, FIN), window, checksum, urgent pointer, options, then payload.
- Sequence number counts bytes, not packets.
- Window advertises receive buffer space (flow control).
- Options carry MSS, window scaling, SACK, timestamps.

## Connection Establishment and Release
- **Three-way handshake:** client sends SYN(seq=x); server replies SYN-ACK(seq=y, ack=x+1); client sends ACK(y+1). Establishes both sequence bases and agrees parameters.
- **Release:** FIN/ACK in each direction (four segments) - half-close is possible; a final ACK plus TIME-WAIT (2×MSL) avoids lost-ACK confusion and old duplicates.
- **Connection management modelling:** the TCP state machine has states CLOSED, LISTEN, SYN-SENT, SYN-RECEIVED, ESTABLISHED, FIN-WAIT-1/2, CLOSE-WAIT, LAST-ACK, CLOSING, TIME-WAIT - each event (segment received, app call) triggers a transition.

**Exam tip:** Draw the full state diagram or at least the handshake/teardown exchange with sequence numbers - a standard exam question.

## TCP Retransmission Policy
TCP must retransmit lost segments without knowing exactly which were lost:
- Timeout-based: retransmission timer = RTO, computed from RTT estimates (Jacobson's algorithm) - SRTT smoothed average, RTTVAR deviation, RTO = SRTT + 4·RTTVAR with exponential backoff on repeated timeouts.
- Fast retransmit: three duplicate ACKs suggest one segment was lost - retransmit immediately without waiting for the timer.
- Selective ACK (SACK) tells the sender exactly which blocks arrived.

## TCP Congestion Control
Window-based AIMD (additive increase, multiplicative decrease):
- **Slow start:** cwnd starts small (1 MSS-ish) and doubles each RTT until the slow-start threshold.
- **Congestion avoidance:** after ssthresh, cwnd grows by one MSS per RTT (linear).
- **Loss detection:** timeout → ssthresh = cwnd/2, cwnd = 1, slow start again; three dup ACKs → fast retransmit plus fast recovery (ssthresh = cwnd/2, cwnd = ssthresh + 3).
- Effective window = min(cwnd, receiver window).
- Variants: Tahoe (no fast recovery), Reno (fast recovery), NewReno, CUBIC.

## Application Layer
- **FTP:** two TCP connections - control (port 21, commands) and data (port 20 or negotiated); supports login, directory listing, get/put; stateful.
- **DNS:** distributed hierarchical database translating names to addresses - root, TLD, authoritative servers; cached recursively; UDP port 53 (TCP for zone transfer and large responses); resource records A, AAAA, MX, CNAME, NS.
- **Electronic mail:** SMTP (push to server, port 25) for sending, POP3/IMAP for retrieval; message format RFC 822 with headers and body.
- **MIME:** extends email beyond ASCII - content types (text/image/audio/application), encoding (base64, quoted-printable), multipart messages with attachments.
- **SNMP:** manages network devices - manager/agent model, MIB objects, GET/SET/TRAP operations over UDP port 161/162.
- **WWW architectural overview:** clients (browsers) request resources by URL; HTTP over TCP (port 80/443); stateless request-response; servers may be caches, proxies; content addressed by URI; TLS secures HTTPS.

## Quick self-check
1. **Why does TCP need TIME-WAIT?** - To absorb the final ACK's possible loss and expire old duplicate segments before the same 4-tuple is reused.
2. **What triggers fast retransmit?** - Three duplicate ACKs, indicating a segment was probably lost.
3. **Which layer does the port number belong to?** - The transport layer - it addresses a process, not a host.
