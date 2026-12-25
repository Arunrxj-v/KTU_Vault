# Mechanics Of Solids And Mechanics Of Machines (ME211) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module starts with the fundamentals of stress and strain and the relationships between elastic constants, then applies them to axially loaded members, trusses, thermal and impact loading. It builds the strength-of-materials base used throughout the course.

## Stress, strain and material constants
**Definition:** stress is internal force per unit area (\(\sigma = P/A\)); strain is deformation per unit length (\(\varepsilon = \delta/L\)).

- Hooke's law in one dimension: \(\sigma = E\varepsilon\), where \(E\) is Young's modulus.
- **Poisson's ratio** \(\nu = -\varepsilon_{lateral}/\varepsilon_{axial}\).
- Relations between constants: \(E = 2G(1+\nu)\) and \(E = 3K(1-2\nu)\), with \(G\) the shear modulus and \(K\) the bulk modulus.

## Axial loading
For a bar of uniform section, elongation is \(\delta = PL/AE\). For varying section or load:

\[
\delta = \sum \frac{P_i L_i}{A_i E_i}
\]

**Exam tip:** keep sign conventions consistent (tension positive) and convert units (MPa, mm, N) before substituting.

## Statically determinate and indeterminate problems
- **Determinate:** equilibrium equations alone are enough to find all reactions and member forces.
- **Indeterminate:** there are more unknowns than equilibrium equations; compatibility of displacements plus equilibrium is required.

For a bar in parallel or series with supports, set the total deformation to zero (if the ends are fixed) and solve the resulting equations together with the equilibrium equations.

## Plane and space trusses
A **truss** is a triangulated framework of two-force members connected at joints.

- **Method of joints:** apply \(\sum F_x = 0, \sum F_y = 0\) at each joint - efficient for finding all member forces.
- **Method of sections:** cut the truss, choose a section exposing the desired member and take moments or force sums - efficient for selected members.
- A plane truss is statically determinate when \(m + r = 2j\) (members, reaction components, joints); a space truss when \(m + r = 3j\).
- Identify **zero-force members** by inspection to simplify analysis.

## Thermal stresses
When a member is prevented from expanding freely, a temperature change \(\Delta T\) produces stress:

\[
\sigma = E\alpha\Delta T
\]

for complete restraint, where \(\alpha\) is the coefficient of thermal expansion. For partial restraint, combine the free expansion \(\alpha L\Delta T\) with the elastic deformation in a compatibility equation.

## Impact loading
An impact load applies energy suddenly, producing stress larger than the static value. Equating the loss of potential energy to the strain energy stored:

\[
\sigma_{dyn} = \sigma_{st}\left(1 + \sqrt{1 + \frac{2h}{\delta_{st}}}\right)
\]

for a weight dropped through height \(h\), where \(\sigma_{st}\) and \(\delta_{st}\) are the static stress and deflection. For suddenly applied load (no drop), the dynamic factor is 2.

**Exam tip:** impact stresses are reduced by increasing the member's compliance (longer, lower-modulus member) because a larger static deflection reduces the dynamic factor.

## Quick self-check
1. *Write the relation between E, G and Poisson's ratio.* \(E = 2G(1+\nu)\).
2. *What condition determines a plane truss?* \(m + r = 2j\), with \(m\) members, \(r\) reactions and \(j\) joints.
3. *Why is impact stress higher than static stress?* The applied energy is absorbed as strain energy over a small deflection, requiring a larger stress.
