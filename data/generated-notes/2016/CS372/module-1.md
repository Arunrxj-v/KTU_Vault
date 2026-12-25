# Cs 372 High Performance Computing (CS372) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces what high performance computing (HPC) is, why it matters, and the language used to describe and compare parallel systems. It covers performance measurement, speedup and efficiency, Amdahl's law, Flynn's classification, and the memory hierarchy. These concepts underpin the programming and optimisation modules that follow.

## Why high performance computing
Definition: HPC is the use of parallel processing and specialised hardware to solve problems that are too large, too slow, or too data-heavy for a single machine.
- Applications include weather and climate modelling, molecular dynamics, finite-element engineering, cryptography, machine learning and astronomy.
- Performance is often limited by memory bandwidth and communication rather than raw processor speed.
- The term overlaps with supercomputing (tightly coupled clusters) and scale-out computing (cloud and big data).
- Capability computing runs one huge problem; capacity computing runs many medium jobs.

## Performance metrics
Definition: Performance is the amount of useful work completed per unit time.
- Wall-clock time (latency) is what the user experiences; CPU time counts only processor cycles.
- Throughput is jobs or operations per second; FLOPS (floating-point operations per second) is the common HPC measure.
- Speedup: S(p) = T(1) / T(p), where T(1) is the serial time and T(p) the time on p processors.
- Efficiency: E(p) = S(p) / p, the fraction of ideal linear speedup actually achieved.
**Exam tip:** Always quote the baseline and problem size with a speedup number; a speedup without them is meaningless.

## Amdahl's law
Definition: Amdahl's law bounds the speedup obtainable when only part of a program can be parallelised.
- If a fraction f of the work is parallelisable and (1 - f) is serial, then S(p) = 1 / ((1 - f) + f/p).
- As p tends to infinity, S tends to 1/(1 - f); 10% serial code caps speedup at 10x.
- The practical lesson is to attack the serial fraction first: I/O, synchronisation and setup.
- It assumes a fixed problem size; Gustafson's law instead scales the problem with the machine and is often more realistic.

## Flynn's taxonomy
Definition: Flynn classifies machines by how many instruction and data streams they process at once.
- SISD: the classic single-core CPU.
- SIMD: one instruction over many data items, as in vector units and GPUs.
- MISD: multiple instruction streams on one data stream; mostly theoretical.
- MIMD: independent processors with their own instruction and data streams - multicore CPUs and clusters.
- SIMT (single instruction, multiple threads) is a GPU refinement of SIMD.

## Memory hierarchy
Definition: The layered storage from registers to disk that trades capacity for latency.
- Latency order: registers < L1 < L2 < L3 < DRAM < SSD/HDD.
- Caches exploit temporal and spatial locality; fast HPC code keeps working data resident in cache.
- Arithmetic intensity (operations per byte moved) determines whether a kernel is compute-bound or memory-bound.
**Exam tip:** When asked how to improve performance, check data locality and communication before instruction-level tuning.

## Quick self-check
1. What is the difference between speedup and efficiency?
   Answer: Speedup is the time ratio T(1)/T(p); efficiency divides that by p.
2. Why does Amdahl's law matter?
   Answer: It shows that the serial fraction limits the maximum attainable speedup.
3. Which Flynn class covers a GPU running one kernel over many data elements?
   Answer: SIMD, or SIMT at thread level.
