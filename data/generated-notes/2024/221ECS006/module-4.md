# Advanced Computer Networks (221ECS006) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers how data centers interconnect and how networks are automated. It compares DCI technologies, introduces intent-based networking and information-centric content delivery, and ends with automation tools and orchestration frameworks.

## Data Center Interconnect (DCI) technologies
DCI connects separate data centers into a coherent network.
- **VPLS (Virtual Private LAN Service):** a Layer-2 multipoint VPN over MPLS that makes remote sites appear on one Ethernet LAN; simple for customers but floods unknown traffic.
- **OTV (Overlay Transport Virtualization):** Cisco's MAC-in-IP overlay that extends Layer-2 domains across sites while keeping fault domains isolated.
- **VXLAN (Virtual Extensible LAN):** encapsulates Layer-2 frames in UDP/IP with a 24-bit VNI, supporting millions of segments over a routed underlay; widely used with EVPN control planes.
**Exam tip:** Compare them by layer of encapsulation, control plane and scalability - VXLAN's 24-bit VNI versus VLAN's 12-bit ID is a favourite point.

## DCI design and deployment considerations
- Bandwidth and latency between sites, plus cost of long-haul links.
- Redundancy: dual paths, diverse providers, failure domains.
- Stretched Layer-2 domains require care with broadcast storms, STP and ARP; prefer routed designs where possible.
- Security and encryption across untrusted transport, and orchestration/automation of provisioning.
**Exam tip:** When asked "should a service be stretched across sites?", justify with applications, latency and failure-domain arguments.

## Intent-Based Networking (IBN)
IBN translates a business intent ("allow finance users to reach the ERP app") into configuration and continuously verifies it.
- Components: intent capture and translation, automated implementation, network-wide assurance/verification.
- Relies on SDN controllers, telemetry and policy models; differs from imperative scripting.
**Exam tip:** State the closed loop of translate → activate → verify.

## Content Distribution on the Internet and ICN
Content distribution serves data efficiently to many users.
- Classic approaches: CDNs (caching replicas at the edge), DNS redirection and anycast.
- **Information-Centric Networking (ICN):** content is the primitive - named data rather than named hosts. Architectures include CCN and NDN; requests (interests) are routed toward content and responses travel back, with routers caching.
**Exam tip:** Contrast host-centric IP with content-centric ICN in one line: "where to get it" versus "what to get it".

## Content naming, routing and caching
- **Naming:** hierarchical names (e.g., /ktu/cs/notes/module1.pdf) aggregate routes and are self-verifiable through signatures.
- **Routing:** interest forwarding uses name-based tables; interests are aggregated, and data follows the reverse path (with a PIT - pending interest table).
- **Caching:** routers store popular content in-network, improving latency and reducing bandwidth; cache policy decides what and where to keep.
**Exam tip:** Explain the Interest/Data packet exchange with FIB, PIT and CS (content store) - a high-yield NDN question.

## Security in Named Data Networking
- Every data packet is signed by its producer; consumers verify the name-to-key binding, so authentic content can be cached anywhere.
- Interests are stateful: the PIT can be abused for interest flooding, cache pollution or content poisoning attacks.
- Mitigations: rate limiting, interest signatures, reputation and cache policy controls.
**Exam tip:** Note that NDN secures *content* itself, unlike IPsec which secures *channels*.

## Network automation and orchestration
- Automation applies repeatable configuration changes programmatically; orchestration coordinates many systems into a workflow.
- **Ansible:** agentless, YAML playbooks over SSH, push-based configuration management.
- **Terraform:** declarative infrastructure-as-code with providers and state files, ideal for provisioning cloud and network resources.
- **Kubernetes:** container orchestration - schedules pods, manages services and network policies; CNI plugins provide pod networking.
**Exam tip:** Distinguish configuration management (Ansible), provisioning (Terraform) and workload orchestration (Kubernetes) with one example each.

## Quick self-check
1. **What field makes VXLAN more scalable than VLAN?** The 24-bit VNI, allowing about 16 million segments.
2. **What are the three steps of IBN?** Translate intent, activate/implement it, verify/assure it continuously.
3. **Which NDN structures handle forwarding, pending requests and caching?** The FIB, PIT and Content Store.
