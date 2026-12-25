# Structural Analysis-II (CET302) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Indeterminate structures need compatibility as well as equilibrium. This module covers two classical displacement methods - slope deflection and moment distribution - including sway frames and support settlements.

## Kinematic indeterminacy
Kinematic indeterminacy (δk) is the number of independent unknown joint displacements (rotations plus translations) of a structure. For a plane frame with rigid joints it is commonly counted as the number of joint rotations plus the number of independent sway translations. Knowing δk tells how many equations a displacement method needs.

## Slope-deflection equations
For a member AB of length L, constant EI, with end moments MAB and MBA, rotations θA and θB and relative settlement Δ:

`MAB = MFAB + (2EI/L)(2θA + θB − 3Δ/L)`

`MBA = MFBA + (2EI/L)(2θB + θA − 3Δ/L)`

where MFAB and MFBA are the fixed-end moments. Equilibrium at each joint (ΣM = 0) and shear equations for sway give the unknown rotations and translations.

## Analysis of continuous beams (with settlement)
- Unknowns: the rotations at the intermediate supports.
- Write slope-deflection equations for each span, apply joint equilibrium ΣM = 0 and solve.
- A support settlement Δ changes the end moments by terms of magnitude `6EIΔ/L²`, which can be significant even for small Δ.

## Sway analysis of rigid plane frames
For frames that can sway, add a shear equilibrium equation: the sum of external horizontal forces equals the sum of column end shears. Solve the rotations and sway simultaneously. Frames with unequal spans or heights sway; symmetric frames under symmetric load do not.

## Moment distribution method (MDM)
An iterative displacement method (Hardy Cross):
- Distribution factor at a joint: `DF = k / Σk`, where `k = I/L` for each member (or 4EI/L stiffness).
- Apply the fixed-end moments, then distribute them at joints in proportion to the DFs while carrying over half to the far end, joint by joint, until the moments become small.
- Final moments = fixed-end + distributed + carried-over moments.

## Carry-over and stiffness factors
- **Stiffness factor:** the moment required at a joint to produce unit rotation there - `4EI/L` with the far end fixed, `3EI/L` with the far end hinged.
- **Carry-over factor:** the fraction of the applied moment that appears at the far end - `½` for a constant-EI member with the far end fixed, `0` if hinged.
- Modified stiffness (3EI/L) shortens the distribution when the far end is a hinge.

## Sway illustration in MDM
For a sway frame, distribute with sway prevented, then apply a temporary restraining force. A second distribution under an arbitrary sway displacement gives the moments per unit sway. Correct the moments by superposition so that the total shear at the chosen storey becomes zero: `correction = (applied shear / sway shear) × sway moments`.

**Exam tip:** MDM converges quickly if you distribute in order around the joints and stop when the moments are under 1% of the initial fixed-end moments.

## Quick self-check
1. What is kinematic indeterminacy? - The number of independent unknown joint displacements.
2. Give the slope-deflection equation for MAB. - MAB = MFAB + (2EI/L)(2θA + θB − 3Δ/L).
3. What is the carry-over factor for a fixed far end? - One half.
