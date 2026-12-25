# INTRODUCTION TO ROBOTICS (RAT301) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Kinematics relates joint variables to end-effector pose without considering forces. This module covers homogeneous transformations, the Denavit-Hartenberg representation, direct and inverse kinematics up to 3 DOF, and the Jacobian.

## Rotations, translations and homogeneous coordinates
A point is written in homogeneous coordinates \(\tilde p=[x\ y\ z\ 1]^T\), so rotation and translation combine in one 4×4 matrix:

\[
T=\begin{pmatrix}R&p\\0&1\end{pmatrix}
\]

- Fundamental rotations \(R_x(\theta)\), \(R_y(\theta)\), \(R_z(\theta)\); composite rotations do not commute, so order matters.
- Composite transformations multiply in order: \(T_0^n=T_0^1T_1^2\cdots T_{n-1}^n\).
- **Screw transformations** combine a rotation about an axis with a translation along it.

## Denavit-Hartenberg representation and arm equation
Each link frame is described by four D-H parameters: twist \(\alpha_i\), link length \(a_i\), offset \(d_i\) and joint angle \(\theta_i\). The standard transform is

\[
T_i=\begin{pmatrix}
\cos\theta_i & -\sin\theta_i\cos\alpha_i & \sin\theta_i\sin\alpha_i & a_i\cos\theta_i\\
\sin\theta_i & \cos\theta_i\cos\alpha_i & -\cos\theta_i\sin\alpha_i & a_i\sin\theta_i\\
0 & \sin\alpha_i & \cos\alpha_i & d_i\\
0&0&0&1\end{pmatrix}
\]

The arm equation \(T_0^n=T_0^1T_1^2\cdots T_{n-1}^n\) gives the tool pose for given joint values.

**Exam tip:** Assign frames carefully - z along each joint axis, x along the common normal - and present the D-H table (link, α, a, d, θ); it is usually expected in the answer.

## Direct kinematics up to 3 DOF
Multiply the individual link transforms. Example - planar 2R arm with lengths l1, l2:

\[
x=l_1\cos\theta_1+l_2\cos(\theta_1+\theta_2),\quad
y=l_1\sin\theta_1+l_2\sin(\theta_1+\theta_2),\quad
\phi=\theta_1+\theta_2
\]

For 3 DOF the tool position is three coordinates; the symbolic product is straightforward.

## Inverse kinematics
Given the desired pose, find the joint variables. General properties:

- Multiple solutions are possible (elbow-up/elbow-down), zero solutions (unreachable) or infinitely many (redundant robot).
- The equations are nonlinear and trigonometric; geometry gives closed forms for simple arms.

For a 3-DOF manipulator with a **concurrent wrist** (axes intersecting at one point), decouple the problem: solve position for the arm joints, then orientation for the wrist joints (demonstration/assignment only).

**Exam tip:** For the planar 2R arm use the law of cosines: \(\cos\theta_2=(x^2+y^2-l_1^2-l_2^2)/(2l_1l_2)\).

## Jacobian and velocity relations
The tool configuration Jacobian relates joint rates to tool velocity:

\[
\begin{pmatrix}v\\\omega\end{pmatrix}=J(q)\dot q
\]

For the planar 2R arm,

\[
J=\begin{pmatrix}-l_1s_1-l_2s_{12}&-l_2s_{12}\\ l_1c_1+l_2c_{12}&l_2c_{12}\end{pmatrix}
\]

Singularities occur where \(\det(J)=0\) - the arm loses a DOF and infinite joint rates may be demanded. The Jacobian also links statics and dynamics via \(\tau=J^TF\).

## Quick self-check
1. How many D-H parameters per link? → Four.
2. Why can inverse kinematics have multiple solutions? → Different arm configurations (e.g., elbow up/down).
3. What does det(J)=0 indicate? → A kinematic singularity.
