# DC Machines & Transformers (EET202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the single-phase transformer: construction, emf equation, equivalent circuit and phasor diagrams, voltage regulation and efficiency, and the standard tests (polarity, open-circuit, short-circuit, Sumpner's) used to determine parameters and losses.

## Construction and principle of operation
- Core type and shell type laminated cores (hysteresis and eddy-current losses reduced by lamination and silicon steel).
- Windings: primary and secondary, concentric or sandwich.
- Principle: a varying AC supply produces mutual flux, which induces emfs in both windings by Faraday's law (e = -N dphi/dt).

## EMF equation
E = 4.44 f N phi_max, where f is frequency, N the turns, phi_max the peak flux. Hence E1/E2 = N1/N2 = a (turns ratio).

## Ideal and practical transformer
- Ideal: no losses, no leakage, infinite permeability, zero winding resistance; V1/V2 = N1/N2 and I1/I2 = N2/N1.
- Practical: winding resistance, leakage reactance, finite magnetising current (Im magnetises, Iw supplies hysteresis/eddy loss), and core loss.

## No-load and on-load operation, phasor diagrams
On no load I0 lags V1 by nearly 90 degrees; I0 = sqrt(Iw^2 + Im^2). On load the secondary current I2 = V2/ZL sets the primary load component I1' = I2/a to balance the mmf, so I1 = I0 + I1'. Phasor diagrams are drawn for resistive, inductive and capacitive loads - regulation can even become negative for leading capacitive loads.

## Equivalent circuit and voltage regulation
Winding resistance and leakage reactance are referred to one side: R01 = R1 + a^2 R2, X01 = X1 + a^2 X2, with the magnetising branch in parallel at the primary terminals.
- Voltage regulation = (V2(no-load) - V2(full-load)) / V2(full-load) * 100%, approximately (I2 R01 cos(phi) + I2 X01 sin(phi))/V1.
- A lower regulation means a stiffer output.

## Losses and efficiency
- Core (iron) loss is constant with load; copper loss varies as I^2.
- Output / (output + core loss + copper loss).
- Maximum efficiency when copper loss = core loss, i.e. at load current I = sqrt(Pi/Pcu,FL).
- All-day efficiency (for distribution transformers) weights energy over 24 hours: kWh output / kWh input.
**Exam tip:** Always state the condition for maximum efficiency before optimising.

## Testing: polarity, OC, SC, Sumpner's
- Polarity test: determines the relative polarity of the windings before paralleling or connecting.
- Open-circuit (no-load) test: rated voltage on one winding, other open - gives core loss (and magnetising branch parameters).
- Short-circuit test: reduced voltage with the other winding shorted - gives copper loss at rated current and series parameters.
- Sumpner's (back-to-back) test: two identical transformers loaded against each other - true full-load heating test with little energy drawn; measures temperature rise as well as losses.
- Separation of losses: core loss from OC test at various voltages, copper loss from SC test at various currents.

## Quick self-check
1. Write the transformer emf equation. - E = 4.44 f N phi_max.
2. What does the open-circuit test measure? - Core loss and magnetising current parameters.
3. When is transformer efficiency maximum? - When copper loss equals core loss.
