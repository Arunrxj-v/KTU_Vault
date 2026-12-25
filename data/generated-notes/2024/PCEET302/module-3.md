# Circuits & Networks (PCEET302) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module uses the Laplace transform to analyse transients in RL, RC and RLC circuits with DC and sinusoidal excitation and with initial conditions. It emphasises transformed circuits, the time constant, and the classification of RLC damping.

## Laplace transform review
The one-sided Laplace transform F(s) = ∫0∞ f(t)e^(−st)dt converts time-domain differential equations into algebraic equations. Key pairs: 1 → 1/s, e^(−at) → 1/(s + a), sinωt → ω/(s² + ω²), and df/dt → sF(s) − f(0−). Initial conditions therefore enter naturally, which is the main advantage for transient analysis. Inverse transforms use partial fractions and the standard table.

**Exam tip:** Always include f(0−) when transforming a derivative; forgetting it is the most common error.

## Transformed circuits
An inductor L with initial current iL(0) becomes impedance sL in series with a voltage source −L iL(0), or sL in parallel with a current source iL(0)/s. A capacitor C with initial voltage vC(0) becomes 1/(sC) in series with vC(0)/s, or in parallel with a current source C vC(0). After drawing the transformed circuit, apply mesh or nodal analysis as for a resistive network, solve for the s-domain unknown, then take the inverse transform.

**Exam tip:** Choose series or parallel initial-condition models to match the surrounding circuit; both are equivalent.

## RL and RC transients with DC excitation
For a first-order circuit, any voltage or current follows x(t) = x(∞) + [x(0+) − x(∞)]e^(−t/τ), with τ = RC for capacitive circuits or L/R for inductive circuits. The natural response is the source-free decay; the forced response is the steady-state DC value. With an initial capacitor voltage, the time constant is found by killing the sources and finding the resistance seen by C; the same applies to L.

- At t = 0+ the capacitor voltage and inductor current cannot jump.
- After five time constants the transient is within about 1% of final value.

**Exam tip:** Find initial values from the circuit just before switching (t = 0−) using DC steady state (capacitor open, inductor short).

## Series RLC transient and damping
For a series RLC with DC excitation the characteristic equation is s² + (R/L)s + 1/(LC) = 0, with α = R/(2L) and ω0 = 1/√(LC). If α > ω0 the response is overdamped (two real roots, slow non-oscillatory approach); α = ω0 is critically damped (fastest approach without oscillation); α < ω0 is underdamped (decaying oscillation at ωd = √(ω0² − α²)); α = 0 is undamped (sustained oscillation). The solution is the steady-state value plus the natural response found by partial fractions.

**Exam tip:** Classify damping by comparing α with ω0 before solving; the form of the inverse transform depends on it.

## Sinusoidal excitation
With a sinusoidal source and zero initial conditions, transform the source (for example Vm sinωt → Vmω/(s² + ω²)), solve the transformed circuit, and invert. The result is a forced sinusoidal term at the source frequency plus a natural transient term at the circuit poles; the transient decays with the circuit time constant or damping, leaving the steady-state AC response. The steady-state part can be checked against phasor analysis.

**Exam tip:** If only the steady-state response is asked, use phasors directly; use Laplace when the transient or an initial condition matters.

## Quick self-check
1. What is the transformed model of an inductor with initial current? sL in series with −L i(0), or sL in parallel with i(0)/s.
2. What distinguishes underdamped from overdamped? α < ω0 (underdamped) versus α > ω0 (overdamped).
3. Why cannot capacitor voltage jump at switching? That would require infinite current.
