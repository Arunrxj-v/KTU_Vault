# Secure Mobile Application Development (CCT292) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module addresses deployment in mobile cloud computing: the meaning of MCC and how it differs from cloud computing, mobile network architectures (WLAN, WAN, cellular), the techniques MCC builds on (virtualization, parallel programming, distributed storage), its architecture, security challenges and deployment best practices. It ends with the 2014 iCloud hack.

## Mobile cloud computing concepts
- MCC = mobile computing + cloud computing: the data processing and storage happen in the cloud while the mobile device is the thin client over wireless links.
- Benefits: battery saving, elastic storage, scalability, rich services, and device independence.
- **Cloud vs mobile cloud:** cloud computing serves general clients over the Internet with high bandwidth and stable power; mobile cloud adds mobility, wireless variability, constrained devices and context awareness (location, sensors).
- Big-data and AI services increasingly make MCC the backend of mobile apps.

## Mobile computing architecture
- **Wireless LAN (WLAN):** Wi-Fi, short range, high bandwidth, hotspots and enterprise networks; 802.11 family.
- **WAN:** wide-area links and the Internet backbone connecting clouds and networks.
- **Cellular networks:** 3G/4G/5G, macro cells, handover, metered data and variable latency; radio access, core network, and roaming.
- Mobile IP and TCP behaviour over wireless: higher latency, packet loss and mobility management.
- The architecture is layered: device → radio access → core network → Internet → cloud data centre.

## Techniques for mobile cloud
- **Virtualization:** hypervisors and containers isolate workloads, enable multi-tenancy, and allow elastic scaling (VMs, containers, serverless).
- **Parallel programming:** MapReduce, GPU/accelerator computing, and parallelism frameworks process large workloads across nodes.
- **Distributed storage:** replication, sharding, consistent hashing and eventual consistency give durability and scale (HDFS, object stores, NoSQL).
- Offloading decisions balance energy, latency and privacy: computation offloading can save battery but adds network delay.

## MCC architecture
- Layers: mobile device/client, wireless network, cloud service layer (IaaS/PaaS/SaaS), and the data centre infrastructure.
- Components include context managers, offloading engines, service discovery, and synchronization middleware.
- Design choices: thin vs thick client, offline-first with sync, caching, and edge/fog computing to reduce latency.

## Security challenges in mobile cloud
- Data exposure over untrusted networks (interception, rogue access points, MITM).
- Weak authentication and session management; token leakage on devices.
- Cloud-side: multi-tenancy isolation, misconfigured storage buckets, insecure APIs, insider threats, and data residency/compliance.
- Device-side: malware, rooted devices, insecure local storage, and lost/stolen devices.
- Threats to availability: DoS, network outages, vendor lock-in.

## Best practices for secure deployment
- TLS everywhere with certificate pinning where appropriate; strong authentication (MFA, OAuth 2.0/OpenID Connect).
- Encrypt data at rest and in transit; keep keys in Keystore/HSM; minimize data collected.
- Server-side authorization checks, input validation, rate limiting; secure API design.
- Keep SDKs and dependencies patched, run threat modelling and penetration tests, monitor and log, and have incident response and backup plans.

## Case study: iCloud hack (2014)
- Celebrity photos were stolen from iCloud accounts through weak passwords, password reuse, and abuse of account-recovery and "Find My iPhone" features, plus inadequate rate limiting.
- Cloud-side failures: authentication and recovery design, not a single code flaw; multi-factor authentication was not enforced.
- Lessons: enforce MFA, rate-limit login attempts, secure account recovery, encrypt backups end to end, and inform users - all core MCC deployment practices.

## Quick self-check
1. One key difference between cloud and mobile cloud computing? Mobility and wireless variability with constrained devices.
2. What does virtualization contribute to MCC? Isolation, elasticity and multi-tenancy of cloud workloads.
3. What lesson from the iCloud hack applies to app developers? Enforce strong authentication and rate limiting, and protect backups with encryption.
