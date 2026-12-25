# ANALOG CIRCUITS (ECT202) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers wave-shaping with RC networks and diodes, and the biasing of BJT and MOSFET stages. It develops the response of first-order RC filters to step inputs, diode clipping and clamping circuits, and the DC load-line method for setting a stable operating point.

## RC differentiating and integrating circuits
- **Differentiator (highpass, C series - R shunt):** for pulse widths long compared with tau = RC, the output across R approximates the derivative; it also amplifies noise.
- **Integrator (lowpass, R series - C shunt):** for tau much larger than the pulse width, the output across C approximates the integral (square in, triangle out).
- **Condition:** differentiator: tau << pulse width; integrator: tau >> pulse width - the same circuit, different timescales.

## First-order RC lowpass and highpass for step input
- **Lowpass (R-C, output across C):** transfer function V0/Vi = 1/(1 + j omega RC); cutoff frequency f_H = 1/(2 pi RC).
- **Highpass (C-R, output across R):** V0/Vi = j omega RC/(1 + j omega RC); cutoff f_L = 1/(2 pi RC).
- **Step response of lowpass:** v0(t) = V (1 - e^(-t/RC)) - exponential rise.
- **Rise time t_r** (10% to 90%) = 2.2 RC.
- **Bandwidth B = f_H = 1/(2 pi RC) = 0.35/t_r** - the rise-time-bandwidth product for a first-order system.
**Exam tip:** Derive t_r = 2.2 tau from the 10-90% points and quote BW x t_r ~ 0.35.

## Diode clipping and clamping circuits
- **Clipping (limiter):** removes part of the waveform above or below a level; series or shunt configurations; biased clippers set the level with a battery.
- **Clamping:** shifts the whole waveform to a new DC level without changing its shape, using a diode, capacitor and resistor with tau = RC >> period; a positive clamp shifts the minimum to a chosen level.
- Example: a square wave of amplitude A clamped by an ideal diode and a DC source VB gives peak levels VB and VB + 2A (positive clamp), or VB - 2A and VB (negative clamp).

## BJT/MOSFET biasing: need and load line
- **Need for biasing:** to set a quiescent point (Q-point) in the active region for distortion-free amplification, stable against temperature and device spread.
- **DC load line:** for the output circuit V_CE = V_CC - I_C R_C; the line joins (V_CC, 0) and (0, V_CC/R_C); the Q-point is fixed by the base drive.
- Temperature (V_BE ~ -2 mV/K, rising beta) shifts the Q-point; stability requires emitter resistance or divider feedback.

## BJT biasing circuits: fixed bias and voltage divider
- **Fixed bias:** I_B = (V_CC - V_BE)/R_B, I_C = beta I_B, V_CE = V_CC - I_C R_C. Simple, but Q depends strongly on beta - poor stability.
- **Voltage-divider bias (potential divider):** with R1, R2 and R_E, the base voltage V_B ~ V_CC R2/(R1 + R2) if the divider current >> I_B; then V_E = V_B - V_BE, I_E = V_E/R_E ~ I_C, and V_CE = V_CC - I_C(R_C + R_E). Excellent stability: I_C depends on resistor ratios, not beta.
- **Design:** choose V_E ~ 0.1 V_CC and I_C, so R_E = V_E/I_E; set V_B and the R1-R2 divider; choose R_C from the desired V_CE; verify I_divider >= 10 I_B.

## MOSFET biasing
- NMOS in saturation: I_D = (1/2) k_n (V_GS - V_TN)^2, with k_n = mu_n C_ox (W/L), and V_DS = V_DD - I_D R_D.
- **Methods:** gate divider bias, source bias with R_S (stabilises I_D against V_T variation) and two-supply bias.
- Check saturation: V_DS > V_GS - V_TN; otherwise the device is in triode.

## Quick self-check
1. What is the rise time of a first-order RC lowpass for a step input? - t_r = 2.2 RC.
2. Why is voltage-divider bias more stable than fixed bias? - I_C is set mainly by resistor ratios and V_E, weakly dependent on beta.
3. What does a clamper change and what does it preserve? - It shifts the DC level while preserving the waveform shape and peak-to-peak amplitude.
