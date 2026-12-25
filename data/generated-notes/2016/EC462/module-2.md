# Mixed Signal Circuit Design (EC462) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the biasing and gain blocks of analog CMOS design: current mirrors, the differential amplifier with its various loads, and the telescopic cascode amplifier. For each circuit only the voltage gain and the input and output impedances are required.

## MOS current mirrors
A current mirror copies a reference current into another branch by matching gate-source voltages:
- **Basic two-transistor mirror:** I_out ≈ I_ref·(W/L)_2/(W/L)_1 when the drain-source voltages are equal; channel-length modulation makes I_out depend on V_DS.
- **NMOS mirror** sinks current from a reference; a **PMOS mirror** sources current.
- **Simple mirror:** output resistance r_o2, so current matching is poor when V_DS differs.
- **Cascode current mirror:** stacks a common-gate device, giving R_out ≈ g_m·r_o² and much better matching, at the cost of voltage headroom.
- **Wide-swing cascode** uses a level-shifting bias to recover output swing.

**Exam tip:** Mirror error comes mainly from λ (drain-source mismatch); a cascode reduces it.

## CMOS differential amplifier
The differential pair with a tail current source is the input stage of every op-amp:
- Differential gain with resistive loads: A_d ≈ g_m·R_D; with current-source loads: A_d ≈ g_m(r_on ∥ r_op).
- Common-mode gain A_cm is small; CMRR = |A_d/A_cm| measures the rejection.
- R_in is very high; R_out is set by the load at the output node.
- Load types: resistive (simple, low gain), current source (higher gain), current mirror (converts differential to single-ended and doubles the effective g_m, A_d ≈ g_m(r_on ∥ r_op)).

## Telescopic cascode amplifier
- The input differential pair is cascoded, and the load is a cascoded current source.
- Output resistance rises to roughly g_m·r_o², giving high gain from a single stage.
- Drawbacks: limited output swing (stacked V_DS requirements) and a restricted input common-mode range.
- Compared with a folded cascode it uses less current but has narrower headroom.

## Quick self-check
1. Why does a cascode mirror match current better? - Its high output resistance makes I_out less sensitive to V_DS.
2. What load doubles the effective transconductance of a differential pair? - A current-mirror load.
3. What is the main disadvantage of the telescopic cascode? - Limited output swing and input common-mode range.
