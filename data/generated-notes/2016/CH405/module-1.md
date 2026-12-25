# CHEMICAL ENGINEERING DESIGN II (CH405) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the process design of three mass-transfer equipment types: binary tray distillation columns, packed absorption and stripping columns, and sieve-tray extraction columns. For each, the syllabus asks for the basic process-design calculations - number of stages or transfer units, column sizing, and the hydraulic checks.

## Binary Tray Distillation (Sieve and Valve Trays)
**Theoretical stages - McCabe-Thiele method:** plot the equilibrium curve, the operating lines (rectifying and stripping) and the q-line for feed condition; step off stages between operating line and equilibrium curve from the distillate composition to the bottoms composition. The minimum reflux ratio is found from the point where the operating line touches the equilibrium curve; the actual reflux is a multiple (typically 1.2-1.5) of minimum. The feed stage is where the operating lines change.

**Tray design:** choose tray spacing, weir height and hole area; determine column diameter from the flooding velocity using the Souders-Brown type correlation, and check the hydraulics:
- **Tray efficiency:** overall efficiency relates actual to theoretical stages (from correlations such as O'Connell); Murphree efficiency is per tray.
- **Pressure drop:** dry-tray plus liquid head.
- **Entrainment:** liquid carried upward, which reduces efficiency.
- **Downflow flooding:** downcomer capacity limits liquid throughput.
- **Weeping:** liquid drips through the holes at low vapour rate.
Height = number of actual stages × tray spacing (+ disengagement space).

## Packed Bed Absorption and Stripping (Dilute Systems)
For dilute systems with no chemical reaction, design uses transfer units:
- **NTU** (number of transfer units) = ∫ dY/(Y - Y*) over the packed height, using operating and equilibrium lines.
- **HTU** (height of transfer unit) from the packing's mass-transfer coefficient, interfacial area and liquid/gas rates.
- **Packing height** Z = NTU × HTU.
- **Column diameter** from the flooding gas velocity for the chosen packing, with a safety margin.
- **Liquid distribution** must be uniform to avoid maldistribution and reduced efficiency.
- **Pressure drop** from packing correlations (dry plus irrigated).

Stripping is the reverse operation - solute is removed from the liquid by gas - and uses the same NTU/HTU approach with the operating line below the equilibrium line.

## Sieve-Tray Extraction (Single Solvent, Immiscible System)
For an immiscible system the equilibrium relation is a distribution coefficient. The number of ideal trays can be found graphically or with the Kremser-type equation. Design includes sieve-tray hole layout, the height of the coalesced liquid layer (the dispersed phase must settle under the tray), and the **Murphree efficiency** of each tray. Column diameter follows from the combined flow rates and the allowable velocities for the two liquid phases.

**Exam tip:** State the basis (dilute, isothermal, immiscible) and draw the operating/equilibrium diagram before calculating - KTU design questions award marks for the method, not just the number.

## Quick self-check
1. How is the minimum reflux ratio found on a McCabe-Thiele diagram? - Where the operating line touches the equilibrium curve.
2. What is the relation between packing height, NTU and HTU? - Z = NTU × HTU.
3. What is Murphree efficiency? - The actual composition change divided by the ideal (equilibrium) change on a tray.
