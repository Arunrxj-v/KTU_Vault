# Cs 372 High Performance Computing (CS372) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module describes the hardware on which HPC programs run: shared-memory multicore CPUs, distributed-memory clusters, GPUs, and the networks that connect them. It explains the costs each design implies - memory access, communication latency and bandwidth - because those costs drive the choice of programming model.

## Shared-memory architectures
Definition: A system in which all processors access one global address space.
- UMA (uniform memory access): every processor sees equal memory latency, as in a symmetric multiprocessor.
- NUMA (non-uniform memory access): latency depends on which node owns the data, so placement matters.
- Cores share the last-level cache but have private L1/L2, so false sharing can wreck performance.
- Synchronisation uses locks, barriers and atomic operations on shared data.

## Distributed-memory architectures
Definition: Each node has private memory and processors communicate by passing messages over a network.
- Scales to thousands of nodes without cache-coherence overhead across the machine.
- Data must be explicitly partitioned and communicated, so the programmer pays in code complexity.
- Clusters dominate the TOP500 list; each node is itself multicore and often GPU-equipped.
- Hybrid designs combine distributed nodes with shared memory inside each node.

## Processor-level parallelism
Definition: Ways a single processor or chip finds work to execute concurrently.
- Pipelining overlaps instruction stages; superscalar issue starts several instructions per cycle.
- SIMD vector units execute one instruction over a register-wide set of data.
- Multithreading (SMT/hyper-threading) hides memory latency by interleaving threads.
- GPUs trade large caches for thousands of simple lanes and hide latency with massive thread counts.

## Interconnection networks
Definition: The network that moves data between processors, memories and nodes.
- Static topologies (mesh, torus, hypercube, fat tree) trade cost against diameter and bisection bandwidth.
- Key metrics: latency (message time), bandwidth (bytes per second) and bisection width.
- InfiniBand, Ethernet and proprietary fabrics dominate clusters; NVLink connects GPUs inside a node.
**Exam tip:** For topology questions, compare diameter, degree and bisection bandwidth rather than just drawing the graph.

## Memory hierarchy and caches
Definition: The set of storage levels between processor registers and external storage.
- Cache-coherence protocols keep shared-memory caches consistent across cores.
- Cache blocking (tiling) reuses data while it is resident, turning memory-bound loops into compute-bound ones.
- Little's law - concurrency = latency x throughput - is a useful way to reason about memory-level parallelism.

## Quick self-check
1. What distinguishes UMA from NUMA?
   Answer: In UMA all processors see the same memory latency; in NUMA latency depends on data location.
2. Why do clusters avoid cache-coherence hardware?
   Answer: Nodes have private memories and communicate by messages, so there is no shared cache to keep coherent.
3. What does bisection bandwidth measure?
   Answer: The bandwidth across the worst-case cut that splits the network into two equal halves.
