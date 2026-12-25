# Introduction to Robotics (MRT301) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module develops the kinematics of robot manipulators: rotations and homogeneous transformations, the Denavit-Hartenberg representation, forward and inverse kinematics up to 3 DOF, and the Jacobian relating joint and end-effector velocities.

## Rotations - fundamental and composite
A 3×3 rotation matrix transforms coordinates between frames. The fundamental rotations are:
- Rx(θ) rotates y toward z: rows [1 0 0; 0 cosθ −sinθ; 0 sinθ cosθ]
- Ry(θ) rotates z toward x
- Rz(θ) rotates x toward y

Rotation matrices are orthogonal, R⁻¹ = Rᵀ, with det R = 1. Composite rotations are obtained by multiplying matrices in sequence - the order matters (non-commutative): R = Rz(θ)Rx(φ) means rotate about x first, then z, in fixed-frame composition.

## Homogeneous coordinates and transformations
Homogeneous coordinates append a scale factor, so a 3-D point is [x y z 1]ᵀ, allowing translation to be expressed as a matrix product:
T = [R  p; 0  0  0  1], a 4×4 matrix with rotation R and translation p.
Composite homogeneous transformations multiply in order, T = T1 T2 T3, and the inverse is T⁻¹ = [Rᵀ  −Rᵀp; 0 1]. A screw transformation combines rotation about and translation along an axis.

## Kinematic parameters and Denavit-Hartenberg representation
Each joint has four DH parameters: θ (joint angle), d (link offset), a (link length) and α (link twist). The link transformation is A_i = Rz(θi)·Tz(di)·Tx(ai)·Rx(αi), i.e. rotate about z, translate along z, translate along x, rotate about x. The z-axis of frame i is the joint i axis, and x_i is chosen along the common perpendicular to z_{i−1} and z_i. Two parameters are constant for each link and two vary (one for revolute joints, d for prismatic).

## Arm equation and direct kinematics
The arm equation (forward kinematics) is the product T_0^n = A1·A2·...·An, giving the position and orientation of the end effector relative to the base. For a 3-DOF arm, T = [n s a p; 0 0 0 1] with columns n (normal), s (sliding), a (approach) and p (position). Forward kinematics is straightforward matrix multiplication - direct kinematics problems up to 3 DOF are standard exercises.

## Inverse kinematics
Inverse kinematics finds joint values from the desired end-effector pose. General properties: solutions may not exist (the pose must lie in the workspace); multiple solutions usually exist (elbow up/down, left/right, wrist flip); solutions may be singular; closed-form solutions exist only for special geometries, otherwise numerical iteration is used. For a 3-DOF arm the wrist centre position is solved first by geometry or by equating matrix elements, and orientation is then solved separately. For a 3-DOF manipulator with a concurrent wrist, the wrist centre is at the intersection of the wrist axes, which greatly simplifies the solution (treated as a demonstration/assignment).

## Tool configuration Jacobian
The Jacobian J(q) relates joint velocities to end-effector velocities: v = J(q) q̇, where v = [linear velocity; angular velocity]. J is configuration-dependent; a singularity occurs where det J = 0, at which the robot loses a degree of freedom and the required joint velocities become unbounded for a given end-effector velocity. The Jacobian is also used for statics (τ = Jᵀ F), for singularity detection and in resolved-rate control.

## Quick self-check
1. What is the inverse of a homogeneous rotation-translation matrix? - [Rᵀ −Rᵀp; 0 1].
2. What are the four DH parameters? - θ, d, a, α.
3. What does det J = 0 mean? - A kinematic singularity where the robot loses a degree of freedom.
