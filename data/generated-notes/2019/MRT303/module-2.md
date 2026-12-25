# LINEAR CONTROL SYSTEMS (MRT303) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Time-domain analysis studies how a system responds to standard inputs and how quickly and smoothly it settles. This module covers standard test signals, transient and steady-state response of first- and second-order systems, time-domain specifications, and steady-state error constants.

## Standard test signals
- **Step:** \(r(t)=A\,u(t)\), \(R(s)=A/s\).
- **Ramp:** \(r(t)=At\), \(R(s)=A/s^2\).
- **Parabolic:** \(r(t)=At^2/2\), \(R(s)=A/s^3\).
- **Impulse:** \(r(t)=A\delta(t)\), \(R(s)=A\).

These signals are used because they are easy to generate and their responses reveal speed, damping and accuracy of a system.

**Exam tip:** Remember the Laplace pairs; the final-value theorem then gives steady-state values and errors directly.

## First-order system response
For \(G(s)=K/(Ts+1)\), the unit-step response is \(c(t)=K(1-e^{-t/T})\). The time constant \(T\) is the time to reach 63.2% of the final value; rise time is about \(2.2T\) and settling time (2% band) about \(4T\). The steady-state output is K, so the steady-state error to a unit step is \(1-K\) in a unity-feedback arrangement.

## Second-order system response
Standard form: \(G(s)=\omega_n^2/(s^2+2\zeta\omega_n s+\omega_n^2)\).

- Poles: \(s=-\zeta\omega_n\pm\omega_n\sqrt{\zeta^2-1}\).
- **Underdamped (0<ζ<1):** complex poles, decaying oscillations.
- **Critically damped (ζ=1):** repeated real poles, fastest response without overshoot.
- **Overdamped (ζ>1):** two real poles, sluggish non-oscillatory response.

**Exam tip:** For a step input the underdamped response is \(c(t)=1-\frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t+\beta)\) with \(\beta=\cos^{-1}\zeta\) and \(\omega_d=\omega_n\sqrt{1-\zeta^2}\).

## Time-domain specifications
- Delay time \(t_d\approx(1+0.7\zeta)/\omega_n\)
- Rise time \(t_r=(\pi-\beta)/\omega_d\)
- Peak time \(t_p=\pi/\omega_d\)
- Peak overshoot \(M_p=e^{-\zeta\pi/\sqrt{1-\zeta^2}}\) (percentage = \(100M_p\))
- Settling time \(t_s\approx4/(\zeta\omega_n)\) for the 2% criterion.

\(t_p\) and \(M_p\) depend only on \(\zeta\) and \(\omega_n\); increasing \(\zeta\) reduces overshoot but slows the response.

## Steady-state error and static error constants
For a unity-feedback system with forward transfer function \(G(s)\):
- Position constant \(K_p=\lim_{s\to0}G(s)\), step error \(e_{ss}=1/(1+K_p)\).
- Velocity constant \(K_v=\lim_{s\to0}sG(s)\), ramp error \(e_{ss}=1/K_v\).
- Acceleration constant \(K_a=\lim_{s\to0}s^2G(s)\), parabolic error \(e_{ss}=1/K_a\).

A type-0 system has finite step error, a type-1 system has zero step error and finite ramp error, and a type-2 system has zero ramp error and finite parabolic error.

**Exam tip:** State the system type first - it immediately tells you which error constants are finite or infinite.

## Quick self-check
1. Unit-step response of \(1/(s+2)\)? → \(0.5(1-e^{-2t})\), final value 0.5.
2. Peak time for ζ=0.5, ωn=4 rad/s? → \(t_p=\pi/(4\sqrt{0.75})\approx0.91\) s.
3. Ramp error of a type-1 system with Kv=5? → 0.2.
