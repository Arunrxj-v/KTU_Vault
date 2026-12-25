# Structural Analysis-II (CE303) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers displacement-based analysis: kinematic indeterminacy, the slope-deflection method for continuous beams (including support settlement) and sway frames, and the moment distribution method with its stiffness and carry-over factors.

## Kinematic Indeterminacy
- The degree of kinematic indeterminacy $\delta_k$ is the number of independent unknown joint displacements: rotations plus translations (sway).
- For a rigid-jointed plane frame: $\delta_k = 3j - (3 \text{ reactions}) - m$ when members are deformable axially, or reduced by the number of members assumed axially rigid.
- A continuous beam with no joint translation has $\delta_k$ = number of unknown rotations (one per internal support).
- Frames are classified as **non-sway** (joint translation prevented) or **sway** (joints can translate).

## Slope Deflection Equations
For member AB of length $L$, flexural rigidity $EI$, with fixed-end moments $M_F$:
$$M_{AB} = M_{FAB} + \frac{2EI}{L}\left(2\theta_A + \theta_B - \frac{3\Delta}{L}\right),$$
$$M_{BA} = M_{FBA} + \frac{2EI}{L}\left(2\theta_B + \theta_A - \frac{3\Delta}{L}\right).$$
- $\theta_A, \theta_B$ are joint rotations, $\Delta$ is the relative joint translation, and $\psi = \Delta/L$ is the chord rotation.
- Sign convention: clockwise moments on member ends positive (state it clearly).
- Fixed-end moments for a UDL: $\pm wL^2/12$; central point load: $\pm PL/8$.

## Analysis of Continuous Beams (Settlement)
- Unknowns are the rotations at internal supports (and at end supports unless fixed/hinged).
- At each joint: $\sum M = 0$ (moment equilibrium) gives one equation per unknown rotation.
- Support **settlement** introduces a known chord rotation $\psi = \Delta/L$ into the slope-deflection equations of the adjacent spans - it acts like an additional loading.
- Solve the simultaneous equations for rotations, substitute back to get end moments, then draw the BMD and SFD.

## Sway Analysis of Rigid Plane Frames
- In a sway frame, joint translations are additional unknowns. Write slope-deflection equations in terms of rotations and a common sway displacement $\Delta$ (mass translation).
- Joint moment equilibrium gives equations for rotations; global horizontal equilibrium of the storey ($\sum H = 0$ over a cut) gives the extra equation for sway.
- Solve, then obtain all member end moments. Superposition of non-sway and sway components is a standard short-cut: analyse the frame with sway prevented, then with an arbitrary sway, and scale the sway part to satisfy the shear condition.

## Moment Distribution Method (MDM)
- Iterative method for continuous beams and frames (Hardy Cross).
- **Stiffness factor** $K$: the moment required for unit rotation of a joint - $K = 4EI/L$ for the far end fixed, $3EI/L$ for the far end hinged.
- **Distribution factor** at a joint: $DF = K/\sum K$ (sum of DFs at a joint = 1).
- **Carry-over factor:** a moment applied at one end induces $1/2$ of it at the far end (fixed far end), zero if the far end is hinged.
- Procedure: compute fixed-end moments with all joints locked; unlock each joint in turn, distribute the unbalanced moment by the DFs, carry over half to the far ends; repeat until the unbalanced moments are negligible.
- Final moments are the sums of the distributed and carried-over moments.

## Sway Illustration in MDM
- For a sway frame, first distribute moments with sway locked (non-sway analysis), then apply an arbitrary sway displacement and distribute again; the two solutions are superimposed so that the storey shear equilibrium is satisfied.
- The arbitrary sway moments are scaled by a factor $k$ determined from the shear equation.

**Exam tip:** Slope-deflection with settlement and MDM distribution factors are high-yield; keep a clear sign convention table and check that moments at every joint sum to zero at the end.

## Quick self-check
1. What is the stiffness factor for a member with the far end hinged? - $3EI/L$.
2. What is the carry-over factor for a fixed far end? - $1/2$.
3. How does settlement enter the slope-deflection equation? - Through the chord rotation $\psi = \Delta/L$ term.

