# Structural Analysis-I (CE202) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module presents energy-based deflection methods and the first classical approach to indeterminate structures: the unit load method, Castigliano's theorems, the principle of virtual work, the method of consistent deformations, the force method and the minimum strain energy method.

## Unit Load Method for Deflection
- Apply an actual load system and compute the internal forces ($M$, $N$, $V$); then apply a **unit load** at the point and in the direction of the required displacement and compute the corresponding internal forces ($m$, $n$, $v$).
- For bending: $\delta = \int \frac{Mm}{EI}\,dx$; for axial (trusses): $\delta = \sum \frac{N n L}{AE}$; shear contributions are usually negligible.
- It gives displacement directly - no constant of integration - and works for any structure that can be analysed, determinate or indeterminate (if internal forces are known).
- Rotation is found by applying a unit moment instead of a unit force.

## Castigliano's Theorems
- **First theorem:** $\delta = \partial U/\partial P$ - the displacement in the direction of a load equals the partial derivative of strain energy with respect to that load.
- **Second theorem:** $\theta = \partial U/\partial M$ - rotation from a couple.
- Strain energy: $U = \int \frac{M^2}{2EI}\,dx$ (bending), $U = \int \frac{N^2}{2AE}\,dx$ (axial).
- To find deflection where no load acts, apply a fictitious load, differentiate, then set it to zero.

## Principle of Virtual Work
- For any equilibrium force system and compatible displacement system: external virtual work equals internal virtual work, $1\cdot\delta = \sum \int \frac{M m}{EI}\,dx + \sum \int \frac{N n}{AE}\,dx$.
- The unit load method is the practical application of this principle with a unit virtual force.
- It underlies influence lines and the flexibility/stiffness methods.

## Method of Consistent Deformations
- Choose the redundant reactions or internal forces, remove them, and analyse the remaining statically determinate **primary structure** under the actual loads.
- Write compatibility equations requiring the total displacement at each redundant to equal the known support movement (usually zero):
$$\Delta_{10} + R_1\delta_{11} + R_2\delta_{12} = 0.$$
- Solve for the redundants, then find all reactions and internal forces by superposition.
- The flexibility coefficients $\delta_{ij}$ are calculated by the unit load method.

## Introduction to Force Method
- General matrix form: $\{\Delta\} = [F]\{X\} + \{\Delta_0\}$, where $\{X\}$ are redundants, $[F]$ the flexibility matrix and $\{\Delta_0\}$ the displacements of the primary structure.
- Degrees of static indeterminacy determine the number of redundants.
- Choice of redundants is free but a good choice makes the flexibility matrix sparse or diagonal.

## Minimum Strain Energy Method
- Among all statically admissible force states, the true one minimises the complementary strain energy; for linear structures $\partial U/\partial R_i = 0$ gives the same equations as consistent deformations.
- Applied to a redundant $R$: differentiate the total strain energy and set it to zero, recovering Castigliano's result.
- It provides a theoretical basis for the force method rather than a separate computational technique.

**Exam tip:** Unit-load-method table and Castigliano's first theorem are high-yield; always establish the sign convention for $M$ and $m$ and keep it consistent, since a single sign slip changes the answer.

## Quick self-check
1. Write the unit load formula for deflection in bending. - $\delta = \int Mm/EI\,dx$.
2. What does Castigliano's first theorem state? - $\delta = \partial U/\partial P$.
3. How many compatibility equations does the consistent deformation method need? - One for each redundant.

