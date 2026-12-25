# ANALOG CIRCUITS (ECT202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers single-stage and multistage amplifiers: the RC-coupled CE amplifier, the hybrid-pi model at low, mid and high frequencies, the Miller effect and gain-bandwidth figures, MOSFET CS amplifiers with different loads, and cascading effects including the cascode.

## Design of the RC-coupled CE amplifier
- Stages: input coupling capacitor, base bias network (voltage-divider bias), CE transistor with R_C and R_E (bypassed), output coupling capacitor.
- Coupling capacitors block DC and pass AC; the bypass capacitor raises mid-band gain.
- **Design:** centre the Q-point on the AC load line for maximum symmetric swing; choose I_C, V_CE, then resistors from the bias equations; coupling-capacitor cutoffs must lie well below the signal band.
- The AC load is R_C parallel R_L, so the AC load line is steeper than the DC one.

## Hybrid-pi model and small-signal analysis of CE amplifier
- **Mid-band hybrid-pi model:** r_pi = beta/gm = V_T/I_B, gm = I_C/V_T, r_o = V_A/I_C, plus base resistance r_x and capacitances C_pi, C_mu.
- **CE amplifier results (bypassed emitter):** voltage gain A_v = -gm (R_C || R_L || r_o), input resistance R_in = r_pi (with bias network in parallel), output resistance R_out ~ R_C || r_o.
- Unbypassed emitter: A_v ~ -R_C/(R_E + r_e), more stable but lower; R_in rises to r_pi + (beta + 1)R_E.
- **Low frequency:** gain falls because coupling and bypass capacitors increase reactance; each capacitor gives a pole.

## High-frequency hybrid-pi model, Miller effect and fT
- At high frequencies C_pi and C_mu shunt the signal; C_mu is multiplied by (1 + |A_v|) at the input - the **Miller effect** - creating a dominant input pole and reducing bandwidth.
- **Short-circuit current gain:** h_fe(f) = beta0/(1 + j f/f_beta), falling at 20 dB/decade above f_beta.
- **f_beta** (beta cutoff): frequency where |h_fe| = beta0/sqrt(2), i.e., f_beta = 1/(2 pi r_pi (C_pi + C_mu)).
- **Unity gain bandwidth f_T:** |h_fe| = 1 at f_T = gm/(2 pi (C_pi + C_mu)) ~ beta0 f_beta; the gain-bandwidth product of the device.
- **Stage bandwidth:** f_H ~ 1/(2 pi R_s' C_in,Miller), set by the Miller capacitance.

## MOSFET amplifiers: CS stage
- **Design:** bias in saturation with a voltage-divider gate plus source resistor; choose I_D and V_DS.
- **Mid-frequency hybrid-pi (small-signal) model:** gm = sqrt(2 k_n I_D) (saturation), r_o = 1/(lambda I_D).
- **CS with resistor load:** A_v = -gm (R_D || r_o || R_L), R_in ~ R_G (gate is insulated, essentially infinite), R_out = R_D || r_o.
- **CS with current-source load:** A_v = -gm (r_o1 || r_o2); the active load gives high gain at the cost of voltage headroom.
- **CS with diode-connected load:** the diode-connected MOSFET presents 1/gm, so A_v ~ -gm1/gm2 = -sqrt((k_n1 W1/L1)/(k_n2 W2/L2)) - gain set by device geometries.

## Multistage BJT amplifiers and cascading effects
- **Types:** cascade (RC-coupled), direct-coupled, transformer-coupled, cascode (CE-common base), and differential amplifiers.
- **Effect of cascading:** voltage gains multiply (A_total = A1 A2 ... in magnitude), so overall gain rises; bandwidth falls because each stage contributes a pole - for n identical stages, f_H(total) = f_H1 sqrt(2^(1/n) - 1), and the gain-bandwidth product is roughly preserved.
- Input resistance of the first stage and output resistance of the last dominate overall R_in and R_out.

## Cascode amplifier
- CE input stage followed by a common-base stage (or CS-CG in MOS); the upper device isolates the input from the output (reducing Miller multiplication of C_mu).
- **Small-signal results (BJT hybrid-pi):** A_v ~ -gm (R_C || R_L), R_in ~ r_pi, R_out ~ R_C.
- Merits: high gain, high R_out, much improved bandwidth (reduced Miller effect), good isolation; demerit: reduced headroom.

## Quick self-check
1. What is the Miller effect? - Multiplication of a bridging capacitance by (1 + |A_v|) at the input.
2. Define f_T. - The frequency where the short-circuit current gain of the transistor falls to unity, f_T = gm/(2 pi (C_pi + C_mu)).
3. What happens to gain and bandwidth when identical stages are cascaded? - Overall gain multiplies, overall bandwidth decreases.
