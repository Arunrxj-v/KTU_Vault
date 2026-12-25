# Electrical Technology (EE209) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

This module covers the circuit-analysis tools that are used throughout electrical technology: delta-star conversion, network theorems and maximum power transfer. These techniques let you replace a complicated network with a simple equivalent circuit and solve for one branch at a time.

## Star-delta transformation

Any three resistors connected in delta (Δ) can be replaced by an equivalent star (Y) and vice versa, without changing the currents and voltages in the rest of the network.

- Delta to star: each star resistance equals the product of the two adjacent delta resistors divided by the sum of all three.
- Star to delta: each delta resistance equals the sum of the pairwise products divided by the opposite star resistance.
- For a balanced network all resistors are equal: R_star = R_delta / 3.

Formulas for delta to star: R_A = (R_AB·R_CA)/(R_AB+R_BC+R_CA), and similarly for R_B and R_C.

**Past KTU question:** Using star-delta conversion, calculate the effective resistance between A and B of the given figure; convert the given delta-connected network into a star-connected network.

**Exam tip:** Identify the delta or star that contains the terminals of interest first; converting any other triple usually makes the circuit longer, not simpler.

## Thevenin's theorem

Any linear two-terminal network can be replaced by a single voltage source V_th in series with a resistance R_th.

- V_th is the open-circuit voltage across the terminals.
- R_th is the resistance seen from the terminals with all independent sources made inactive (voltage sources shorted, current sources opened).
- The load is then reconnected to V_th and R_th in series.

Steps: remove the load branch → find V_oc → deaden the sources and find R_th → redraw and solve.

**Past KTU question:** State Thevenin's theorem; mention the steps for solving Thevenin's theorem.

## Norton's theorem

Any linear two-terminal network can be replaced by a current source I_N in parallel with a resistance R_N.

- I_N is the short-circuit current through the terminals.
- R_N equals R_th, the resistance seen from the terminals with sources made inactive.
- Source conversion: V_th = I_N·R_N.

**Past KTU question:** State and explain Norton's theorem.

**Exam tip:** Members of an exam often ask for both theorems together - compute V_oc, I_sc and R_th once, since R_th = V_oc / I_sc.

## Maximum power transfer theorem

A source delivers maximum power to a load when the load resistance equals the internal (Thevenin) resistance of the source.

For a resistive network: P = I²R_L with I = V_th/(R_th+R_L). Differentiating and setting dP/dR_L = 0 gives R_L = R_th, and then P_max = V_th²/(4R_th).

At maximum power the efficiency is only 50%, which is why power systems are not operated at this condition - they favour efficiency over transferred power.

**Past KTU question:** State maximum power transfer theorem and obtain the condition for maximum power transfer.

## Quick self-check

1. What is the star resistance in a balanced network if each delta resistor is 9 Ω? - 3 Ω.
2. How is R_th found? - Turn off all independent sources and look into the terminals.
3. At maximum power transfer, what is the efficiency? - 50%.
