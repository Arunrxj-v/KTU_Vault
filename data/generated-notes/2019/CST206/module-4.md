# Operating Systems (CST206) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module covers how the OS talks to devices and stores data: I/O hardware and transfer techniques, disk geometry and scheduling, the file-system interface, and the internal inode-based organization exposed through the VFS.

## I/O architecture and device interaction
A modern system connects the CPU and memory to devices over buses. Each device has a controller with registers (status, command, data) mapped into memory or a port space. The OS interacts with devices through **device drivers** - kernel modules implementing a common interface (`open`, `read`, `write`, `ioctl`, interrupts) for a particular controller. The driver hides hardware details from the rest of the kernel.

## Programmed I/O, interrupts and DMA
- **Programmed I/O (polling):** the CPU repeatedly reads the status register and moves data word by word. Simple but wastes CPU cycles.
- **Interrupt-driven I/O:** the device raises an interrupt when ready; the CPU runs a handler. Better utilization, but high interrupt rates cost overhead.
- **DMA (Direct Memory Access):** a DMA controller transfers a whole block between device and memory while the CPU does other work; one interrupt signals completion. Best for large transfers.

**Exam tip:** compare the three on CPU involvement: polling (full), interrupt (per item/event), DMA (per block).

## Hard disks and disk scheduling
A hard disk has platters, tracks, sectors and heads; geometry is expressed as cylinders × heads × sectors. Access time = seek time (move the arm) + rotational latency (usually half a rotation) + transfer time.

Scheduling requests: **FCFS** (fair, slow), **SSTF** (nearest request, can starve), **SCAN/elevator** (sweep to the end), **C-SCAN** (sweep one way, wrap), **LOOK/C-LOOK** (reverse at the last request). The Linux **elevator** scheduler merges and sorts requests; **CFQ (Complete Fair Queuing)** gives per-process queues time slices, aiming for fairness and interactivity.

## Files and directories
A file is a named, persistent byte sequence. The interface provides:

- **File descriptors** - small integers indexing the per-process open-file table; `open`, `read`, `write`, `close`, `lseek`.
- **Sequential vs random access** - `read` advances the offset; `lseek` repositions for random access.
- **Removing files** - `unlink` removes a directory entry; data survives while links remain.
- **Hard links** - multiple names for the same inode (same file system). **Symbolic links** - a small file containing a path (can cross file systems, can dangle).
- **Directories** - `mkdir`, `opendir`/`readdir`, `rmdir`; a directory maps names to inodes.
- **Permissions and ACLs** - the rwx bits for owner/group/other plus finer-grained ACL entries.
- **Mounting** - attaching another file system at a mount point, forming one namespace.

## Inodes and multi-level indexing
The **inode** stores metadata (type, size, owner, permissions, timestamps, link count) and pointers to data blocks - not the file name, which lives in directories.

Direct pointers cover small files; a **single indirect** block points to more data blocks, **double** and **triple indirect** extend further. Maximum file size ≈ (direct + ptr_per_block + ptr_per_block² + ptr_per_block³) × block size. This supports large files with small inodes but costs multiple disk accesses for deep indirection - the reason for caching.

## VFS objects
The **Virtual File System** lets many file systems coexist through common objects: superblock (a mounted FS), inode (a file), dentry (a directory entry/name), and file (an open file with offset). Operations are dispatched through function tables (`inode_operations`, `file_operations`), so `read()` on ext4, procfs or a socket uses the same interface.

## Quick self-check
1. Which I/O method frees the CPU during a block transfer? DMA.
2. What does an inode NOT store? The file name - that belongs to the directory entry.
3. Why does CFQ differ from the elevator scheduler? It maintains per-process queues to balance fairness and interactivity instead of only sorting requests globally.

## Quick self-check
1. Which I/O method frees the CPU during a block transfer? DMA.
2. What does an inode NOT store? The file name - that belongs to the directory entry.
3. Why does CFQ differ from the elevator scheduler? It maintains per-process queues to balance fairness/interactivity instead of only sorting requests globally.
