# SOLID STATE DEVICES (ECT201) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
As MOSFET dimensions shrink, simple scaling laws break down and short-channel effects appear. This module covers scaling schemes, subthreshold behaviour, short-channel effects, and the MESFET and FinFET alternatives.

## MOSFET scaling
- Need: higher speed, greater density and lower power per function.
- Constant-field scaling: all dimensions scaled by 1/S, voltages also by 1/S and doping by S → internal fields stay constant and device physics is preserved.
- Constant-voltage scaling: dimensions shrink but voltages stay fixed → higher internal fields, mobility degradation and reliability problems.
- The scaling factor S sets the trade-offs; the power–delay product is the usual figure of merit.

## Subthreshold conduction
- Below V_T the channel is weakly inverted and I_D varies exponentially: I_D ≈ I_0 e^((V_GS − V_T)/(n kT/q)).
- Subthreshold swing S = (kT/q) n ln10; the ideal limit at 300 K is ≈ 60 mV/decade.
- Leakage grows for short channels; S degrades with interface traps and short-channel effects.

## Short-channel effects
- Channel length modulation: the saturation-region depletion width extends into the channel, reducing the effective L → I_D increases with V_DS (Early voltage).
- DIBL (Drain Induced Barrier Lowering): the drain field lowers the source barrier → V_T decreases with V_DS → off-state leakage.
- Velocity saturation: at high lateral field v ≈ v_sat, so I_D ∝ (V_GS − V_T) instead of the square law.
- Threshold voltage roll-off: V_T depends on channel length.
- Hot-carrier effects: energetic carriers near the drain inject into the oxide, charging it and degrading V_T and lifetime.

## MESFET and FinFET
- MESFET: a Schottky (metal–semiconductor) gate on a channel such as n-GaAs, with no oxide → fast, widely used in RF; the channel is controlled by pinch-off.
- FinFET: the gate wraps a thin vertical fin on two or three sides (double/triple gate) → much better electrostatic control, lower leakage and reduced short-channel effects; the fin width, more than the gate length, controls threshold behaviour.
**Exam tip:** compare constant-field and constant-voltage scaling, and list four short-channel effects with a one-line explanation each.

## Quick self-check
1. Contrast constant-field and constant-voltage scaling. - Constant-field scaling also scales voltages with dimensions so fields stay constant; constant-voltage scaling keeps voltages fixed and raises internal fields.
2. What is the ideal subthreshold swing at 300 K? - ≈ 60 mV/decade.
3. What is DIBL? - Drain Induced Barrier Lowering: the drain field lowers the source barrier, so V_T falls as V_DS rises.
