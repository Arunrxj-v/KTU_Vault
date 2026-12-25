# Computer Communication (EC407) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces how data moves between computers: transmission modes, switching techniques, network structures and the layered models (OSI and TCP/IP) that organise communication functions.

## Transmission Modes
- **Serial transmission:** bits travel one after another on a single line; cheap for long distance but slower per wire.
- **Parallel transmission:** several bits travel simultaneously on separate lines; fast for short distances but suffers skew and crosstalk.
- **Asynchronous transmission:** each character is framed with start/stop bits; the receiver resynchronises per character, so timing is loose but overhead is high.
- **Synchronous transmission:** sender and receiver share a clock and send long blocks with no per-character framing; efficient at high speed.
- **Simplex:** one direction only.
- **Half duplex:** both directions, but one at a time.
- **Full duplex:** both directions simultaneously (two channels or echo cancellation). **Exam tip:** distinguish synchronous vs asynchronous clearly; it is a common short question.

## Switching
- **Circuit switching:** a dedicated physical path is set up before communication and held for the whole call; predictable delay, but wasteful when the path is idle (traditional telephony).
- **Packet switching:** messages are broken into packets that share links and are stored and forwarded; efficient and robust, but variable delay can cause jitter and reordering. Datagram service treats each packet independently; virtual circuits establish a logical path first.
Comparison points: setup delay, resource utilisation, delay guarantee and reliability.

## Networks: Criteria, Structures and Categories
**Network criteria** are performance (throughput, transit time, response time), reliability (accuracy, uptime) and security.
**Physical structures:** point-to-point links connect exactly two devices; multipoint links share one medium among many.
**Topologies:** bus, star, ring, mesh, tree and hybrid - each differs in cost, fault tolerance and ease of expansion.
**Categories:** PAN, LAN (office/building), MAN (city) and WAN (country/global). **Interconnection of networks** creates an internetwork (internet) - a collection of networks joined by routers.

## Network Models: Layered Tasks, OSI and TCP/IP
Layering divides communication into tasks, each layer serving the one above and using the one below.
The **OSI model** has seven layers:
1. Physical - bits over a medium.
2. Data link - frames, error and flow control, MAC.
3. Network - logical addressing and routing.
4. Transport - end-to-end delivery, segmentation, reliability.
5. Session - dialogue establishment and management.
6. Presentation - translation, encryption and compression.
7. Application - user services.
The **TCP/IP protocol suite** has four practical layers: network access (link), internet (IP), transport (TCP/UDP) and application. **Exam tip:** map OSI layers to TCP/IP and name one protocol per layer.

## Quick self-check
1. Which transmission mode allows simultaneous two-way communication? - Full duplex.
2. What is the main advantage of packet switching? - Efficient sharing of links without holding a dedicated path.
3. Name the OSI layers in order from bottom to top. - Physical, data link, network, transport, session, presentation, application.
