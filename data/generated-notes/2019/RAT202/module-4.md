# Kinematics And Dynamics Of Mechanisms (RAT202) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the dynamics of rigid bodies and the Newton-Euler formulation used for robot manipulators. It also introduces inertia properties and rotation matrices needed for spatial analysis.

## Mass moment of inertia and radius of gyration
The mass moment of inertia measures resistance to angular acceleration: I = ∫ r² dm.

- Radius of gyration k: I = m k².
- For standard shapes: a slender rod about its centre I = mL²/12; a disc about its axis I = mR²/2; a solid sphere I = 2mR²/5.
- The parallel-axis theorem: I = I_cm + m d².
- For a composite body, sum the inertias of the parts about the same axis.

**Past KTU question:** Explain the concept of mass moment of inertia and radius of gyration.

**Exam tip:** Always compute about the axis of rotation, not about the centre of mass, unless using the parallel-axis theorem.

## Product of inertia, principal axes and rotation matrices
The inertia tensor of a rigid body is

I = [[Ixx, -Ixy, -Ixz], [-Ixy, Iyy, -Iyz], [-Ixz, -Iyz, Izz]].

- Products of inertia measure mass asymmetry about the coordinate planes.
- Principal axes are the eigenvectors of the inertia tensor; the corresponding eigenvalues are the principal moments, and about them the products vanish.
- A rotation matrix R maps a vector from one frame to another; for a rotation about z by θ, Rz = [[cosθ, -sinθ, 0], [sinθ, cosθ, 0], [0, 0, 1]], and R is orthogonal with R⁻¹ = Rᵀ.
- The inertia tensor transforms as I' = R I Rᵀ.

**Past KTU question:** Write the relation of principal moments and principal axes; explain moment of inertia, product of inertia and principal axes, and rotation matrices.

**Exam tip:** Symmetry axes are principal axes - use this to skip eigenvector work for common shapes.

## Euler's equations of rigid-body rotation
For a rigid body rotating about a point (or its centre of mass), with principal moments I1, I2, I3 and angular velocities ω1, ω2, ω3:

M1 = I1 ω̇1 - (I2 - I3) ω2 ω3
M2 = I2 ω̇2 - (I3 - I1) ω3 ω1
M3 = I3 ω̇3 - (I1 - I2) ω1 ω2

- These are the rotational equations of motion in the body frame.
- The gyroscopic terms (products of angular velocities) explain torque-free precession and the behaviour of a spinning top.
- For a planar mechanism, only one component survives: M = I α.

**Past KTU question:** Derive Euler's equation of rigid-body rotation motion; write Euler's equation for pure rigid-body rotation about a point.

**Exam tip:** In the principal-axis frame the inertia tensor is diagonal, which is why Euler's equations are written there.

## Newton-Euler formulation for a two-DOF planar manipulator
The Newton-Euler method combines translational and rotational equations for each link, recursively.

- Forward recursion (base to end-effector): compute angular velocity, angular acceleration, and linear acceleration of each link's centre of mass from the joint motion.
- Backward recursion (end-effector to base): compute the force and moment at each joint using F = m a_cm and M = I α + ω × (I ω).
- For a two-DOF planar arm with links of length l1, l2, masses m1, m2 and inertias I1, I2, the joint torques are obtained in closed form, including the coupling term from the second link's motion.
- The result is the basis of computed-torque control.

**Past KTU question:** Describe the formulation of the Newton-Euler equation of motion for a two-DOF planar robot manipulator; describe the forward dynamic analysis problem.

**Exam tip:** Forward dynamics finds accelerations from torques; inverse dynamics finds torques from a desired motion.

## Robotic configurations
Manipulator arms are classified by the first three joints, and the configuration fixes the shape of the workspace.

- Cartesian (PPP): three orthogonal translations; rectangular workspace; simplest control.
- Cylindrical (RPP): rotating base plus radial and vertical translation; cylindrical workspace.
- Spherical/polar (RRP): two rotations plus radial extension; spherical workspace.
- Articulated (RRR): three rotations; most dexterous and most common industrially.
- SCARA: two horizontal rotations plus vertical translation; fast for planar assembly.

The same dynamic formulation (Newton-Euler or Lagrange) applies to all of them; only the kinematic structure changes.

**Exam tip:** Sketch the workspace of each configuration - the exam answer usually earns marks for the shape and for a matching application.

## Quick self-check
1. What is the radius of gyration? - k = √(I/m), the distance at which the whole mass could be concentrated to give the same inertia.
2. How is the inertia tensor transformed under a rotation R? - I' = R I Rᵀ.
3. Which equations give the rotational dynamics of a rigid body? - Euler's equations.
