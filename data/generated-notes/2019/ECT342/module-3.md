# EMBEDDED SYSTEMS (ECT342) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Real embedded applications rarely fit in one loop, so they are split into tasks and scheduled. This module introduces operating-system concepts, the distinctions between tasks, processes and threads, and the difference between multiprocessing and multitasking. It then covers scheduling policies and the two basic communication mechanisms, shared memory and message passing, before giving practical advice on choosing an RTOS.

## Operating System Basics
The OS is the layer between hardware and application:

- scheduling and dispatching
- interrupt and exception handling
- memory management (static, pool or virtual)
- interprocess communication and synchronization
- timers and time services
- device drivers and peripheral abstraction

In embedded systems the OS may be a small kernel of a few kilobytes - or absent entirely, as in a bare-metal super-loop with interrupts.

## Types of Operating Systems
- **GPOS:** optimized for fairness and throughput, with unpredictable latency (Linux, Windows).
- **RTOS:** priority-driven, deterministic and small (FreeRTOS, ThreadX, Zephyr, QNX, VxWorks).
- **Hard vs soft RTOS** by deadline guarantee.
- Also single-tasking vs multitasking, cooperative vs preemptive, monolithic vs microkernel.

**Exam tip:** Explain that the value of an RTOS is bounded latency and determinism, not average speed.

## Tasks, Process and Threads
- **Task:** the RTOS unit of execution - often synonymous with a thread.
- **Process:** owns its own memory space and resources; heavier.
- **Thread:** shares the process space but has its own stack, registers and priority; lighter to switch.

Task states: running, ready, blocked, suspended. A "context" is the CPU registers plus the stack, and the cost of a context switch is the save/restore overhead plus scheduler work.

## Multiprocessing and Multitasking
- **Multitasking:** many tasks share one CPU by time slicing. Types: cooperative, preemptive, round-robin.
- **Multiprocessing:** several CPUs/cores work simultaneously. Classes: symmetric (SMP, same memory) and asymmetric (AMP, master-slave).
- Because a single core only *appears* parallel, shared resources need protection - critical sections, semaphores and mutexes.
- Race conditions, priority inversion and deadlock are the classic hazards.

## Task Scheduling
The scheduler selects a ready task according to a policy:

- Round-robin/time slicing, preemptive priority, cooperative.
- **RMS (rate monotonic):** static priority, higher for shorter periods; the schedulable bound is U ≤ n(2^(1/n) − 1) ≈ 0.69.
- **EDF (earliest deadline first):** dynamic priority; optimal, and it can reach U = 1 when deadlines equal periods.
- Terms: response time, latency, jitter, deadline, priority inversion, starvation.
- Practical RTOSs support priority-based preemption and time slicing, with mutex priority inheritance to mitigate inversion.

**Exam tip:** For a numeric RMS question, compute U = Σ Ci/Ti and compare with n(2^(1/n) − 1) - and remember that EDF uses the CPU more efficiently.

## Basics of Task Communication
**Shared memory:**
- Tasks (or threads) access a common buffer.
- Protected by semaphores/mutexes or critical sections.
- Fast and copy-free, but error-prone (race conditions) and unsuitable across separate address spaces without extra machinery.

**Message passing:**
- Data is sent as messages through queues, mailboxes or pipes.
- Synchronous (rendezvous) or asynchronous (buffered).
- Safer decoupling, and it works between processors; the cost is copying and buffer management.

Supporting primitives: binary/counting semaphores, mutexes, event flags, mailboxes and condition variables.

## How to Choose an RTOS
Evaluate:

- Target MCU support and toolchain integration
- Kernel footprint (RAM/ROM), scalability and modularity
- Scheduling features: preemption, priority inheritance, tickless idle
- Services: IPC, timers, file system, TCP/IP, USB, GUI stacks
- Determinism data: interrupt latency and worst-case context switch
- Licensing (open source GPL/MIT vs commercial), cost and certification (IEC 61508, DO-178)
- Vendor support, documentation, community and debugging tools
- Safety features: MPU support, stack monitoring, error hooks

## Quick self-check
1. *Semaphore vs mutex?* - A semaphore is a signalling/counting primitive; a mutex is an ownership-based lock, often with priority inheritance.
2. *What is priority inversion?* - A high-priority task waits for a resource held by a low-priority task, which is itself delayed by medium-priority work.
3. *When does RMS guarantee schedulability?* - When total utilization is below n(2^(1/n) − 1).
