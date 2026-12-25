# Analysis Of Power Converters (HNEET409) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
DC-DC converters transform one DC level into another by switching and energy storage. This module analyses the buck, boost and buck-boost families in continuous and discontinuous conduction.

## Buck Converter
The buck (step-down) converter chops the input and low-pass filters it.
- In continuous conduction mode (CCM), V_o = D V_s with duty ratio D.
- Inductor ripple current is V_s D (1 - D) / (L f_s).
- The switch sees the input voltage plus the diode drop; the output is always lower than the input.
- Output capacitor ripple is approximately the inductor ripple divided by 8 C f_s.

## Boost Converter
The boost converter stores energy in the inductor while the switch is on and delivers it to the output when off.
- CCM gain: V_o = V_s / (1 - D), always above the input.
- Inductor ripple is V_s D / (L f_s).
- Input current is continuous, a practical advantage for supply-side harmonics.
- A right-half-plane zero appears in the control-to-output transfer function, complicating feedback.

## Buck-Boost and Cuk Converters
These can invert the polarity and either raise or lower the voltage.
- Buck-boost CCM gain: V_o = -D V_s / (1 - D); the output polarity is inverted.
- The Cuk converter uses two inductors and a coupling capacitor for continuous input and output currents.
- Duty ratio sets the conversion ratio, but parasitic resistances limit the extremes.
- The boundary between CCM and DCM occurs when half the inductor ripple equals the output current.

## Analysis in Discontinuous Conduction
At light load the inductor current falls to zero each cycle.
- DCM gains depend on load as well as duty ratio, typically through a parameter K = 2 L f_s / R.
- The transfer characteristic becomes load-dependent, complicating regulation.
- The diode turns off naturally, reducing switching loss but raising peak currents.
- Isolated variants such as flyback and forward derive from these families by adding a transformer.

## Quick self-check
1. **Buck and boost gains in CCM?** Buck D, boost 1 / (1 - D).
2. **When does a converter enter DCM?** When the inductor current reaches zero before the next switching cycle.
3. **Why is the boost input current attractive?** It is continuous, reducing supply harmonics.
