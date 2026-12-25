# Malware Forensics (CCT352) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats malware incident response on live systems. It covers the order of volatility, preservation, the volatile artifacts to collect from Windows and Linux, and non-volatile collection from both.

## Volatile Data Collection Methodology
Volatile data disappears when the system is powered off: memory, running processes, network connections, logged-on users and clipboard contents.
- Follow the order of volatility (RFC 3227): registers and cache first, then memory and network state, then running processes, then disk data, and finally archived media.
- Plan before touching the system: photograph the screen, note the time and time zone, record the host and network details, and have an evidence log ready.
- Use trusted, statically linked tools from read-only external media, and record hashes and command output.
- Minimise interaction with the suspect system to avoid altering evidence.

**Exam tip:** Collect memory before shutting down; a reboot destroys volatile evidence.

## Preservation of Volatile Data
- Document the system state and the person performing collection, with timestamps and a chain of custody.
- Capture output to an external, write-once medium and hash each artifact.
- Do not install software or open files on the suspect system.
- For memory capture use a tool such as WinPmem or LiME, and hash the resulting image.

**Exam tip:** Preservation means both integrity (hashing) and legal traceability (chain of custody).

## Collecting Subject System Details and Logged-in Users
- Hostname, OS version, build, architecture, time zone and system time.
- IP addresses, MAC addresses, routing table, DNS configuration and domain membership.
- Uptime and boot time.
- Logged-in users: `whoami`, `query user`, `net session`, PsLoggedon, and on Linux `who`, `w`, `last`.

**Exam tip:** System time matters for matching artifacts to external logs.

## Network Connections and Activity
- Current connections: `netstat -ano`, `Get-NetTCPConnection`, on Linux `ss -tupn` or `netstat`.
- Recent activity: ARP cache (`arp -a`), DNS cache (`ipconfig /displaydns`), routing table, firewall logs and browser history.
- Correlate open ports with owning process IDs and program names (`tasklist /svc`, `Get-Process`).
- Identify listening ports and established connections to suspicious remote addresses.

**Exam tip:** A listening port alone is not malicious; associate it with the process and executable path.

## Process Information
- List processes with `tasklist`, PowerShell `Get-Process`, PsList or `ps` on Linux.
- Inspect the process tree and parent-child relationships to spot unusual spawns.
- Check loaded DLLs and handles (`listdlls`, `handle`, `lsof`), signatures of executables, and command lines (`Get-CimInstance Win32_Process`).
- Dump suspicious process memory for later analysis.

**Exam tip:** A system process name in the wrong directory is a classic masquerading sign.

## Services, Drivers, Scheduled Tasks and Clipboard
- Services: `sc query`, `Get-Service`, and service registry keys.
- Drivers: `driverquery`; unsigned drivers are high risk for rootkits.
- Scheduled tasks: `schtasks /query`, `at`, and the Task Scheduler event logs.
- Clipboard: `Get-Clipboard` or a forensic tool; contents may hold credentials or commands.

**Exam tip:** Persistence mechanisms often hide in services and scheduled tasks.

## Non-Volatile Data Collection from Live Windows
- Files and directories, registry hives (SYSTEM, SOFTWARE, SAM, SECURITY, NTUSER.DAT), event logs, prefetch, Amcache, $MFT, pagefile and hibernation file.
- Export hives with `reg save` or a forensic tool, and copy files preserving metadata.
- Image the disk with a write blocker or a live imaging tool such as `dd` or FTK Imager.
- Hash every item and maintain an evidence log.

**Exam tip:** Registry hives are locked while Windows runs; use `reg save` to export them.

## Volatile and Non-Volatile Data Collection from Linux
- Volatile: `ps aux`, `ss`, `lsof`, `who`, `w`, `last`, `/proc/<pid>/{cmdline,environ,maps,fd}`, `lsmod`, `mount`, `history`, and network state.
- Prefer static trusted binaries; record the hash of tools and output.
- Non-volatile: `/var/log` (auth, syslog, audit), `/etc` (passwd, crontab, ssh keys), home directories, cron files and systemd units.
- Image with `dd` or a forensic distribution, and preserve permissions and timestamps.

**Exam tip:** `/proc` is the richest volatile source on Linux and vanishes at shutdown.

## Quick self-check
1. What is the order of volatility? — Most volatile data is collected first, from registers to archived media.
2. Which command correlates open ports with process IDs on Windows? — `netstat -ano` with `tasklist`.
3. Where are persistent services listed on Windows? — In the services registry key and via `sc query`.
