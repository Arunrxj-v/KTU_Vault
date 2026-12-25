# Ee 100 Basics Of Electrical Engineering (EE100) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module extends circuit ideas to magnetic circuits - MMF, field strength, flux density and reluctance - and compares them with electric circuits. It covers energy stored in magnetic fields, air-gap circuits and series magnetic circuit problems, then electromagnetic induction: Faraday's and Lenz's laws, statically and dynamically induced EMF, self and mutual inductance, and the coefficient of coupling.

## Magnetic circuits
The path of magnetic flux through a magnetic medium behaves like a circuit.

- Magnetomotive force: `MMF = N·I` (ampere-turns) - the "voltage" of the magnetic circuit.
- Magnetic field strength: `H = NI/l` (A/m).
- Flux density: `B = Φ/A` (tesla, Wb/m²); for a linear medium `B = μH` where `μ = μ0μr`, `μ0 = 4π×10⁻⁷ H/m`.
- Reluctance: `S = l/(μA)` (A/Wb) - the magnetic analog of resistance.
- Ohm's law for magnetic circuits: `Φ = MMF/S = NI/(l/μA)`.

Comparison with electric circuits:

| Electric | Magnetic |
|---|---|
| EMF (V) | MMF (NI) |
| Current (I) | Flux (Φ) |
| Resistance R = l/σA | Reluctance S = l/μA |
| Conductivity σ | Permeability μ |

**Exam tip:** The comparison table is asked often - reproduce it with the basic relations.

## Energy stored in magnetic circuits and air gaps
A magnetic circuit with an air gap needs two reluctance elements in series.

- Energy stored: `W = ½ L I² = ½ Φ² S` (joules).
- Series magnetic circuit: `Φ = NI / (S_core + S_gap)` - the same flux passes through core and gap.
- Air-gap reluctance dominates: `S_gap = l_g/(μ0 A)` is much larger than the core reluctance (μr of iron can be thousands) because μ0 << μ iron.
- The air gap makes the flux more predictable and linear (reduces saturation sensitivity), which is why machines use them.
- Numerical approach: compute each reluctance, add in series, find Φ, then H in each part.

**Exam tip:** Remember the flux is common in a series magnetic circuit (like series current) while the MMFs add - mirroring the electric series analogy.

## Electromagnetic induction
Changing flux induces EMF - the basis of transformers and generators.

- Faraday's laws: the induced EMF is proportional to the rate of change of flux linkage: `e = -N dΦ/dt`.
- Lenz's law: the induced EMF opposes the change causing it (the minus sign) - ensures energy conservation.
- Statically induced EMF: flux changes without movement (transformer action).
- Dynamically induced EMF: conductor moves through a field: `e = B l v` for perpendicular motion (generator action).
- Self inductance: `L = NΦ/I` (henry); EMF `e = -L di/dt`.
- Mutual inductance: `M = k√(L1 L2)`, with coefficient of coupling `0 ≤ k ≤ 1`; `e2 = -M di1/dt`.
- Energy in an inductor: `W = ½LI²`.

**Exam tip:** Distinguish static vs dynamic induction with one example each (transformer vs generator) - commonly asked.

## Quick self-check
1. Write the magnetic-circuit analog of Ohm's law. - `Φ = NI/S` where `S = l/(μA)`.
2. Why does an air gap dominate the reluctance? - Air has much lower permeability than iron, so even a thin gap has large reluctance.
3. What does k = 1 mean for two coils? - Perfect coupling - all flux from one links the other.
