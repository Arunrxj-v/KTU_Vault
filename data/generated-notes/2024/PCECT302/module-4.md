# Solid State Devices (PCECT302) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines what happens when the MOSFET is shrunk: scaling rules, subthreshold behaviour, short-channel effects, and the device structures used to keep control of the channel. It closes with MESFET and FinFET operation and their advantages.

## MOSFET scaling
Scaling shrinks device dimensions to raise packing density and speed and to reduce cost per function. In constant-voltage scaling all dimensions are divided by S while voltages stay fixed, so electric fields and power density rise by S and reliability worsens. In constant-field scaling, dimensions and voltages are both divided by S and doping is multiplied by S, so the field stays constant, power density falls by S², and drain current falls by S. Real technologies lie between these extremes, and threshold voltage must be scaled to retain drive current.

- Constant-field scaling preserves device physics but requires VT scaling.
- Constant-voltage scaling gives higher drive but risks breakdown and hot carriers.
- Short-channel devices depart from the long-channel square law.

**Exam tip:** Tabulate scaling factors for dimensions, voltage, doping, capacitance, current and power density; the comparison is a standard question.

## Subthreshold conduction
Below threshold the surface is in weak inversion and ID is dominated by diffusion, varying exponentially:
ID = I0 exp[(VGS − VT)/(nVT)](1 − exp(−VDS/VT)),
where n is the subthreshold swing factor (1 < n < 2). The subthreshold swing S = 2.303 nVT ≈ 60–70 mV/decade at room temperature; lower is better for switching off. Leakage rises with temperature and with DIBL.

**Exam tip:** S ≈ 60 mV/decade is the diffusion limit at room temperature; remember it is a slope, not a voltage.

## Short-channel effects
Channel-length modulation (CLM): the drain depletion region extends into the channel, reducing the effective length and making ID rise with VDS (λ). Drain-induced barrier lowering (DIBL): the drain field lowers the source barrier, reducing VT as VDS increases and worsening subthreshold leakage. Velocity saturation: at high lateral field v ≈ vsat, so ID becomes nearly linear rather than quadratic in gate overdrive and transconductance falls. Threshold-voltage variations include VT roll-off with shorter L, narrow-width effects, and fluctuations from random dopant placement. Hot-carrier effects: energetic carriers near the drain cause impact ionisation and can be injected into the oxide, degrading gm and VT over time.

- CLM and DIBL both increase output conductance.
- Velocity saturation reduces the current gain expected from scaling.
- Hot-carrier degradation is a reliability issue, not only a performance one.

**Exam tip:** Distinguish CLM (effective length) from DIBL (barrier lowering); the two are often confused.

## MESFET and FinFET
A MESFET uses a Schottky-barrier metal gate on a high-resistivity semiconductor (typically GaAs), with ohmic source and drain. The gate depletion region modulates the conducting channel; with negative gate bias the channel narrows and can pinch off. Advantages include high electron mobility, semi-insulating substrates for low parasitics, and good high-frequency performance; drawbacks include limited gate swing and lower power handling.

A FinFET wraps the gate around a thin fin on two or more sides, giving much better electrostatic control of the channel. This suppresses short-channel effects, allows a lower supply voltage and leakage, and gives higher drive per footprint at advanced nodes. Challenges include fin-width quantisation, complex processing, and heat removal from the narrow fin.

**Exam tip:** Compare on a table: gate control, leakage, process complexity and frequency performance.

## Quick self-check
1. How does constant-field scaling affect power density? It falls by S² because both voltage and current scale down.
2. What is the subthreshold swing limit at room temperature? About 60 mV per decade of current.
3. Why is a FinFET better than a planar MOSFET? The wrapped gate gives superior electrostatic control, suppressing short-channel effects.
