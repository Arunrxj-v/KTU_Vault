# Computer Networks (CST303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces computer networks - why they exist, how they are built from hardware and software - and the two classic reference models, OSI and TCP/IP. It then covers the physical layer (communication modes, topologies, encoding, media) and the performance measures used to compare networks.

## Uses of Computer Networks
Networks serve three broad purposes:
- **Resource sharing:** printers, storage, compute, and data - the original motivation.
- **Communication:** email, messaging, voice and video between people.
- **Access to remote information and services:** the web, cloud applications, databases.

They also enable distributed processing and reliability (replicas), and in companies support client-server and peer-to-peer interaction.

## Network Hardware
Networks are classified by scale:
- **PAN / LAN** (room to building): Ethernet, Wi-Fi - high speed, privately owned.
- **MAN** (city): cable TV, metropolitan fibre.
- **WAN** (country/world): the Internet backbone, owned by carriers.

Transmission technology distinguishes **broadcast** links (one channel shared by many; Wi-Fi) from **point-to-point** links (many connections between pairs; leased lines). Topology and switching method further classify hardware.

## Network Software
Software is organised in **layers** - each layer offers a service to the one above and relies on the one below.
- **Protocol:** rules for message format, meaning and order between peer layers.
- **Interfaces:** how adjacent layers exchange data.
- **Service:** what a layer provides (connection-oriented or connectionless).
- Layering gives modularity, independent replacement of protocols, and standardisation.

## Reference Models: OSI and TCP/IP
**OSI (7 layers):** Physical, Data Link, Network, Transport, Session, Presentation, Application.
- Physical: bits over a medium; Data Link: frames on a link; Network: packets/routing; Transport: end-to-end segments; Session: dialogue control; Presentation: syntax, encryption, compression; Application: user services.

**TCP/IP (4-5 layers):** Network access (link), Internet, Transport, Application.
- The Internet layer uses IP; Transport uses TCP or UDP; Application holds HTTP, DNS, FTP, SMTP.

**Comparison OSI vs TCP/IP:**
- OSI has 7 layers and was a theoretical standard; TCP/IP has fewer layers and grew from ARPANET practice.
- OSI separates session and presentation; TCP/IP leaves those to the application.
- TCP/IP is the model actually deployed; OSI remains a teaching and design reference.

**Exam tip:** Draw both layer stacks side by side and state which OSI layers map to which TCP/IP layers.

## Physical Layer
- **Modes of communication:** simplex (one direction), half-duplex (both directions, one at a time), full-duplex (both at once).
- **Physical topologies:** bus, star, ring, mesh, tree, hybrid - each with tradeoffs between cost, fault tolerance and bandwidth sharing.
- **Signal encoding:** digital data as digital signals (NRZ, Manchester), analog data as digital signals (PCM sampling), digital data as analog signals (ASK, FSK, PSK, QAM).
- **Repeaters and hubs:** a repeater regenerates a weakened digital signal at the physical layer; a hub is a multi-port repeater that broadcasts to all ports.
- **Transmission media:** guided - twisted pair, coaxial cable, fibre optic; unguided - radio, microwave, infrared.

## Performance Indicators
- **Bandwidth:** capacity of a link in bits per second (maximum rate).
- **Throughput:** actual rate achieved - always ≤ bandwidth.
- **Latency (delay)** = propagation delay (distance/speed) + transmission time (size/bandwidth) + queuing delay + processing.
- **Queuing time:** waiting in buffers, grows with load.
- **Bandwidth-delay product:** bits "in the pipe" at any moment = bandwidth × round-trip/propagation delay - relevant for windows and pipelining.

**Exam tip:** Be able to compute the bandwidth-delay product and explain why it limits how much data can be outstanding.

## Quick self-check
1. **Which OSI layers are missing from TCP/IP?** - Session and Presentation - their functions are folded into the application.
2. **Throughput vs bandwidth?** - Bandwidth is the theoretical capacity; throughput is the measured rate actually delivered.
3. **What is the bandwidth-delay product?** - The number of bits that can be in transit in the link at once (bandwidth × delay).
