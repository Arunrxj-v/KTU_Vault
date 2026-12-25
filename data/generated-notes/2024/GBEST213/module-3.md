# Engineering Mechanics (GBEST213) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module turns to dynamics: rectilinear translation treated by kinematics and kinetics, D'Alembert's principle, motion on horizontal and inclined surfaces, connected bodies, and combined translation plus rotation. The key skill is choosing between force-based (Newton) and energy or D'Alembert formulations.

## Rectilinear translation: kinematics and kinetics
**Kinematics** describes motion without reference to forces; **kinetics** relates forces to motion.
- For constant acceleration: v = u + at, s = ut + ½at², v² = u² + 2as.
- Newton's second law: ΣF = ma, where a is measured in an inertial frame.
- Work-energy form: work done by the resultant = change in kinetic energy, useful when a path is given but time is not.
**Exam tip:** List the knowns (u, v, a, s, t) before choosing an equation; never mix two different intervals.

## D'Alembert's principle
The equation of motion ΣF = ma can be rewritten as ΣF - ma = 0, treating the **inertia force** ma, reversed in direction, as an additional force.
- The body is then treated as if in equilibrium, so ordinary statics equations apply.
- It is especially useful for connected bodies and for finding reactions during acceleration.
- Inertia force acts opposite to the acceleration.

## Motion on horizontal and inclined surfaces
For a block on a rough horizontal plane pulled by a force P at angle θ:
- N = mg - P sin θ, friction = μN, and P cos θ - μN = ma.
On an inclined plane of angle α:
- Component of weight along the plane = mg sin α, normal = mg cos α.
- Moving up: ma = P - mg sin α - μmg cos α; moving down: ma = mg sin α - μmg cos α.
**Exam tip:** Resolve along and perpendicular to the plane, not horizontally and vertically.

## Motion of connected bodies
For two blocks joined by a light inextensible string over a light frictionless pulley:
- Treat the system as one: net driving force = (m1 - m2)g, total mass = m1 + m2, so a = (m1 - m2)g/(m1 + m2).
- Tension is found by applying the equation of motion to either block alone: T - m2g = m2a.
- The string constraint gives both bodies the same magnitude of acceleration.
**Exam tip:** Solve the system first, then isolate one body for tension; checking both blocks gives the same T.

## Combined motion of translation and rotation
A body can rotate about an axis while that axis itself translates, as in a rolling wheel or pulley.
- Rigid-body planar motion: ΣF = m aG and ΣMG = IG α.
- Rolling without slipping links them: v = ωR and a = αR.
- Kinetic energy: KE = ½m vG² + ½IG ω².
- For a pulley of mass M and radius R, the torque equation is (T1 - T2)R = I α.

## Quick self-check
1. In D'Alembert's principle, what replaces ma? — An inertia force ma acting opposite to acceleration.
2. Tension in a string between two accelerating blocks: why is it not just m2g? — Because the lower block accelerates, so T = m2(g + a).
3. Rolling without slipping relation? — v = ωR.
