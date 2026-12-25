# Stochastic Processes For Communication (ECT294) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Markov chains and Poisson processes are the two workhorses for modelling memory and arrivals. This module covers their definitions, steady-state behaviour, and their use in communication systems such as queues and packet traffic.

## Markov chains
A discrete-time Markov chain is a sequence {Xn} taking values in a state set S and satisfying:

P(Xn+1 = j | Xn = i, Xn−1, …) = P(Xn+1 = j | Xn = i) = pij

The transition matrix P = [pij] has rows summing to one. The n-step transition matrix is P^n (Chapman–Kolmogorov equations).

- **Irreducible:** every state can reach every other.
- **Periodic/aperiodic:** return-time structure.
- **Recurrent/transient:** returns with probability 1 or not.

A stationary distribution π satisfies π = πP and Σπi = 1. For a finite, irreducible, aperiodic chain it is unique and is the long-run fraction of time spent in each state.

**Exam tip:** Solve πP = π with the normalisation equation; check by substitution.

## Continuous-time Markov chains
In continuous time the chain stays in a state for an exponentially distributed time with rate λi, then jumps according to probabilities qij/λi. The generator matrix Q has qij ≥ 0 (i ≠ j) and qii = −Σj≠i qij. The stationary distribution solves πQ = 0. Birth–death processes (e.g. M/M/1 queues) are the standard example.

**Exam tip:** For M/M/1 with arrival rate λ and service rate μ, ρ = λ/μ and the stationary state probabilities are πn = (1−ρ)ρ^n.

## Poisson process
A counting process N(t) is Poisson with rate λ if:
- N(0) = 0 and increments are independent.
- P(N(t+s) − N(s) = k) = e^(−λt)(λt)^k/k!.
- Interarrival times are i.i.d. exponential with mean 1/λ.

The superposition of independent Poisson processes is Poisson with the sum rate; random thinning (each event kept with probability p) gives rate pλ. These properties make it the natural model for call arrivals and packet traffic.

**Exam tip:** Memoryless property: P(T > s+t | T > s) = P(T > t); it justifies the exponential model.

## Queues and applications
The M/M/1 queue has Poisson arrivals, exponential service and one server. Average customers L = ρ/(1−ρ), average delay W = L/λ = 1/(μ−λ) (Little's law: L = λW). More general models (M/G/1, M/M/c) are used for link dimensioning. In packet networks, bursty traffic is better modelled by Markov-modulated processes or self-similar processes.

## Markov chains in communication
Applications include:
- Channel models (Gilbert–Elliott model for burst errors).
- Modulation with memory (Markov sources).
- Random access protocols (states = number of backlogged users).
- PageRank-style reliability analysis.

**Exam tip:** A two-state Gilbert channel with good/bad states captures burst errors that an i.i.d. model misses.

## Quick self-check
1. What defines a Markov chain?
   A: The future depends on the past only through the present state (the memoryless property).
2. What is the stationary distribution condition?
   A: π = πP with Σπi = 1.
3. Give two properties of the Poisson process.
   A: Independent increments and exponential interarrival times; superposed Poisson processes remain Poisson.
