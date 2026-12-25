# Engineering Mechanics (GBEST213) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces mechanical vibration: free and forced vibration, degrees of freedom, simple harmonic motion, and the spring-mass model with period, stiffness and frequency. It closes with simple numerical problems for a single-degree-of-freedom system.

## Free and forced vibration, degree of freedom
**Vibration** is oscillation about an equilibrium position. **Free vibration** occurs when a system disturbed from equilibrium oscillates under its own restoring forces; **forced vibration** occurs when an external time-varying excitation drives it.
- Natural frequency is a property of the system; under forced excitation the response includes natural and forcing components.
- **Damping** dissipates energy, so free vibration decays; forced vibration settles to a steady response.
- The **degree of freedom** is the number of independent coordinates needed to describe the configuration of a vibrating system; a simple spring-mass system has one.

## Simple harmonic motion
**SHM** is motion in which the acceleration is proportional to displacement and directed towards the equilibrium position: a = -ω²x.
- Displacement: x = A sin(ωt + φ), where A is amplitude and φ the initial phase.
- Velocity is maximum at the equilibrium position; acceleration is maximum at the extremes.
- Period T = 2π/ω and frequency f = 1/T = ω/2π.

## Spring-mass model
For a mass m on a spring of stiffness k (Hooke's law F = -kx), Newton's second law gives m ẍ = -kx.
- Equation of motion: ẍ + (k/m) x = 0.
- Angular natural frequency: ωn = √(k/m).
- Period: T = 2π√(m/k); frequency: fn = (1/2π)√(k/m).
- For springs in parallel the stiffness adds (ke = k1 + k2); for springs in series 1/ke = 1/k1 + 1/k2.
**Exam tip:** A mass hanging on a spring has static deflection δ = mg/k, and T = 2π√(δ/g) follows directly.

## Stiffness, period and frequency
**Stiffness** k is the restoring force per unit displacement (N/m). It increases the natural frequency, since ωn = √(k/m); increasing mass lowers it. **Period** T is the time for one complete cycle, and **frequency** f is cycles per second (Hz). These three quantities are used to compare a real machine element with its equivalent spring-mass model.

## Simple numerical problems (single degree of freedom)
- Given m = 2 kg and k = 200 N/m: ωn = √(200/2) = 10 rad/s, fn = 10/2π ≈ 1.59 Hz, T ≈ 0.63 s.
- Given a static deflection δ = 2 mm: T = 2π√(0.002/9.81) ≈ 0.09 s.
- Given a helical spring with both ends fixed or connected in series, first find the equivalent stiffness, then apply the standard formulas.
**Exam tip:** Keep units in SI (kg, m, N/m) and carry rad/s versus Hz carefully - mixing them is the commonest error.

## Quick self-check
1. Unit of angular frequency? — rad/s.
2. Does adding mass increase or decrease natural frequency? — Decrease.
3. Period of a spring-mass system with m = 1 kg, k = 100 N/m? — T = 2π√(1/100) ≈ 0.63 s.
