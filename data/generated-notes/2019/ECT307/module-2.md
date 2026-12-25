# CONTROL SYSTEMS (ECT307) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module analyses system response in the time domain. It covers standard test signals, first- and second-order responses, the time-domain specifications of underdamped systems, and steady-state error with static error coefficients.

## Standard Test Signals
- Impulse: δ(t), transform 1 - tests transient nature.
- Step: u(t), transform 1/s - the most common test; gives the step response.
- Ramp: t·u(t), transform 1/s² - tests tracking of a steadily changing input.
- Parabolic: t²/2, transform 1/s³.
- Sinusoidal: used for frequency response. Standard signals let designers compare systems on a common basis.

## Time Response of First-Order Systems
For G(s) = 1/(τs + 1) (time constant τ):
- Unit step: c(t) = 1 − e^{−t/τ}; rises to 63.2% at t = τ, 95% at 3τ, 98% at 4τ.
- Unit ramp: c(t) = t − τ + τe^{−t/τ}; steady-state error to a ramp = τ.
- Unit impulse: c(t) = (1/τ)e^{−t/τ}.
- A first-order system has no overshoot; its step response is monotonic.
- **Exam tip:** know that τ sets both speed and (for a ramp) steady-state error.

## Time Response of Second-Order Systems
Standard form: G(s) = ω_n²/(s² + 2ζω_n s + ω_n²), with natural frequency ω_n and damping ratio ζ. Poles s = −ζω_n ± jω_n√(1 − ζ²).
- For unit step:
  - Undamped (ζ = 0): c(t) = 1 − cos(ω_n t) - sustained oscillation.
  - Underdamped (0 < ζ < 1): c(t) = 1 − (e^{−ζω_n t}/√(1−ζ²)) sin(ω_d t + θ), ω_d = ω_n√(1−ζ²), θ = cos⁻¹ζ - decaying oscillation with overshoot.
  - Critically damped (ζ = 1): c(t) = 1 − e^{−ω_n t}(1 + ω_n t) - fastest response without overshoot.
  - Overdamped (ζ > 1): two real poles; sluggish, no overshoot.
- **Exam tip:** for a given denominator, read off ω_n, ζ and classify the response.

## Time Domain Specifications
For an underdamped second-order system:
- Delay time t_d ≈ (1 + 0.7ζ)/ω_n.
- Rise time (0-100%): t_r = (π − θ)/ω_d, with θ = cos⁻¹ζ.
- Peak time: t_p = π/ω_d.
- Maximum peak overshoot: M_p = e^{−ζπ/√(1−ζ²)} (percent = 100·M_p).
- Settling time (2% band): t_s ≈ 4/(ζω_n) (≈ 3/(ζω_n) for 5%).
- These show the trade-offs: larger ζ reduces overshoot but slows response.

## Steady-State Error and Static Error Coefficients
For a unity-feedback system with forward transfer G(s), E(s) = R(s)/(1 + G(s)).
- Step input: e_ss = 1/(1 + K_p), K_p = lim_{s→0} G(s) - position error constant.
- Ramp input: e_ss = 1/K_v, K_v = lim_{s→0} sG(s) - velocity error constant.
- Parabolic input: e_ss = 1/K_a, K_a = lim_{s→0} s²G(s) - acceleration error constant.
- A type-0 system has finite step error and infinite ramp error; type 1 has zero step error and finite ramp error; type 2 has zero ramp error.
- Final value theorem: e_ss = lim_{s→0} sE(s), valid only if the closed-loop system is stable.
- **Exam tip:** check stability before quoting a steady-state error - an unstable system has no meaningful e_ss.

## Quick self-check
1. What is the peak overshoot of an underdamped second-order system with ζ = 0.5? - M_p = e^{−0.5π/√0.75} ≈ 0.163, i.e. about 16.3%.
2. What error does a type-1 system have for a step input? - Zero steady-state error.
3. At what time does a first-order step response reach 63.2%? - At t equal to one time constant τ.
