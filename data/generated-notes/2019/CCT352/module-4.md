# Malware Forensics (CCT352) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers post-mortem forensics: finding and extracting malware from Windows and Linux systems, examining file systems and application traces, reading the Windows registry, searching by keyword, and reconstructing what happened.

## Malware Discovery and Extraction
- Look for suspicious executables, scripts and DLLs in temporary, user and system directories; check autoruns, services, scheduled tasks and startup folders.
- Hidden artifacts include alternate data streams on NTFS, dot-files and hidden directories on Linux, and deleted files.
- Extract with forensic copies (`dd`, FTK Imager, `cp --preserve`), and quarantine the samples.
- Hash and label every extracted item, and keep it in an evidence container.

**Exam tip:** Preserve before you execute; never run a suspicious file on the evidence system.

## Examine the Windows File System
- NTFS metadata: the Master File Table, `$STANDARD_INFORMATION` and `$FILE_NAME` timestamps (the latter can be more reliable), `$UsnJrnl` and `$LogFile`.
- Alternate data streams: `dir /r` or forensic tools reveal them.
- Deleted-file and slack-space recovery, `$Recycle.Bin`, prefetch and Superfetch.
- Build a timeline of file creation, modification, access and change times.

**Exam tip:** Timestamps can be altered (timestomping); compare multiple sources.

## Examine the Linux File System
- Ext4 inodes, superblock, journal and block groups; timestamps mtime, ctime, atime and crtime.
- Recover deleted inodes and examine slack space with forensic tools.
- Check `/tmp`, `/dev/shm`, `/var/tmp`, hidden directories, setuid and setcap binaries, cron jobs, systemd units and modified system binaries.
- Compare package hashes (`rpm -V`, `dpkg -V`) to find altered files.

**Exam tip:** Setuid files in unusual locations are a serious persistence signal.

## Examine Application Traces
- **Windows:** event logs, prefetch, Amcache and ShimCache, Jump Lists, browser history and downloads, USB device history, and PowerShell history.
- **Linux:** auth log, syslog, systemd journal, bash history, web-server logs, `~/.ssh` files and package-manager logs.
- Application traces often show execution time, user, and network or file activity.

**Exam tip:** Prefetch proves execution; file timestamps alone do not.

## Examine the Windows Registry
- Hives: SYSTEM, SOFTWARE, SAM, SECURITY, NTUSER.DAT and USRCLASS.DAT.
- Persistence keys: Run, RunOnce, services, Winlogon, image-file execution options, AppInit_DLLs, scheduled tasks.
- Evidence of activity: RecentDocs, RunMRU, TypedPaths, USBSTOR, MountedDevices, network profiles, and shellbags (folder access).
- Use tools such as RegRipper or Registry Explorer, and interpret keys with their last-write timestamps.

**Exam tip:** Registry keys record configuration and last-write time, not the full history of every change.

## Keyword Searching
- Search for indicators of compromise: malware names, hashes, IP addresses, domains, registry keys, mutexes and suspicious commands.
- Windows: `findstr`, PowerShell `Select-String`, `strings`, or forensic suites.
- Linux: `grep -r`, `find`, `ripgrep`, and `strings` over binaries.
- Handle encodings correctly: much Windows registry and malware text is UTF-16, not ASCII.
- Scope the search to evidence copies and record the exact terms and hits.

**Exam tip:** A keyword search is only as good as its word list; derive it from the malware analysis.

## Forensic Reconstruction
- Combine file-system, registry, log, memory and network artifacts into a single timeline (Autopsy, Plaso).
- Answer the questions who, what, when, where, how and why: initial access, execution, persistence, privilege escalation, lateral movement, collection and exfiltration.
- Correlate multiple independent sources to reduce the effect of a single forged timestamp.
- Write a report with findings, indicators of compromise, limitations and recommendations, and keep the chain of custody intact.

**Exam tip:** A strong report links each conclusion to specific, dated evidence.

## Quick self-check
1. Which NTFS table stores file metadata? — The Master File Table ($MFT).
2. Which Windows key lists startup programs? — The Run key under the current-user or local-machine hive.
3. Why is UTF-16 awareness important? — Much Windows registry and malware text is stored in UTF-16.
