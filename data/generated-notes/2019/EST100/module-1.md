# Engineering Mechanics (EST100) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the language of engineering mechanics: the basic principles of statics, free body diagrams, and the analysis of concurrent coplanar forces. It develops the tools for resolving and combining forces and for writing equilibrium equations using projections and moments, including Varignon's theorem.

## Introduction to Engineering Mechanics
Engineering mechanics studies the behaviour of bodies at rest (statics) and in motion (dynamics) under the action of forces. It is the foundation for structural analysis, machine design and dynamics.

- Statics deals with the equilibrium of bodies; dynamics deals with motion and the forces producing it.
- A rigid body is assumed not to deform under the applied forces.
- The basic quantities are force (vector, newton), mass (kg), length (m) and time (s).

## Basic Principles of Statics
- **Parallelogram law:** two forces acting at a point have a resultant equal to the diagonal of the parallelogram formed by them: R = √(P² + Q² + 2PQ cos θ), with tan α = Q sin θ / (P + Q cos θ).
- **Equilibrium law:** a body remains in equilibrium only when the resultant of all forces acting on it is zero.
- **Principle of superposition:** the effect of a system of forces is the sum of the effects of the individual forces.
- **Principle of transmissibility:** the external effect of a force on a rigid body is unchanged if the force is moved along its line of action.
- **Law of action and reaction:** every action has an equal and opposite reaction.

## Free Body Diagrams (FBD)
An FBD isolates a body and shows all external forces acting on it: applied loads, weight, and support reactions with assumed directions.

- Remove the supports and replace them with the corresponding reactions: roller (one normal force), hinge (two components), fixed support (two forces and a moment), smooth surface (normal only).
- Show known loads with magnitude and direction; mark unknown reactions with symbols.
- Apply equilibrium equations to the FBD, not to the original assembly.

**Exam tip:** almost every mechanics problem starts with a correct FBD; wrong reactions (for example, forgetting the moment at a fixed support) cost the whole problem's marks.

## Concurrent Coplanar Forces
These are forces whose lines of action meet at a point and lie in the same plane.

- **Composition:** find a single resultant using the parallelogram law or by resolving into x and y directions.
- **Resolution:** Fx = F cos θ and Fy = F sin θ.
- **Equilibrium equations:** ΣFx = 0 and ΣFy = 0. For three non-parallel forces, Lami's theorem gives P/sin α = Q/sin β = R/sin γ.
- **Method of projections:** resolve every force on two perpendicular axes, sum, and equate to zero.
- **Method of moments:** take moments about a point to eliminate unknown forces passing through that point.

## Varignon's Theorem of Moments
The algebraic sum of the moments of two or more concurrent forces about any point equals the moment of their resultant about the same point: Mo = R × d = Σ(Fi × di). It is useful when a force at an angle is easier to handle as two rectangular components.

**Exam tip:** for a force applied at an angle to a bracket or beam, resolve it at the point of application and add the moments of the components instead of using the slant distance.

## Quick self-check
1. What is the difference between statics and dynamics? → Statics studies bodies at rest or in equilibrium; dynamics studies bodies in motion and the forces causing it.
2. State the principle of transmissibility. → A force can be moved along its line of action without changing its external effect on a rigid body.
3. Two forces of 3 N and 4 N act at right angles. Find the resultant. → R = √(3² + 4²) = 5 N.
