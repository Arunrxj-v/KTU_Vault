# Cs 372 High Performance Computing (CS372) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module is about making parallel programs fast: measuring instead of guessing, understanding the memory wall, and applying standard optimisations. It introduces the roofline model, profiling practice, vectorisation, load balancing and communication reduction.

## Measurement and profiling
Definition: Profiling is the empirical identification of where time and resources are spent.
- Tools include perf, gprof, VTune, Nsight, TAU and Scalasca, with counters for cycles, cache misses and FLOPS.
- Measure wall-clock time, not just CPU time, and separate computation from communication and I/O.
- Statistical sampling finds hot functions; instrumentation gives exact call counts at a cost.
**Exam tip:** Any "optimise this" answer should say measure first, then fix the bottleneck.

## Roofline model and arithmetic intensity
Definition: The roofline model bounds achievable performance by both peak compute and memory bandwidth.
- Arithmetic intensity AI = FLOPs / bytes moved.
- Attainable performance = min(peak FLOPS, AI x bandwidth).
- Low-AI kernels are memory-bound: optimise data movement (blocking, fusion, compression).
- High-AI kernels are compute-bound: optimise the instruction mix and use vector units or GPUs.
- The ridge point is the intensity at which the bottleneck switches.

## Vectorisation and instruction-level optimisation
Definition: Making each instruction do more useful work.
- Use contiguous arrays, avoid aliasing, and prefer loops with known trip counts so the compiler can auto-vectorise.
- Use SIMD intrinsics when the compiler cannot prove safety.
- Avoid branch misprediction and division in inner loops; strength-reduce operations.
- Loop unrolling, fusion and interchange improve both ILP and cache behaviour.

## Cache and memory optimisation
Definition: Restructuring data access to exploit the hierarchy.
- Blocking/tiling for matrix operations keeps submatrices in cache.
- Structure-of-arrays layout streams better; avoid pointer-chasing structures in hot loops.
- Prefetching and non-temporal stores help large streams.
- First-touch policy matters on NUMA: initialise data where it will be used.

## Load balancing and scalability
Definition: Distributing work so all processors finish at about the same time.
- Static partitioning suits uniform work; dynamic scheduling (guided, work stealing) handles irregularity.
- Strong scaling keeps the problem fixed and adds processors; weak scaling grows the problem with them.
- Communication overhead grows with process count, so reduce synchronisation and overlap communication with computation.
- Check efficiency at several process counts; a program that scales to 8 may collapse at 1024.

## Quick self-check
1. What does the ridge point of a roofline plot mark?
   Answer: The arithmetic intensity where the bottleneck changes from memory bandwidth to peak compute.
2. Why does cache blocking speed up matrix multiplication?
   Answer: It increases reuse per cache line loaded, raising effective arithmetic intensity.
3. What is weak scaling?
   Answer: Keeping work per processor constant while adding processors, and measuring elapsed time.
