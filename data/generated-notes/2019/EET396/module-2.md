# Analysis Of Power Electronic Circuits (EET396) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Rectifiers convert AC into DC and form the entry stage of most power supplies and many drives. This module covers uncontrolled and phase-controlled rectifiers, their waveforms, and the performance measures - average output, ripple and power factor - used to assess them.

## Uncontrolled rectifiers
- Half-wave with R load: Vdc = Vm/π, with large ripple.
- Full-wave centre-tap or bridge: Vdc = 2Vm/π, with ripple at twice the supply frequency.
- With a capacitor filter the output approaches Vm with a small ripple, but the diode conducts in short, high-current pulses.
- With an RL load the current is smoother and more continuous.

**Exam tip:** For a bridge rectifier on a sine input, Vdc = 2Vm/π ≈ 0.637Vm, while the RMS input is Vm/√2.

## Phase-controlled rectifiers
- A firing angle α delays thyristor conduction.
- Semi-converter (half controlled): Vdc = (Vm/π)(1 + cos α).
- Fully controlled single-phase bridge: Vdc = (2Vm/π)cos α.
- For α > 90° the output becomes negative - the basis of the line-commutated inverter.
- Discontinuous and continuous current modes give different formulas.

## Three-phase rectifiers
- Six-pulse bridge: six thyristors, ripple at six times the supply frequency; Vdc = (3Vml/π)cos α, where Vml is the line-to-line peak.
- Twelve-pulse arrangements with transformers cancel lower harmonics.
- Used in HVDC, large drives and electrolysis.

## Performance measures
- Average (DC) output and RMS output.
- Ripple factor = √(Vrms² − Vdc²)/Vdc.
- Form factor = Vrms/Vdc; crest factor = peak/RMS.
- Transformer utilisation factor (TUF), power factor and input-current THD.
- Supply effects: current harmonics and displacement factor; passive filters and power-factor correction improve power quality.

## Applications
- DC power supplies, battery chargers, HVDC terminals, electrolysis and field supply for synchronous machines.
- Controlled rectifiers also give adjustable DC for motor drives.
- Capacitor-filter ripple for a full-wave rectifier is approximately Vr(pp) ≈ Io/(2fC).

## Quick self-check
1. Vdc of a single-phase fully controlled bridge at α = 0? - 2Vm/π.
2. Define ripple factor. - The RMS of the AC component divided by the DC average.
3. What happens for α > 90° with an active load? - The output voltage becomes negative - inverter operation.
