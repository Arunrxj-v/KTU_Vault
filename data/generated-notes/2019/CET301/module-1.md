# Structural Analysis-I (CET301) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats structures whose members carry axial force - trusses - and flexible tension members - cables. The methods of joints and sections give truss member forces, while cable theory is applied to suspension bridges, stiffening girders and towers.

## Method of joints
The truss is analysed joint by joint, each joint in equilibrium under the member forces and external loads. For a joint with two unknown members, resolve ΣFx = 0 and ΣFy = 0.
- Start at a joint with at most two unknowns (usually a support).
- Assume tension positive (the member pulls the joint); a negative result means compression.
- Zero-force members are found at joints with two non-collinear members and no load, or three members with two collinear and no load.

Example: at a joint with a 10 kN downward load, one horizontal member and one diagonal at 45°, the diagonal's vertical component must carry the load: `F_diag sin 45° = 10` → `F_diag = 14.14 kN`, and the horizontal member force is `14.14 cos 45° = 10 kN`.

**Exam tip:** draw the free-body diagram of the joint, not the whole truss, and show arrows pulling away from the joint for tension.

## Method of sections
Cut the truss through three members (no more than three unknowns), take one part, and apply equilibrium - ΣM about the intersection of two cut members gives the third force directly, and ΣFy gives another.
- Best when only a few specific member forces are needed.
- The cut must fully divide the truss into two parts.

**Exam tip:** choose a moment centre where two unknown members meet so that they are eliminated.

## Cables and suspension bridges
A cable, unlike a beam, cannot carry bending - only tension along its tangent.
- For a cable carrying vertical loads: the horizontal component of tension H is constant; the vertical component V equals the shear; tension `T = sqrt(H² + V²)`.
- Under uniform load along the span (for example a suspension-bridge deck transferred through hangers), the cable shape is a parabola; under its own weight (uniform along the cable) it is a catenary.
- `H = wL²/(8d)` for a UDL w over span L with sag d (parabolic cable).
- A suspension bridge consists of the cable, hangers, deck and stiffening girder; the cable takes the main load and the girder distributes uneven loading.

## Cables with supports at different levels
Let the supports be at horizontal span L and differ in elevation by h, with a UDL w and sag d measured from the chord joining the supports.
- `H = wL²/(8d)` still applies when d is measured from the chord.
- Vertical reactions from statics: taking moments about each support gives `VA = wL/2 + Hh/L` and `VB = wL/2 − Hh/L` (sign depending on which support is higher).
- Tension at each support `T = sqrt(H² + V²)` is largest at the higher support, where V is larger.

## Three-hinged stiffening girders
A suspension bridge stiffened by a three-hinged girder has hinges at the two supports and at midspan. The structure is statically determinate: the cable tension and the girder moments are found from the condition that the bending moment at the central hinge is zero. With H as the cable thrust, `H = M0(centre) / d`, where M0 is the free bending moment at the centre due to the load and d is the cable sag there. The girder moment at any section is then `M = M0 − H y`. For a uniform load over the whole span the girder carries no bending - the cable takes everything.

## Pressure on towers and supporting forces
Cables exert horizontal pull at the top of a tower.
- Supporting forces at a cable support are the vertical reaction V and the horizontal thrust H; their resultant is the cable tension T = sqrt(H² + V²).
- If the spans on the two sides are unequal or unequally loaded, the tower carries a net horizontal force; the base moment is `H_net × height`, resisted by guys or by the tower foundation.
- Wind on the cable adds a horizontal load and increases the tension.

## Length of cables (concentrated and UDL)
- **Concentrated loads:** each segment between loads is straight; `S = Σ sqrt(Δx² + Δy²)`.
- **UDL:** the cable is parabolic; for a small sag,
`S ≈ L + (8d²)/(3L) + h²/(2L)`, where the last term accounts for supports at different levels.

Example: L = 100 m and d = 10 m give `S ≈ 100 + (8 × 100)/(300) = 102.67 m`.

## Quick self-check
1. How do you spot a zero-force member? - At a two-member unloaded joint both are zero; at a three-member joint with two collinear and no load, the third is zero.
2. What is constant along a cable under vertical loads? - The horizontal component of tension H.
3. Formula for H of a parabolic cable? - H = wL²/(8d).
