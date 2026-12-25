# DC MACHINES & TRANSFORMERS (EE205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module extends transformer study to autotransformers and three-phase transformers. It covers copper saving, three-phase connections, transformer types and all-day efficiency, the Scott connection, vector groups, parallel operation and tap changers.

## Autotransformer and saving of copper
An autotransformer has a single winding with a tapped section shared by primary and secondary.
- For a ratio k = V2/V1 (V2 < V1) the copper required is (1 - k) times that of an equivalent two-winding transformer, so the saving is k × 100%.
- Advantages: smaller size, lower cost and losses, higher efficiency; disadvantage: no electrical isolation between primary and secondary.
- Uses include motor starters, laboratory variacs and power-system voltage adjustment.
**Exam tip:** When the ratio is close to unity the autotransformer is dramatically cheaper - exactly why it is used.

## Three-phase transformer connections
Three-phase transformation uses either three single-phase units or one three-limb core.
- **Y-Y:** neutral available; third-harmonic voltages can distort phase voltages unless a neutral or delta tertiary exists.
- **Δ-Δ:** no neutral; one unit can be removed for delta-open operation at reduced capacity.
- **Y-Δ:** common for stepping down in transmission; the delta side suppresses harmonics.
- **Δ-Y:** common for stepping up; the Y side provides a neutral.
**Exam tip:** Match the connection to the requirement - grounded neutral, harmonic suppression or continuity of supply.

## Power and distribution transformers; all-day efficiency
- Power transformers operate near full load continuously; distribution transformers see a varying daily load.
- All-day (energy) efficiency: η = energy output over 24 h / energy input over 24 h.
- Core loss runs continuously while copper loss follows the load, so distribution transformers are designed with low core loss.
**Exam tip:** For all-day efficiency use energy (kWh), not instantaneous power.

## Scott connection
The Scott connection converts three-phase to two-phase (or vice versa) using two transformers: a **main** transformer on one phase with a 50% tap, and a **teaser** transformer connected between the tap and the third line.
- The main secondary voltage is proportional to one line voltage; the teaser secondary is √3/2 times that, at 90°.
- A balanced three-phase input gives two balanced two-phase outputs.
**Exam tip:** The 50% tap and the √3/2 factor are the two numbers to remember for Scott-connection numericals.

## Vector groups and parallel operation
- Vector-group notation (clock convention) names the HV/LV connections and phase displacement, e.g. Yy0, Dd0, Yd1, Yd11, Dy1, Dy11.
- Parallel operation requires the same voltage ratio, frequency, phase sequence, polarity and phase displacement (vector group); load is shared in proportion to inverse impedance.
- Essential conditions come from the vector group; desirable conditions include similar ratings and equal per-unit impedance.
**Exam tip:** Transformers of different vector groups can circulate large currents when paralleled even if their voltages match.

## Tap changers
- **Off-load (de-energised) tap changer:** taps changed while isolated - simple, used when adjustment is infrequent.
- **On-load tap changer:** make-before-break diverter switches with transition resistors or reactors - maintains supply while changing taps.
**Exam tip:** A tap changer adjusts the turns ratio and hence voltage, not frequency or power rating.

## Quick self-check
1. Why is an autotransformer more efficient than a two-winding transformer? - It handles only part of the power and uses less copper.
2. Which transformer connection suppresses third harmonics? - A delta-connected winding (Δ-Δ or Y-Δ).
3. What is the Scott connection used for? - Three-phase to two-phase conversion (or the reverse).
