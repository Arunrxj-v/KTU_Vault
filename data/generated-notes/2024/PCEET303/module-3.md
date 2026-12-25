# DC Machines & Transformers (PCEET303) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the single-phase transformer: the emf equation, no-load and on-load behaviour, equivalent circuit and regulation, losses and efficiency, and the standard tests that determine them.

## Single-phase transformer: principle and emf equation
A transformer transfers power between two windings by mutual induction at the same frequency. With core flux φ = φm sinωt, the induced emf is e = −N dφ/dt, giving rms E = 4.44 f N φm = 4.44 f N Bm A. The turns ratio is K = N1/N2 = V1/V2 = I2/I1 for the ideal transformer. An ideal transformer has no losses, no leakage and infinite magnetising inductance; a practical one has copper and core losses, leakage flux and a finite magnetising current.

**Exam tip:** 4.44 = √2π; if a question gives frequency and maximum flux, the emf follows directly.

## No-load and on-load operation
At no load the primary draws a small magnetising current whose phasor diagram has core-loss and magnetising components; the secondary voltage is nearly the primary voltage times K. On load, secondary current produces a demagnetising mmf that the primary compensates, so primary current has a load component plus the no-load component. Phasor diagrams for lagging, unity and leading loads show the drops across winding resistance and leakage reactance. Voltage regulation is the change from no-load to full-load secondary voltage as a fraction of no-load voltage. The equivalent circuit refers all quantities to one side (for example R02 = R2 + R1/K²) with a shunt magnetising branch.

**Exam tip:** The approximate regulation formula Vreg ≈ I2(R02 cosφ ± X02 sinφ)/V20 uses + for lagging and − for leading loads.

## Losses, efficiency and maximum efficiency
Copper losses (I²R) vary with the square of load; core losses (hysteresis and eddy current) are nearly constant at fixed voltage and frequency. Efficiency is η = Pout/(Pout + Pcu + Pi). Differentiation shows maximum efficiency when copper loss equals core loss, at the load fraction √(Pi/Pcu,full). Distribution transformers are often designed for maximum efficiency below full load because their average load is lower; all-day efficiency weights energy over 24 hours.

**Exam tip:** Maximum efficiency is not at full load; quote the condition and the load fraction.

## Testing
The polarity test (DC kick or AC voltmeter) identifies corresponding terminals so transformers can be paralleled. The open-circuit test applies rated voltage to one winding with the other open; it gives core loss and magnetising-branch parameters. The short-circuit test applies a small voltage at rated current with the other winding shorted; it gives full-load copper loss and the series parameters. Sumpner's (back-to-back) test loads two identical transformers against each other, so only losses are drawn from the supply; it measures full-load copper and core losses accurately without a load bank. Separation of losses varies voltage at constant frequency (core loss ∝ V²) and frequency at constant voltage to split hysteresis and eddy losses.

**Exam tip:** Remember which test gives which loss: OC → core, SC → copper.

## Quick self-check
1. What is the emf equation? E = 4.44 f N φm.
2. When does a transformer reach maximum efficiency? When copper loss equals core loss.
3. What does the short-circuit test measure? Full-load copper loss and series impedance.
