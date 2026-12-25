# Basics Of Electrical & Electronics Engineering (EST130) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers magnetic circuits, electromagnetic induction and the fundamentals of alternating current. It develops the analogies between electric and magnetic circuits and the definitions of average and RMS values of waveforms.

## Magnetic Circuits
A magnetic circuit is the path of magnetic flux, usually in iron.

- **MMF (magnetomotive force):** F = N I, in ampere-turns.
- **Field strength (H):** H = F/l = N I/l, A/m.
- **Flux density (B):** B = φ/A, tesla; B = μH, where μ = μ₀μr.
- **Reluctance (S):** S = l/(μA), analogous to resistance; flux φ = F/S (Ohm's law analogue).
- **Electric vs magnetic circuit:** electric current flows in conductors and energy is dissipated as heat; magnetic flux flows in a closed path, can be set up in a non-conductor, and energy is stored in the field. Resistance ∝ l/(σA) vs reluctance ∝ l/(μA); there is no magnetic insulator that perfectly blocks flux.
- **Series magnetic circuit:** φ is the same in each part; total reluctance is the sum. Composite paths are solved with F = φ(l₁/μ₁A₁ + l₂/μ₂A₂ + ...).
- **Parallel magnetic circuits:** flux divides; the MMF drop is common, analogous to KCL/KVL.

## Electromagnetic Induction
Faraday's laws:
1. When magnetic flux linking a coil changes, an emf is induced.
2. The magnitude of the induced emf is proportional to the rate of change of flux linkage: e = -N dφ/dt.

**Lenz's law:** the induced current opposes the change producing it (the minus sign).

- **Statically induced emf:** the coil is fixed, the flux changes (e.g. transformer) - e = -N dφ/dt.
- **Dynamically induced emf:** the conductor moves in a steady field - e = B l v sin θ.
- A conductor 0.5 m long moving at 30 m/s in a 1.1 T field inclined at 60°: e = 1.1 × 0.5 × 30 × sin 60° ≈ 14.3 V.
- **Self-inductance L:** e = -L di/dt; **mutual inductance M:** e₂ = -M di₁/dt; coefficient of coupling k = M/√(L₁L₂) ≤ 1.

## AC Fundamentals
An alternating voltage reverses periodically: v = Vm sin(2πft).

- **Frequency f** and period T = 1/f; angular frequency ω = 2πf.
- **Average value** of a half cycle: V_avg = (2/π)Vm ≈ 0.637 Vm.
- **RMS value:** V_rms = Vm/√2 ≈ 0.707 Vm for a sinusoid; for a general waveform RMS = √(mean of squares over one period).
- **Form factor** = RMS/average ≈ 1.11 for a sinusoid; **peak (amplitude) factor** = Vm/V_rms = √2.
- For a waveform made of a DC component and an AC component, RMS = √(I_DC² + I_rms,ac²).

**Exam tip:** RMS is the equivalent heating value - use it for power calculations (P = V_rms I_rms cos φ); average value is used by moving-coil meters.

## Quick self-check
1. Write the relation between MMF, flux and reluctance. → φ = NI/S.
2. State Faraday's second law. → e = -N dφ/dt; induced emf is proportional to the rate of change of flux linkage.
3. What is the RMS value of a 15 A peak sinusoidal current? → 15/√2 ≈ 10.6 A.
