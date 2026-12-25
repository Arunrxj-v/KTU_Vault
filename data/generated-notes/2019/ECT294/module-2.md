# Stochastic Processes For Communication (ECT294) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
A stochastic process is a family of random variables indexed by time, used to model noise, data traffic and modulated signals. This module defines the main classes of processes and the tools (autocorrelation, stationarity, ergodicity) needed to describe them statistically.

## Definition and classification
A random process X(t) is an indexed collection {X(t), t ∈ T} of RVs. For a fixed outcome it becomes a deterministic sample function; for a fixed time it is an RV. Processes can be:
- **Continuous-time or discrete-time.**
- **Continuous-valued or discrete-valued** (e.g. a binary data stream is discrete-valued).
- **Deterministic** (every sample function is predictable) or **non-deterministic**.

The statistical description is the set of n-th order distributions F(x1,…,xn; t1,…,tn) for all n and all times.

**Exam tip:** Distinguish a random variable (one time instant) from a random process (a whole waveform) and from a sample function.

## Mean, autocorrelation and autocovariance
For a second-order process:
- Mean: μX(t) = E[X(t)].
- Autocorrelation: RX(t1,t2) = E[X(t1)X(t2)].
- Autocovariance: CX(t1,t2) = RX(t1,t2) − μX(t1)μX(t2).

The autocorrelation measures how strongly values at two times resemble each other; RX(τ) at τ = 0 is the mean-square value. Properties: RX(0) ≥ |RX(τ)| (for WSS processes) and RX(−τ) = RX(τ) for real processes.

**Exam tip:** For a process X(t) = A cos(2πfct + θ), θ uniform, show that RX(τ) = (A²/2) cos(2πfcτ).

## Stationarity
- **Strict-sense stationary (SSS):** all n-th order distributions are invariant to a time shift.
- **Wide-sense stationary (WSS):** the mean is constant and the autocorrelation depends only on τ = t1 − t2. WSS is what most engineering analysis uses because it only requires second-order statistics.

A process can be WSS but not SSS (e.g. non-Gaussian marginals); SSS with finite second moments implies WSS.

**Exam tip:** Check WSS in two steps: constant mean, and RX depending only on the time difference.

## Ergodicity
An ergodic process is one whose time averages equal ensemble averages. For a WSS process, mean ergodicity requires that the time average of the autocorrelation over τ equals μX², i.e. lim(T→∞) (1/T)∫0^T C(τ)dτ = 0.

Ergodicity lets us measure the statistics from a single long record, which is the basis of practical measurement.

**Exam tip:** A process with a random constant component (X(t) = A, A random) is WSS but not mean-ergodic.

## Important processes
- **Gaussian process:** every finite set of samples is jointly Gaussian; fully specified by its mean and autocorrelation.
- **White noise:** RX(τ) = (N0/2)δ(τ), flat PSD, infinite power (idealised).
- **Poisson process:** discrete events with independent increments and exponential interarrival times.
- **Markov process:** the future depends on the past only through the present state.
- **Binary random signal:** X(t) = Σ ak p(t − kT), with independent data ak.

## Quick self-check
1. Define a WSS process.
   A: A process with constant mean and autocorrelation depending only on the time difference.
2. What is the condition for mean ergodicity?
   A: The time average over τ of the autocovariance must tend to zero as the observation length grows.
3. Is white noise WSS?
   A: Yes, in the wide sense: zero mean and RX(τ) = (N0/2)δ(τ), though its power is infinite.
