# Cs 372 High Performance Computing (CS372) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module applies the earlier ideas to real parallel algorithms and to how HPC is used in science, engineering and data analytics. It covers parallel numerical methods, sorting and graph algorithms, data-intensive frameworks, and current trends such as accelerators, cloud HPC and exascale systems.

## Parallel numerical algorithms
Definition: Algorithms restructured so their dominant operations run concurrently.
- Dense matrix multiplication: blocking plus threads or GPUs; O(n^3) work but highly parallel.
- LU/Cholesky factorisation: pipelined over blocks; the triangular structure causes load imbalance.
- Iterative solvers (Jacobi, conjugate gradient, multigrid): sparse matrix-vector products dominate, and communication per iteration is the bottleneck.
- FFT: butterfly stages vectorise well, but distributed FFTs need all-to-all communication.
- Finite-element/finite-difference simulations use domain decomposition with halo exchange.

## Parallel sorting and searching
Definition: Reordering data using multiple processors.
- Parallel merge sort and sample sort; sample sort balances irregular data well.
- Bitonic sort fits SIMD/GPU hardware because of its regular compare-exchange pattern.
- Parallel prefix (scan) is the workhorse primitive behind compaction, ranking and many sorts.
- Distributed sorting must move data between nodes, so communication is the real cost.

## Graph and irregular algorithms
Definition: Algorithms whose work per element varies unpredictably.
- Examples: breadth-first search, shortest paths, connected components.
- Frontier-based BFS parallelises well; worklists and speculation handle irregularity.
- Dynamic load balancing and conflict resolution (atomics, colouring) are essential.

## Data-intensive computing
Definition: Applying many machines to huge datasets rather than tightly coupled simulation.
- MapReduce and its descendants (Spark, Flink) express data-parallel pipelines as map, shuffle and reduce.
- The shuffle - an all-to-all redistribution - is usually the dominant cost.
- GPU databases and vectorised analytics blur the line between HPC and big data.
- Machine-learning training is now a major HPC workload, using data parallelism, model parallelism and all-reduce collectives.

## Trends and applications
Definition: Where the field is heading.
- Exascale systems combine accelerators with CPU nodes and demand extreme power efficiency.
- Cloud and heterogeneous HPC let users rent clusters and GPUs on demand.
- Applications include climate modelling, genomics, drug discovery, CFD, high-energy physics and AI.
- Performance portability across CPU and GPU architectures is a central software challenge.

## Quick self-check
1. Which operation dominates a sparse iterative solver?
   Answer: The sparse matrix-vector product and the communication it needs each iteration.
2. Why is sample sort attractive on distributed machines?
   Answer: It balances irregular data using sampled splitters, keeping per-node loads even.
3. What is the dominant cost in MapReduce?
   Answer: The shuffle phase that redistributes intermediate data across the network.
