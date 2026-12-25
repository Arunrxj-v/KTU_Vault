# Cyber Forensics (CCT304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module examines the tooling and organisation of cyber forensics and then digs into file-system forensics on Windows, UNIX/Linux and storage devices. It covers software and hardware tools, lab requirements, forensic career skills, and the structures an investigator must understand to recover artefacts.

## Cyber forensics tools: software and hardware
Software tools include disk imaging and analysis suites (EnCase, FTK, Autopsy, Sleuth Kit), memory analysis tools (Volatility), network capture and analysis (Wireshark), hashing utilities, and file carving tools. Hardware includes write blockers, forensic duplicators, high-capacity storage, and a clean analysis workstation.

## Open source and proprietary tools
Proprietary tools (EnCase, FTK) offer polished interfaces, vendor support and court acceptance but are costly. Open-source tools (Autopsy, Sleuth Kit, Volatility, dd, Wireshark) are free, transparent and extensible, requiring expertise. Investigators often combine both.

## Challenges in cyber forensics
Challenges include enormous data volumes, encryption, cloud and mobile diversity, anti-forensic techniques, volatile data loss, proprietary formats, legal and privacy constraints, and keeping tools validated. 
## Skills required to become a cyber forensic expert
Relevant skills: operating-system internals, networking, file systems, scripting and programming, tool proficiency, attention to detail, legal knowledge, report writing, and expert-witness communication.

## Physical requirements of a cyber forensics lab
A lab needs secure access control, fire-rated and lockable storage, evidence lockers, a chain-of-custody area, isolated networks, write blockers, clean power, climate control, and a dedicated analysis room.

## Types of cyber forensics
Common branches: computer (disk), memory, network, mobile, cloud, database, email, multimedia, and malware forensics.

## File system forensics: working with Windows and CLI systems
A file system organises data into files, directories and metadata. Investigating Windows involves both GUI and command-line tools; investigators must understand what the OS changes by being booted, and work on a copy.

## Exploring Microsoft file structures
Microsoft structures include the boot sector, master file table (NTFS) or FAT tables, clusters and slack space, metadata records, alternate data streams, and shortcuts; artefacts such as deleted file entries, timestamps and MFT entries are valuable evidence.

## Examining FAT and NTFS disks
FAT uses a file allocation table of cluster chains, directory entries with 8.3 names, and no journaling; deleted data remains until overwritten. NTFS is journaling, uses the Master File Table with attributes, supports large volumes, permissions, compression, encryption (EFS) and $LogFile/$UsnJrnl records useful to investigators.

## Whole disk encryption
BitLocker, VeraCrypt and similar tools encrypt entire volumes, defeating dead-box analysis. Investigators seek keys, recovery passwords, hibernation files, memory captures, or legal compulsion depending on jurisdiction.

## The Windows registry
The registry stores system and user configuration in hives (SYSTEM, SOFTWARE, SAM, NTUSER.DAT). Investigators use it to find installed software, USB history, autostart entries, user activity, and recently used files.

## Microsoft start-up tasks: Windows 7, 8 and 10
Start-up items include Run keys, Startup folders, services, scheduled tasks, and (for later versions) UWP apps. Windows 8/10 add fast startup and hybrid shutdown, which change what is in memory and on disk; event logs and prefetch files reveal execution history.

## Examining UNIX and Linux disk structures and boot processes
Linux uses inodes to hold metadata, block groups, journaling file systems (ext4, XFS), and a boot chain of BIOS/UEFI → bootloader (GRUB) → kernel → init/systemd. Investigators examine /etc, /var/log, user home directories, shell history, cron jobs, and file timestamps.

## Understanding disk drives and solid-state storage devices
Hard disks store data on magnetic platters with sectors and track geometry, and slack space is a rich source of residual data. SSDs use flash memory with wear levelling, TRIM and garbage collection, which can destroy deleted data and complicate imaging; controllers may also encrypt. Both types should be imaged with a write blocker and hashed.

## Quick self-check
1. What does NTFS's Master File Table store? Metadata and attributes for every file and directory on the volume.
2. Why is an SSD harder to image forensically than a hard disk? TRIM and garbage collection can erase deleted data, and controllers may encrypt or remap blocks.
3. Name two artefacts found in the Windows registry. USB device history and autostart/Run entries.
