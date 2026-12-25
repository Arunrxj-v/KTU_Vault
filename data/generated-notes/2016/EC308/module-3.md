# EMBEDDED SYSTEMS (EC308) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Once an embedded application needs more than a single loop, an operating system - or at least a scheduler - becomes useful. This module covers the basic services an OS provides, the vocabulary of tasks, processes and threads, and the way an RTOS decides which task runs next. It also explains how tasks exchange data and ends with practical criteria for choosing an RTOS.

## Operating System Basics
An operating system manages hardware resources and provides abstractions to application programs. Its typical services are:

- Task management and scheduling
- Memory management
- Interrupt handling and timers
- Device drivers and I/O
- Inter-task communication and synchronization
- File systems (optional in small systems)

In a *bare-metal* system there is no OS - a super-loop plus interrupts does the job. An *RTOS* adds scheduling with bounded timing.

## Types of Operating Systems
- **GPOS (general-purpose):** throughput-oriented, fair scheduling, large footprint (desktop Linux, Windows).
- **RTOS (real-time):** priority-based, predictable, small footprint (FreeRTOS, VxWorks, QNX, RT-Linux).
- Also classified by structure (monolithic, microkernel, layered) and by execution (preemptive vs non-preemptive).
- **Hard vs soft RTOS:** a hard RTOS guarantees deadlines; a soft RTOS aims to meet them.

**Exam tip:** The key promise of an RTOS is not raw speed but *predictability* - bounded worst-case latency.

## Tasks, Process and Threads
- A **process** is a program in execution with its own address space and resources.
- A **thread** is a unit of execution inside a process; it shares the address space but has its own stack and program counter.
- A **task**, in RTOS terminology, is roughly a thread - an independent sequential unit the scheduler can run.

Each task has a state: ready, running, blocked/waiting or suspended. A context switch saves the registers of one task and restores another; its cost matters in small systems.

## Multiprocessing and Multitasking
- **Multiprocessing** uses more than one processor or core, giving true parallelism; it raises cache-coherency and inter-processor communication issues.
- **Multitasking** interleaves tasks on one processor so that several appear to progress concurrently - *concurrency*, not parallelism.
- Forms of multitasking: cooperative (a task yields voluntarily), preemptive (the scheduler can interrupt) and round-robin time slicing.

**Exam tip:** Say "concurrency" for multitasking on one CPU and "parallelism" for multiprocessing - examiners look for that distinction.

## Task Scheduling
The scheduler picks the next ready task. Common policies:

- **FCFS / round robin:** simple and fair, but not deadline aware.
- **Priority-based preemptive:** the highest-priority ready task runs.
- **Rate Monotonic (RMS):** fixed priorities; shorter-period tasks get higher priority.
- **Earliest Deadline First (EDF):** dynamic priorities; the task with the nearest deadline runs first.

For a periodic task set, RMS is guaranteed schedulable if the utilization satisfies

U = Σ (Ci / Ti) ≤ n(2^(1/n) − 1)

which tends to ln 2 ≈ 0.69 as n grows, while EDF can use up to 100 % of the CPU when deadlines equal periods.

**Exam tip:** Remember the RMS bound ≈ 0.693 and that EDF is optimal for preemptive uniprocessor systems with deadlines equal to periods.

Related vocabulary: response time, turnaround time, priority inversion and starvation.

## Basics of Task Communication
- **Shared memory:** tasks read and write a common region. It is fast, but needs mutual exclusion - semaphores, mutexes or briefly disabling interrupts. The risks are race conditions and priority inversion.
- **Message passing:** tasks exchange messages through queues or mailboxes. It gives cleaner decoupling and works across processors, at the cost of copying and buffer management.

Coordination primitives: semaphores (counting/binary), mutexes with priority inheritance, event flags, mailboxes and pipes.

## How to Choose an RTOS
- MCU and toolchain support; memory footprint (kernel RAM/ROM)
- Scheduling policy and determinism: worst-case latency, preemption
- Available services: IPC, timers, file system, TCP/IP stack
- Licensing and cost; source availability
- Certification needs (safety, medical), vendor support and community
- Debug support: task-aware debugging and tracing

## Quick self-check
1. *What is the difference between a process and a thread?* - A process owns an address space; a thread is an execution unit within it that shares that address space.
2. *What does preemptive scheduling mean?* - The scheduler can forcibly switch away from a running task, typically when a higher-priority task becomes ready.
3. *Give one advantage of message passing over shared memory.* - It avoids data races by construction and works across processors and address spaces.
