# Robotics And Automation (221TME007) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Kinematics describes robot motion geometrically - positions, orientations and velocities - while dynamics adds masses, inertia and torques. This module covers homogeneous transforms, the Denavit-Hartenberg convention, inverse kinematics, the Jacobian and the equations of motion used in robot analysis.

## Coordinate frames and homogeneous transformations
A pose combines position and orientation. Represent it by a 4x4 homogeneous transform:

`T = [ R  p ; 0 1 ]`

where `R` is a 3x3 rotation matrix and `p` is a 3x1 position vector. Successive frames multiply: `T_0^n = T_0^1 T_1^2 ... T_{n-1}^n`.

- Rotation matrices about x, y and z are standard building blocks.
- Homogeneous form allows rotation and translation to be composed as one matrix product.

**Exam tip:** The inverse of a homogeneous transform is `T^-1 = [ R^T  -R^T p ; 0 1 ]` - do not simply transpose the whole 4x4 matrix.

## Forward kinematics and DH parameters
Forward kinematics maps joint variables to the end-effector pose. The Denavit-Hartenberg convention describes each link with four parameters:

- `a_{i-1}`: link length
- `alpha_{i-1}`: link twist
- `d_i`: link offset
- `theta_i`: joint angle

The single-link transform is `A_i = Rot_z(theta_i) Trans_z(d_i) Trans_x(a_{i-1}) Rot_x(alpha_{i-1})`.

Tiny example - a two-link planar arm with lengths `l1`, `l2` and joint angles `theta1`, `theta2`:

`x = l1 cos(theta1) + l2 cos(theta1 + theta2)`, `y = l1 sin(theta1) + l2 sin(theta1 + theta2)`

**Exam tip:** For a revolute joint `theta_i` is the variable; for a prismatic joint `d_i` is the variable.

## Inverse kinematics and the Jacobian
Inverse kinematics finds joint values for a desired pose. A solution may be unique, multiple, infinite or nonexistent, and solutions must be checked against joint limits.

- Closed-form (analytic) solutions exist for simple geometries.
- Numerical solutions iterate using the Jacobian.

The Jacobian `J(q)` relates joint rates to end-effector velocity: `v = J q_dot`. When `det(J) = 0` the robot is at a singularity: some end-effector velocities become impossible and joint speeds can blow up.

**Exam tip:** Singularities occur at workspace boundaries and also inside the workspace, for example at wrist alignment configurations.

## Dynamics and trajectory generation
The manipulator equation of motion is:

`M(q) q_ddot + C(q, q_dot) q_dot + g(q) = tau`

where `M` is the inertia matrix, `C` covers Coriolis and centrifugal terms, `g` is gravity and `tau` is the joint torque vector. It is derived by the Lagrange formulation (energy-based) or the recursive Newton-Euler formulation (force-based).

Trajectories are planned in joint space or Cartesian space. A trapezoidal velocity profile is simple; cubic polynomials match position and velocity; quintic polynomials also match acceleration.

**Exam tip:** A quintic polynomial has six coefficients precisely because it satisfies six boundary conditions - position, velocity and acceleration at both ends.

## Quick self-check
1. What are the four DH parameters? Link length `a`, twist `alpha`, offset `d` and joint angle `theta`.
2. What does `det(J) = 0` indicate? A kinematic singularity.
3. Why choose a quintic trajectory polynomial? It matches position, velocity and acceleration at both endpoints.
