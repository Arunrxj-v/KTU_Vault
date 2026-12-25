# Basics Of Robotics (RAT281) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module explains how robot motion is described mathematically. It introduces coordinate frames, homogeneous transformations, and the forward and inverse kinematics problems for serial manipulators.

## Coordinate frames and transformations
A pose is described by a position vector and an orientation. Frame transformations convert coordinates between the base, joint, and tool frames.

- Rotation matrices are orthogonal: R^T R = I, det R = +1.
- Basic rotations about x, y, z by θ have the standard 3×3 forms; successive rotations do not commute.
- Homogeneous transformation: T = [[R, p], [0, 1]], a 4×4 matrix combining rotation R and translation p.
- Composition: T_0^n = T_0^1 T_1^2 ... T_(n-1)^n, one factor per joint.
- Inverse: T^-1 = [[R^T, -R^T p], [0, 1]].

**Exam tip:** Always multiply transformations in the correct order - right-multiplication moves a frame, left-multiplication moves a vector in the fixed frame.

## Denavit-Hartenberg parameters
The DH convention assigns four parameters per joint to standardise the link transformations.

- θ_i: joint angle (variable for a revolute joint).
- d_i: link offset (variable for a prismatic joint).
- a_i: link length.
- α_i: link twist.
- The standard DH transform is A_i = Rot(z, θ_i) Trans(z, d_i) Trans(x, a_i) Rot(x, α_i).

**Exam tip:** Assign z_i along the axis of joint i+1 and x_i as the common normal - most errors come from frame assignment, not from matrix multiplication.

## Forward kinematics
Forward kinematics computes the tool pose from given joint variables.

- Multiply the DH matrices: T = A1 A2 ... An.
- For a planar 2-link arm with lengths l1, l2 and joint angles θ1, θ2: x = l1 cos θ1 + l2 cos(θ1 + θ2), y = l1 sin θ1 + l2 sin(θ1 + θ2), φ = θ1 + θ2.
- The result is unique for a given joint vector.
- Used in simulation, path planning, and calibration.

**Exam tip:** Check with a known configuration, e.g. all angles zero, where the arm stretches along one axis.

## Inverse kinematics
Inverse kinematics finds joint variables for a desired tool pose.

- For the planar 2-link arm, using the cosine rule: cos θ2 = (x² + y² - l1² - l2²)/(2 l1 l2), and θ1 follows from the geometry; two solutions (elbow up/down) exist.
- Multiple solutions arise from reachability and from choices at each joint; a robot with 6 DOF can have up to 8 solutions for a pose.
- No closed-form solution exists for some geometries, so numerical methods (Jacobian inversion, optimisation) are used.
- Singularities occur where the Jacobian loses rank, e.g. a fully stretched arm or aligned wrist axes.

**Exam tip:** Check the workspace condition x² + y² ≤ (l1 + l2)² before solving - otherwise the pose is unreachable.

## The Jacobian
The Jacobian relates joint velocities to tool velocities: ẋ = J(q) q̇.

- Columns correspond to joints; for a revolute joint the linear part is z × (p_tool - p_joint).
- The Jacobian is used for velocity control, singularity analysis, and static force mapping (τ = J^T F).
- At a singularity det J = 0 and large joint velocities may be needed for small tool motion.
- The pseudo-inverse handles non-square or singular Jacobians.

**Exam tip:** A 6×6 Jacobian is square for a 6-DOF arm; redundancy makes it non-square.

## Quick self-check
1. Write a homogeneous transformation matrix. - T = [[R, p], [0 0 0, 1]].
2. How many DH parameters describe each joint? - Four (θ, d, a, α).
3. What is a singularity? - A configuration where the Jacobian loses rank and some tool motions require infinite joint velocity.
