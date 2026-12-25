# Network Analysis And Synthesis (EET292) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
When a switch changes a network, currents and voltages evolve from their initial to their final values according to the energy-storage elements. This module solves first-order RL and RC transients, classifies second-order RLC behaviour, and introduces the Laplace method.

## First-order circuits
- RC charging: v(t) = V∞ + (V0 − V∞)e^(−t/τ), with τ = RC.
- RL current: i(t) = I∞ + (I0 − I∞)e^(−t/τ), with τ = L/R.
- The time constant τ is the time to complete 63.2% of the change.
- Capacitor voltage and inductor current cannot jump.

**Exam tip:** Solve every first-order transient in three steps - initial value, final value, time constant.

## Second-order RLC circuits
For a series RLC circuit the characteristic equation is s² + (R/L)s + 1/(LC) = 0, with α = R/(2L) and ω0 = 1/√(LC).
- Overdamped (α > ω0): two real roots, slow non-oscillatory response.
- Critically damped (α = ω0): fastest response without overshoot.
- Underdamped (α < ω0): damped sinusoid, ringing.
- Undamped (α = 0): sustained oscillation.

## Laplace transform method
- Transform the circuit including initial conditions: a capacitor becomes 1/sC with a V0/s source, an inductor becomes sL with a −L·i0 source.
- Solve algebraically for V(s) or I(s), then invert by partial fractions.
- Initial and final value theorems check the result: v(0+) = lim(s→∞) sV(s) and v(∞) = lim(s→0) sV(s).

## Initial conditions
- In DC steady state before switching, capacitors act as open circuits and inductors as short circuits.
- vC(0−) and iL(0−) become the initial sources for the transient.
- At t = 0+, replace C by a voltage source and L by a current source, then solve the resistive circuit.

A tiny example: 10 V switched onto 100 Ω and 1 μF gives τ = 0.1 ms, and vC reaches 6.32 V after one time constant.

## Quick self-check
1. Time constant of an RC circuit with R = 2 kΩ and C = 1 μF? - τ = 2 ms.
2. What does critical damping give? - The fastest approach to the final value without oscillation.
3. Which quantities cannot change instantaneously? - Capacitor voltage and inductor current.
