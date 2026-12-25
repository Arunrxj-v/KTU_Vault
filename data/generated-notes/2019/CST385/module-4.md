# Client Server Systems (CST385) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module is about operating and supporting client/server systems: the service qualities administrators must deliver, software distribution and performance management, remote system management protocols, security, and LAN management issues.

## Services and Support
- **System administration:** user and group management, configuration, patching, backup and restore, log review, and capacity planning.
- **Availability:** the fraction of time a service is usable, often expressed in "nines" (99.9% ≈ 8.8 hours downtime per year). Achieved with redundancy, monitoring and failover.
- **Reliability:** the probability of correct operation over a period; measured by MTBF and improved by eliminating single points of failure.
- **Scalability:** the ability to handle growth by scaling up (bigger server) or scaling out (more servers), ideally with near-linear gains.
- **Observability:** logs, metrics and traces that let operators understand the internal state from outside; essential for detecting and diagnosing incidents.
- **Agility:** the ability to change and deploy quickly and safely, supported by automation and version control.
- **Serviceability:** how easily a system can be repaired, upgraded or replaced - modular hardware, clear diagnostics, and hot-swap components.

**Exam tip:** Distinguish availability from reliability: a reliable system rarely fails, an available system is usable when needed (even if it fails and recovers quickly).

## Software Distribution
- Getting the right version to the right machines: installers, package managers (MSI, apt, yum), disk imaging, and application virtualization.
- Use version control, staged rollout (test → pilot → production), checksums/signatures, and rollback plans.
- Centralized update servers save bandwidth and give an audit trail; automation removes configuration drift.

## Performance and Capacity
- Monitor response time, throughput, utilization and error rate; identify the bottleneck (CPU, memory, disk I/O, network, database locks).
- Baseline normal behavior so anomalies are visible; load-test before release.
- Tune in order: fix the biggest constraint first, then re-measure; avoid premature optimization.

## Network Management
- Functions from the FCAPS model: fault, configuration, accounting, performance and security management.
- Tools: SNMP polling and traps, syslog, NetFlow, uptime monitors, configuration management databases.
- Centralized monitoring and alerting reduce mean time to detect and repair.

## Remote Systems Management
- **RDP (Remote Desktop Protocol):** graphical remote session to Windows desktops/servers, with clipboard and device redirection; encrypt it and restrict access.
- **Telnet:** an old text protocol with plaintext transmission - avoid it, or use only on isolated, trusted networks.
- **SSH (Secure Shell):** encrypted remote shell, file transfer (SCP/SFTP), and port forwarding; use key-based authentication, disable root login, and keep it patched.
- Other tools: VNC, remote agents, IPMI for out-of-band hardware management, and configuration-management agents (Ansible, Puppet).

## Security
- Goals: confidentiality, integrity and availability (CIA), plus authentication, authorization and accounting.
- Controls: firewalls, network segmentation, least privilege, strong authentication (MFA), encryption in transit and at rest, patching, and intrusion detection.
- Client/server adds exposure: every open service is an attack surface; validate all input on the server; never trust the client.
- Backup and incident response plans are part of security, not an afterthought.

## LAN and Network Management Issues
- Addressing and naming (DHCP, DNS), VLAN design, and subnet planning.
- Congestion, broadcast storms, and noisy-neighbor problems.
- Switch/router configuration consistency and firmware management.
- Wireless security (WPA2/WPA3), rogue access points, and guest isolation.
- Cabling and physical security; documentation of the network inventory.

## Quick self-check
1. What does observability add beyond simple monitoring? - It lets you infer internal state from logs, metrics and traces, so you can diagnose unknown failures, not just check known signals.
2. Why should Telnet be avoided? - It sends credentials and data in plaintext.
3. What is the difference between scale-up and scale-out? - Scale-up adds power to one machine; scale-out adds more machines.

*Note: the supplied syllabus extract ends at the start of Module 5; this module covers the support and management topics that are fully present.*
