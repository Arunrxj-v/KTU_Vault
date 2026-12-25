# Electrical Drives & Control For Automation (EE311) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the transformer: the principle of operation, the emf equation, vector diagrams, losses and efficiency, the open-circuit and short-circuit tests, equivalent circuits and efficiency calculations including maximum and all-day efficiency. It also introduces autotransformers, constant voltage transformers and instrument transformers.

## Principle of operation
A transformer transfers electrical energy between two windings at the same frequency by mutual induction. Alternating current in the primary produces an alternating mutual flux in the laminated core; that flux links the secondary and induces an emf there. There is no rotating part and ideally no change in frequency. For an ideal transformer V₁/V₂ = N₁/N₂ = I₂/I₁.

## EMF equation
The flux is sinusoidal: Φ = Φ_m sin ωt. The rms induced emf in one turn is 4.44fΦ_m, so for N turns:

**E = 4.44 f Φ_m N volts**

Hence E₁ = 4.44fΦ_mN₁ and E₂ = 4.44fΦ_mN₂, giving E₁/E₂ = N₁/N₂ = K (turns ratio).

## Vector diagrams
- **No-load:** the primary current has a magnetising component and a core-loss component; the no-load current lags the voltage by nearly 90°.
- **On load:** the secondary current sets up its own mmf; the primary current supplies the load mmf plus the no-load component. Vector diagrams for resistive, inductive and capacitive loads show how the voltage drops shift with load.

## Losses and efficiency
- **Iron losses (constant):** hysteresis and eddy current, reduced by laminations and grain-oriented steel.
- **Copper losses (variable):** I²R in both windings.

**η = output / (output + copper loss + iron loss)**

## OC and SC tests
- **Open-circuit test:** secondary open, rated voltage on primary. Gives no-load current, power and hence R₀ and X₀ (core-loss and magnetising branches).
- **Short-circuit test:** secondary shorted, reduced primary voltage. Gives full-load copper loss and equivalent resistance and reactance referred to one side.

Together they allow the equivalent circuit and efficiency at any load to be predicted without loading the transformer.

## Equivalent circuit and efficiency calculations
The transformer is modelled as an ideal transformer plus series impedance R_eq + jX_eq and shunt branch R₀ and X₀. Efficiency at load current I and power factor cos φ:

**η = (V₂I cosφ) / (V₂I cosφ + P_iron + I²R_eq)**

## Maximum efficiency
Efficiency is maximum when **copper loss = iron loss**. This occurs at a load fraction k = √(P_iron/P_copper,full).

## All-day efficiency
For distribution transformers the load varies through the day, so **all-day efficiency = energy output in 24 h / energy input in 24 h**. Iron loss is present all day, copper loss only while loaded - hence energy-based efficiency is lower than instantaneous efficiency.

## Autotransformer and special transformers
- **Autotransformer:** one winding acts as both primary and secondary; it saves copper and has better regulation, but provides no electrical isolation. Used for variable voltage (Variac) and motor starting.
- **Constant voltage transformer (CVT):** a ferroresonant transformer with a resonant tank that holds the output nearly constant despite input variation.
- **Instrument transformers:** current transformer (CT) and potential transformer (PT) scale high currents and voltages down for measurement and protection.

**Exam tip:** For efficiency numericals, compute iron loss from the OC test and full-load copper loss from the SC test; then use the maximum-efficiency condition to find the load fraction.

## Quick self-check
1. Derive E = 4.44fΦ_mN. From rms of sinusoidal flux linkage per turn, 4.44 = 2π/√2.
2. When is transformer efficiency maximum? When copper loss equals iron loss.
3. Why is all-day efficiency lower than full-load efficiency? Iron loss continues for all 24 hours while the load varies.
