# Operating Systems (CST206) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces what an operating system is and how it manages processes, threads and the CPU. It moves from OS services and kernel architecture to process lifecycle, modes and context switching, booting, threads, scheduling algorithms, and the Linux CFS.

## Operating system services and kernels
An OS is a resource manager and an abstraction layer. Services include program execution, I/O operations, file-system manipulation, communication, error detection, resource allocation, accounting and protection. Kernels differ in structure:

- **Monolithic** - all core services in one address space (classic Unix).
- **Microkernel** - minimal kernel with services in user space (message passing).
- **Hybrid/modular** - loadable modules in a monolithic core (Linux).

Linux versus classic Unix: Linux is a monolithic, modular kernel with preemptible scheduling, but it shares Unix's process model, VFS abstraction and system-call interface; it differs in threading implementation (clone), scheduler (CFS) and driver model.

## Process concepts
A process is a program in execution with its own address space, registers, stack, heap and open files. The **process control block (PCB)** (in Linux `task_struct`) stores PID, state, program counter, registers, memory info, scheduling data and file descriptors.

- **Creation:** `fork()` duplicates the parent; `exec()` replaces the image; `wait()` reaps the child.
- **States:** new, ready, running, waiting/blocked, terminated (Linux: `R`, `S`, `D`, `T`, `Z`).
- **API:** `fork`, `exec`, `wait`, `exit`, plus `posix_spawn`.
- **Data structures:** task list, run queue, parent/children pointers.

## User and kernel modes, context switching
The CPU has at least two privilege levels: user mode cannot execute privileged instructions or touch kernel memory; kernel mode can. A system call traps into the kernel via an interrupt/trap gate.

A **context switch** saves the current process's registers and PCB state and restores another's. It is pure overhead, so schedulers try to keep it cheap; on Linux the switch is done by `switch_to` with per-CPU run queues.

## System boot sequence
Typical PC boot: firmware (BIOS/UEFI) → bootloader (GRUB) → kernel image decompressed and started → kernel initializes memory, interrupts, drivers → mounts root filesystem → starts `init`/systemd as PID 1 → user-space services and login. The kernel is a process-less program until it creates the first kernel thread and then PID 1.

**Exam tip:** trace a system call from user code to kernel handler: `write()` → libc → `syscall` instruction → switch to kernel mode → syscall table → `sys_write` → return.

## Threads and concurrency
A thread is a unit of execution sharing the address space of its process, with its own stack, registers and thread control block. Benefits: responsiveness, resource sharing, economy (creation cheaper than a process) and scalability on multicores.

**Multithreading models:** many-to-one (user threads on one kernel thread), one-to-one (each user thread has a kernel thread - Linux), many-to-many (multiplexed). Linux implements threads as tasks created by `clone()` with shared address space, files, etc.; the kernel schedules tasks, not "processes" distinctly.

## Process scheduling
The scheduler picks a ready process for the CPU. Basic algorithms: FCFS, SJF/SRTF, priority, round robin, multilevel queues.

**Multilevel feedback queue (MLFQ)** rules: priority changes dynamically based on observed behaviour; a new job gets high priority; if it uses its whole time slice it is demoted; periodic priority boosts prevent starvation; it approximates SJF for short jobs and fairness for long ones.

**Linux CFS** models an ideal "perfectly fair" CPU using a virtual runtime (`vruntime`) per task, tracked in a red-black tree (implementation detail not required). It always runs the task with the smallest `vruntime`, and uses `nice` values to weight relative CPU share. Preemption happens when a wakeup task has smaller vruntime, and context switching handles the actual CPU change.

## Quick self-check
1. What is stored in a PCB? Process state, registers, scheduling and memory information, open files.
2. Why is a thread cheaper than a process? It shares the address space and resources, so no full address-space copy is needed.
3. What does CFS use to choose the next task? The smallest virtual runtime, weighted by nice value.
