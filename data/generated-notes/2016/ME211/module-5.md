# Mechanics Of Solids And Mechanics Of Machines (ME211) - Module 5
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from kinematics to force analysis: free-body diagrams and equilibrium of machine members, then dynamic analysis using inertia forces and torques, D'Alembert's principle and superposition.

## Applied and constrained forces
- **Applied forces** are external loads, driving forces or weights acting on a member.
- **Constrained forces** (reactions) are developed at supports and joints to maintain constraints - they are unknown until equilibrium is solved.

## Free-body diagrams
**Definition:** an FBD isolates one member and shows all external forces and moments acting on it, replacing supports and joints by their reaction components.

Steps:
1. Isolate the body.
2. Draw all active forces (weight, applied loads, inertia forces).
3. Replace each support or joint by the appropriate reaction (pin: two components; roller: one normal; fixed: two components plus a moment).
4. Choose axes and apply equilibrium equations \(\sum F_x = 0\), \(\sum F_y = 0\), \(\sum M = 0\).

**Exam tip:** mark unknowns clearly and assume directions - a negative result simply reverses the assumed direction.

## Static equilibrium and member types
- **Two-force member:** forces act at only two points and, for equilibrium, must be equal, opposite and collinear - a link in a truss or a pin-jointed rod.
- **Three-force member:** three forces must be concurrent (or parallel) for equilibrium; their lines of action meet at a point.
- **Four-force member:** solve graphically by the polygon of forces and the polygon of the member.

**Static force analysis** in simple machine members determines the forces transmitted through pins and links. It may be solved graphically (force polygon) or analytically (component and moment equations).

## Dynamic force analysis
When members accelerate, inertia effects must be included.

- **Inertia force:** \(F_i = -m a\) (opposite to acceleration, through the centre of mass).
- **Inertia torque:** \(T_i = -I\alpha\) (opposite to angular acceleration).
- **D'Alembert's principle:** add inertia forces and torques to the applied forces, and the system can be treated as in static equilibrium.
- **Superposition principle:** the response to several forces equals the sum of responses to each force acting separately - valid for linear systems.

Procedure: find accelerations from kinematic analysis, compute inertia forces/torques, then solve the equilibrium equations for unknown reactions or input torque.

**Exam tip:** for a slider-crank, the inertia force of the reciprocating mass \(m_{rec}\) peaks near top dead centre and contributes strongly to shaking force.

## Quick self-check
1. *What defines a two-force member?* Forces at only two points, equal and opposite and collinear, with no applied moment.
2. *State D'Alembert's principle.* Adding inertia forces and torques reduces a dynamics problem to static equilibrium.
3. *Where do three force vectors on a three-force member intersect?* At a common concurrent point.
