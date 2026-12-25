# Cs 372 High Performance Computing (CS372) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module surveys how programmers express parallelism: shared-memory threads (pthreads, OpenMP), message passing (MPI) and GPU kernels (CUDA/OpenCL). It contrasts task parallelism with data parallelism and discusses decomposition, granularity, and correctness issues such as races and deadlock.

## Shared-memory programming
Definition: Threads run inside one process and communicate through shared variables.
- POSIX threads (pthreads) provide explicit thread creation, mutexes and condition variables.
- OpenMP adds compiler directives such as `#pragma omp parallel for` with fork-join semantics, reducing boilerplate.
- Race conditions appear without synchronisation; use atomics, reduction clauses or critical sections.
- False sharing occurs when independent threads write different variables on the same cache line.
**Exam tip:** In an OpenMP answer, mention data-sharing rules: loop counters are private, arrays are shared by default.

## Message passing
Definition: Processes with private memory exchange explicit messages.
- MPI is the standard: point-to-point (`MPI_Send`/`MPI_Recv`), collectives (`Bcast`, `Scatter`, `Gather`, `Reduce`, `Allreduce`) and communicators.
- Blocking versus non-blocking calls; mismatched sends and receives cause deadlock.
- The alpha-beta model (latency plus bandwidth term) shows why fewer, larger messages are usually better.
- MPI plus OpenMP is a common hybrid: MPI between nodes, threads within a node.

## GPU programming
Definition: Accelerator programming where a host CPU launches kernels executed by many GPU threads.
- CUDA hierarchy: thread, warp, block, grid; shared memory per block and global memory across the device.
- Host-device transfers over PCIe/NVLink are expensive; minimise copies and overlap them with compute.
- Coalesced global-memory access and avoiding warp divergence are the core optimisation rules.
- OpenCL offers a portable version of the same model.

## Task versus data parallelism
Definition: Task parallelism runs different operations at once; data parallelism applies one operation to many data elements.
- Data parallelism maps naturally to vector units, GPUs and OpenMP loops.
- Task parallelism maps to DAG schedulers, pipelines and workflow systems.
- Embarrassingly parallel problems (Monte Carlo, parameter sweeps) need almost no communication.
- Granularity trade-off: fine grains balance load but add overhead; coarse grains reduce overhead but risk imbalance.

## Correctness and synchronisation
Definition: The principles that keep concurrent programs deterministic and safe.
- Race condition: the result depends on uncontrolled timing of unsynchronised accesses.
- Deadlock: a cycle of threads each waiting for another; avoid it by ordering lock acquisition.
- Livelock and starvation are subtler failures to make progress.
- Deterministic reductions and careful barriers make results reproducible.

## Quick self-check
1. What is false sharing?
   Answer: Independent variables on one cache line being written by different cores, causing needless invalidations.
2. Which MPI collective computes a global sum efficiently?
   Answer: `MPI_Allreduce`, or `MPI_Reduce` if only the root needs the result.
3. What GPU structure groups threads executing in lockstep?
   Answer: A warp (32 threads on NVIDIA hardware).
