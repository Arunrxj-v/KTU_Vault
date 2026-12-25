# Engineering Thermodynamics (MET202) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents the second law of thermodynamics, reversibility and the Carnot cycle, then entropy and the increase-of-entropy principle, isentropic efficiency, exergy and second-law efficiency.

## Second-law statements and perpetual motion
- Kelvin-Planck: no device operating in a cycle can convert all heat from a single reservoir completely into work.
- Clausius: heat cannot flow spontaneously from a colder to a hotter body.
- The two statements are equivalent: assuming one false proves the other false.
- PMM1 violates the first law (creates energy); PMM2 violates the second law (converts heat fully into work in a cycle).

## Reversible and irreversible processes
- Reversible process: can be reversed without leaving any trace - quasistatic, frictionless, with heat transfer only across infinitesimal temperature differences.
- Irreversibilities: friction, unrestrained expansion, heat transfer across a finite ΔT, mixing and electrical resistance.
- Internally reversible: reversible inside the system, while the surroundings may still see irreversibility.

## Carnot cycle, principles and temperature scale
- Carnot cycle: two isothermal and two isentropic processes.
- Carnot efficiency: η_C = 1 - T_C/T_H (absolute temperatures only).
- Carnot principles: for fixed reservoirs, reversible engines are most efficient and all reversible engines have the same efficiency; the same holds for refrigerators and heat pumps.
- The thermodynamic temperature scale follows from Q_H/Q_L = T_H/T_L for a reversible engine, independent of the working fluid.

## Entropy
- Definition: dS = δQ_rev/T; entropy is a state property.
- Internally reversible isothermal heat transfer: ΔS = Q/T.
- T ds relations: T ds = du + p dv = dh - v dp.
- Ideal gas: Δs = cp ln(T2/T1) - R ln(p2/p1), or cv ln(T2/T1) + R ln(v2/v1).
- Isentropic process: constant entropy; for an ideal gas with constant specific heats, pv^k = C with k = γ.

## Increase of entropy principle and entropy generation
- ΔS_universe = ΔS_system + ΔS_surroundings ≥ 0, with equality for reversible processes.
- Entropy generation: S_gen = ΔS_system - ∫δQ/T_boundary ≥ 0.
- For heat transfer Q between reservoirs at T_H and T_L: S_gen = Q(1/T_L - 1/T_H) > 0.
- An isolated system's entropy never decreases - the second law in its most compact form.

## Isentropic efficiency
- Turbine: η_T = (h1 - h2)/(h1 - h2s).
- Compressor: η_C = (h2s - h1)/(h2 - h1).
- Nozzle: η_N = (V2²/2)/(h1 - h2s).
**Exam tip:** State s always exceeds actual s2 for a turbine, so h2 > h2s and η_T < 1.

## Exergy, reversible work and irreversibility
- Exergy (availability): the maximum useful work obtainable as the system reaches equilibrium with the environment (dead state T0, p0).
- Reversible work W_rev is the maximum work between two states; irreversibility I = W_rev - W_actual = T0 S_gen.
- Second-law efficiency: η_II = W_actual/W_rev (or exergy recovered/exergy supplied).

## Quick self-check
1. Give the Carnot efficiency formula. → η_C = 1 - T_C/T_H with absolute temperatures.
2. What is the increase-of-entropy principle? → The entropy of an isolated system never decreases; ΔS_universe ≥ 0.
3. How is irreversibility related to entropy generation? → I = T0 S_gen.
