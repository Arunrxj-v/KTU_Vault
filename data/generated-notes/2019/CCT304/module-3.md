# Cyber Forensics (CCT304) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers live-response and post-mortem forensics on Windows and Linux, network forensics, web attack forensics, and the extension of the discipline to mobile devices and cloud environments. It emphasises volatility order, log and memory analysis, and network artefacts.

## Windows forensics - live response: data collection
Live response captures a running system before shutdown: memory, network connections, processes, users, open files and registry values. Collection must be documented, using trusted external tools.

## Locard's exchange principle
Locard's principle states that every contact leaves a trace: an offender leaves something at the scene and takes something away. In digital terms, interacting with a system leaves artefacts (logs, timestamps, memory residues), but investigators also modify the system, so changes must be minimised and recorded.

## Order of volatility
Collect the most volatile data first: CPU registers and cache, then RAM and network state, then swap/page files, then disk data, then backups and archived media.

## Volatile and non-volatile data
Volatile data (memory, caches, processes, network state) is lost at power-off; non-volatile data (disk files, registry, logs) persists. Live acquisition captures the former, dead-box analysis the latter.

## Live-response methodologies: data analysis
Live analysis includes process listings, network connections (netstat), services, scheduled tasks and user activity. Memory analysis with tools like Volatility extracts processes, connections, injected code and malware artefacts.

## Windows memory analysis
Memory analysis inspects physical memory for running processes, hidden or terminated processes, DLLs, sockets, encryption keys and injected code.

## Rootkits and rootkit detection
A rootkit hides itself and attacker activity by modifying the kernel or user-mode libraries. Detection uses cross-view comparisons (API listing vs raw memory), memory analysis and integrity checking; removal is unreliable, so reimaging is preferred.

## Linux forensics: live response, data collection and analysis
Live response collects process lists, open files (lsof), network connections, loaded modules, users, and memory. Data analysis examines logs (/var/log/auth.log, syslog, wtmp), keyword searches, user activity (.bash_history), network connections, running processes, and open file handlers.

## Log analysis and keyword searches
Logs reveal logins, privilege escalation, cron runs and restarts; timeline reconstruction correlates them with file times. Keyword searches (grep, forensic suites) locate sensitive strings, indicators of compromise or stolen data.

## The hacking top ten and reconnaissance tools
Common attacker techniques mirror OWASP-style top ten risks: injection, broken authentication, access control flaws, misconfiguration, XSS, vulnerable components and insufficient logging. Reconnaissance tools include nmap, whois, dig, and vulnerability scanners; their traces appear in web and DNS logs.

## Network forensics: the OSI model, forensic footprints, seizure and artifacts
Network forensics examines traffic and logs across the OSI layers. Forensic footprints include logs, caches, ARP tables, DNS records, and packet captures. Network devices are seized or their logs preserved; artefacts include IP/MAC pairs, session logs and payloads.

## ICMP attacks, drive-by downloads and network forensic analysis tools
ICMP can carry covert channels, tunnelling and ping floods; drive-by downloads leave browser and proxy traces. Tools include Wireshark, tcpdump and Zeek; log analysis correlates firewall, DNS and proxy records.

## Case study: Wireshark
Wireshark captures and dissects packets, supports display filters, statistics, stream reconstruction and object export. Exercises follow HTTP sessions or spot suspicious traffic.

## Web attack forensics: OWASP top ten, web attack tests, penetration testing
Web forensics examines server, application and database logs for injection, XSS, path traversal, file uploads and authentication abuse, Testing ranges from manual web attack tests to authorised, scoped penetration testing.

## Mobile device forensics and internet of anything - cloud forensics
Mobile forensics acquires data from phones (logical, file-system, physical extraction), dealing with encryption and locked screens; IoT devices extend this to embedded and sensor data. Cloud forensics faces multi-tenancy, jurisdiction and limited provider access, relying on provider logs and subscriber-side data.

## Quick self-check
1. Why is order of volatility important? It ensures the most perishable evidence (memory, network state) is captured before it is lost.
2. What does a rootkit hide? Attacker activity and its own presence, often by modifying the kernel or libraries.
3. Which Wireshark features help an investigation? Display filters, stream reconstruction, protocol statistics, and object export.
