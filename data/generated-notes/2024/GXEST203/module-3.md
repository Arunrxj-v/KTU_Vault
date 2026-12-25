# Foundations of Computing: From Hardware Essentials to Web Design (GXEST203) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers system software (operating systems, commands and shell scripting) and computer communications (network types, topologies, addressing, security and internet services).

## Operating systems and system software
**System software** manages hardware and provides a platform for applications. An **operating system (OS)** performs process management, memory management, file systems, device management and user interfaces. Examples: Linux, Windows, macOS.

## Basic Linux and Windows commands
- Linux: `ls` (list), `cd` (change directory), `pwd` (print path), `mkdir`, `cp`, `mv`, `rm`, `cat`, `grep`, `chmod`.
- Windows (cmd/PowerShell): `dir`, `cd`, `copy`, `move`, `del`, `type`, `findstr`.
Both provide a command shell and a graphical interface.

## Shell scripting (bash)
A shell script is a text file of commands executed by bash.
```bash
#!/bin/bash
for f in *.txt; do
  echo "Processing $f"
done
```
- Variables: `name="value"`; use them as `$name`.
- Conditionals: `if [ -f file ]; then ... fi`.
- Loops: `for`, `while`; scripts are made executable with `chmod +x`.

## Computer communications: network types
- **LAN:** small area (office, campus), high speed, private.
- **MAN:** city-wide, connects LANs.
- **WAN:** wide geographic area (Internet, telecom backbone).
- **Client/server network:** dedicated servers provide services to clients.
- **Peer-to-peer (P2P):** each host acts as both client and server.

## Network topologies
- **Bus:** one shared backbone; cheap, but a break affects all.
- **Star:** all nodes to a central switch/hub; easy fault isolation, depends on the centre.
- **Ring:** nodes in a loop; orderly access.
- **Mesh:** multiple paths; robust but costly.

## IP addressing, DHCP, NAT, DNS, VPN and routers
- **IP address:** logical address of a device, IPv4 (32-bit, e.g. 192.168.1.10) or IPv6 (128-bit).
- **DHCP:** automatically assigns IP addresses, masks, gateways and DNS servers.
- **NAT:** translates private addresses to a public address for Internet access.
- **DNS:** resolves names (google.com) to IP addresses.
- **Router:** forwards packets between networks using IP.
- **VPN:** encrypted tunnel over a public network.
- **Client-server, Internet and WWW:** the Internet is the network of networks; the **WWW** is a service on it using HTTP; **web servers** (Apache, Nginx) respond to client requests.

## Network security: desktop and perimeter
- **Desktop security:** antivirus, updates, host firewall, strong passwords, least privilege.
- **Perimeter security:** firewalls, intrusion detection, gateways, DMZ.
**Exam tip:** Keep the distinction clear: desktop = host-level; perimeter = network boundary.

## Quick self-check
1. Which topology uses a central switch? — Star.
2. What does DHCP do? — Automatically assigns IP configuration.
3. What is the WWW in relation to the Internet? — A service (HTTP-based) running on the Internet.
