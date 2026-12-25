# Thermodynamics (ME205) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the second law and entropy: the limits on heat engines and heat pumps, reversibility and the Carnot bound, the Clausius inequality, and the principle of increase of entropy.

## Second law: thermal reservoirs, heat engines and heat pumps
- **Thermal reservoir:** a large system that exchanges heat without changing temperature.
- **Heat engine:** absorbs Q_H from a hot reservoir, produces net work W and rejects Q_L to a cold reservoir. Efficiency η = W/Q_H = 1 - Q_L/Q_H.
- **Heat pump:** moves heat from cold to hot using work; COP_HP = Q_H/W. Refrigerator: COP_R = Q_L/W = COP_HP - 1.

## Kelvin-Planck and Clausius statements; equivalence
- **Kelvin-Planck:** it is impossible to construct a device that, operating in a cycle, produces no other effect than the extraction of heat from a single reservoir and the performance of an equivalent amount of work.
- **Clausius:** it is impossible to construct a device that, operating in a cycle, produces no other effect than the transfer of heat from a colder to a hotter body.
- **Equivalence:** violating one statement violates the other - combine a violating engine with a normal refrigerator (or vice versa) to move heat uphill with no net work.

## Reversibility, irreversibility and PMM2
- A **reversible process** can be reversed without leaving any trace on the surroundings; it must be quasi-static and free of dissipative effects.
- Causes of irreversibility: friction, heat transfer across a finite temperature difference, unrestrained expansion, mixing, chemical reactions, electrical resistance.
- All real processes are irreversible.
- **PMM2** (perpetual motion machine of the second kind) would convert all heat from one reservoir into work; the second law forbids it even though the first law allows it.

## Carnot's theorem, corollaries and the absolute temperature scale
- The **Carnot cycle** has two isothermal and two reversible adiabatic processes; for an ideal gas η_Carnot = 1 - T_L/T_H.
- **Carnot's theorem:** no engine operating between two reservoirs is more efficient than a reversible engine, and all reversible engines between the same reservoirs have equal efficiency.
- **Corollaries:** (1) an irreversible engine is less efficient than a reversible one between the same reservoirs; (2) all reversible engines have the same efficiency, independent of the working substance.
- The **absolute thermodynamic temperature scale** is defined by T_H/T_L = Q_H/Q_L for a reversible engine, independent of any thermometric substance.

## Clausius inequality
For any cycle: ∮ δQ/T ≤ 0, with equality for reversible cycles and inequality for irreversible ones (T is the boundary temperature where heat is exchanged). It is the mathematical form of the second law and leads to entropy.

## Entropy and entropy changes
- Define dS = δQ_rev/T; entropy S is a property (a state function).
- Ideal gas: Δs = c_v ln(T₂/T₁) + R ln(v₂/v₁) = c_p ln(T₂/T₁) - R ln(p₂/p₁).
- Isothermal ideal gas: Δs = R ln(v₂/v₁). Reversible adiabatic (isentropic): Δs = 0.
- For a reservoir at T: ΔS = Q/T (units J/K).

## Principle of increase of entropy, generation and disorder
- For an isolated system: ΔS_total ≥ 0 - equality for reversible, inequality for irreversible processes.
- For any process: ΔS_system + ΔS_surroundings = S_gen ≥ 0; entropy generation measures irreversibility.
- Friction and heat transfer across a finite ΔT generate entropy.
- Entropy measures molecular disorder: the second law says isolated systems evolve towards more probable, more disordered states.
- **Isentropic process:** no entropy change - reversible and adiabatic; the ideal reference process in nozzles and compressors.

## Third law of thermodynamics
As T → 0 K, the entropy of a pure perfect crystalline substance tends to zero: S → 0. Absolute entropies can then be computed from 0 K, and absolute zero is unattainable in a finite number of operations.

## Quick self-check
1. What is the Carnot efficiency between 800 K and 300 K? - 1 - 300/800 = 0.625.
2. When is entropy generation zero? - Only for a reversible process.
3. Why can a PMM2 not work? - It would violate the second law (the Kelvin-Planck statement).
