# SOLID STATE DEVICES (ECT201) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The PN junction is the building block of diodes and transistors. This module covers its electrostatics, biasing and the ideal diode law, then the BJT's transistor action and current components.

## PN junction: contact potential, field and charge distribution
- Carrier diffusion across the junction leaves fixed ionized dopants, forming the space-charge (depletion) region with an electric field and a built-in potential.
- Contact potential: V_bi = (kT/q) ln(N_A N_D / n_i²).
- In the depletion approximation the field is linear across the region and the potential is quadratic; the depletion width is W = √(2ε(V_bi − V_A)/q · (1/N_A + 1/N_D)).
- Charge neutrality across the junction: q N_A x_p = q N_D x_n.

## Biasing, energy band diagrams and the ideal diode equation
- Forward bias lowers the barrier to V_bi − V_A; reverse bias raises it to V_bi + V_R.
- Energy-band diagram: the band edges bend across the junction; under forward bias the electron and hole quasi-Fermi levels split by qV_A.
- Ideal diode equation: I = I_s (e^(qV_A/kT) − 1), with I_s = qA n_i² (D_p/(L_p N_D) + D_n/(L_n N_A)).
- The reverse saturation current I_s is voltage-independent in the ideal model and roughly doubles every 10 °C.
**Exam tip:** deriving I_s from minority-carrier diffusion with the continuity equation is a standard long question; state the depletion-approximation assumptions.

## Bipolar junction transistor: action and base-width modulation
- Structure: emitter–base–collector sandwich; in the active mode the emitter–base junction is forward biased and the collector–base junction reverse biased.
- Transistor action: the emitter injects carriers into a thin base; most diffuse across to the collector while the rest recombine in the base.
- Base-width modulation (Early effect): a larger V_CB widens the collector depletion region, reducing the effective base width → higher β and collector current; the output curves slope upward (Early voltage V_A).

## Current components in a BJT
- Emitter current: I_E = I_Ep (holes injected into the emitter) + I_En (electrons injected into the base).
- Base current: I_B = I_E − I_C = base recombination + injection from base to emitter.
- Collector current: I_C = transported I_En − I_CBO.
- Current gain: α = I_C/I_E = γ α_T and β = α/(1 − α) = I_C/I_B.
- Emitter injection efficiency γ = I_En/(I_En + I_Ep); transport factor α_T.
- Example: α = 0.98 gives β = 0.98/0.02 = 49.
**Exam tip:** the α→β conversion and the derivation of I_C in terms of base width and diffusion lengths are standard 9-mark questions.

## Quick self-check
1. Give the built-in potential formula. - V_bi = (kT/q) ln(N_A N_D / n_i²).
2. Why is the base made thin in a BJT? - So most injected carriers cross to the collector without recombining, keeping the transport factor near unity.
3. If α = 0.98, what is β? - β = α/(1 − α) = 49.
