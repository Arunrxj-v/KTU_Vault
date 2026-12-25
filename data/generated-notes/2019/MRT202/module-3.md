# THERMODYNAMICS (MRT202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

The second law fixes the direction of natural processes and limits the conversion of heat into work. This module develops it from the Kelvin-Planck and Clausius statements through Carnot engines, then introduces entropy to quantify irreversibility, ending with the third law.

## Second Law, Thermal Reservoir, Heat Engine and Heat Pump

- **Thermal reservoir:** a large body whose temperature stays constant when heat is added or removed.
- **Heat engine:** works in a cycle between a high-temperature source and a low-temperature sink: η = W_net/Q_in = 1 - Q_out/Q_in.
- **Refrigerator:** COP_R = Q_L/W_net; **heat pump:** COP_HP = Q_H/W_net. For reversible devices, COP_HP = COP_R + 1.

## Kelvin-Planck and Clausius Statements

- **Kelvin-Planck:** no device operating in a cycle can receive heat from a single reservoir and produce net work (no 100 % heat engine).
- **Clausius:** no cyclic device can produce no effect other than heat transfer from a colder to a hotter body (no work-free refrigerator).
- **Equivalence:** each implies the other; a KP violator combined with a reversible refrigerator makes a Clausius violator, and vice versa.

**Exam tip:** Show the equivalence by sketching a composite device built from a violator and a reversible engine.

## Reversibility, Irreversibility and PMM2

- A **reversible process**, once reversed, restores both the system and the surroundings to their initial states; it is an idealization. All real processes are **irreversible**.
- Causes: friction, unrestrained expansion, heat transfer across a finite temperature difference, mixing, electrical resistance, inelastic deformation and chemical reaction.
- **PMM2** would convert heat from a single reservoir entirely into work (100 % efficiency); the second law forbids it.

## Carnot's Theorem, Corollaries and the Absolute Temperature Scale

- The **Carnot cycle** has two reversible isothermal and two reversible adiabatic processes.
- **Carnot's theorem:** an irreversible engine is less efficient than a reversible engine between the same two reservoirs, and all reversible engines between them have the same efficiency.
- Corollaries: no engine can exceed the Carnot efficiency, and all reversible engines between the same reservoirs are equally efficient whatever the working fluid.
- η_Carnot = 1 - T_L/T_H (absolute temperatures).
- The **absolute thermodynamic temperature scale** comes from a reversible engine's heat transfers, T = T₀ (Q/Q₀), independent of the working substance; the triple point at 273.16 K fixes the Kelvin scale.

## Clausius Inequality and Entropy

- **Clausius inequality:** ∮ δQ/T ≤ 0, zero for a reversible cycle, negative for an irreversible one.
- Entropy is defined by dS = δQ_rev/T and is a state property (kJ/K; specific entropy kJ/(kg·K)).
- For an irreversible process dS > δQ/T, so S₂ - S₁ = ∫ δQ/T + S_gen with S_gen > 0.

## Entropy Changes in Thermodynamic Processes

Ideal gas: Δs = c_v ln(T₂/T₁) + R ln(v₂/v₁) = c_p ln(T₂/T₁) - R ln(p₂/p₁).

- Reversible isothermal: Δs = Q/T = mR ln(V₂/V₁).
- Reversible adiabatic (isentropic): Δs = 0.
- Phase change at constant T: Δs = m h_fg/T; for a reservoir ΔS = Q_res/T_res.

## Principle of Increase of Entropy, Entropy Generation and Disorder

- ΔS_universe = ΔS_system + ΔS_surroundings ≥ 0: zero for a reversible process, positive for an irreversible one; the entropy of an isolated system never decreases.
- Entropy generation measures irreversibility: S_gen = ΔS_system - Q/T_surroundings.
- Entropy measures molecular disorder; Boltzmann's relation S = k ln Ω links it to the number of microstates.

## Isentropic Process and the Third Law

- An **isentropic** process is adiabatic and reversible. For an ideal gas with constant specific heats: T₂/T₁ = (v₁/v₂)^(γ-1) = (p₂/p₁)^((γ-1)/γ).
- **Third law:** a pure crystalline substance has zero entropy at absolute zero, which defines absolute entropy. Absolute zero is approached asymptotically and cannot be reached in finitely many steps.

## Quick self-check

1. Can a heat engine have 100 % efficiency? - No; Kelvin-Planck forbids it, and the maximum is the Carnot value 1 - T_L/T_H.
2. What is the entropy change of the universe for a reversible process? - Zero.
3. Write the Clausius inequality. - ∮ δQ/T ≤ 0.
