# Robotics Engineering (MR302) - Module 2
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Robot kinematics relates joint variables to the position and orientation of the end effector. This module covers frames, homogeneous transformations, Denavit-Hartenberg parameters and forward and inverse kinematics.

## Position and orientation
A point is represented in a frame by a 3x1 vector. Orientation is described by a rotation matrix R (3x3, orthonormal, det R = 1), or by Euler angles, roll-pitch-yaw, or quaternions.

A homogeneous transformation combines rotation and translation:
```
T = [ R   p ]
    [ 0 0 0 1 ]
```
Composition: T0n = T01 T12 ... T(n-1)n.

## Rotation matrices
Rotation about z by theta:
```
[ cos  -sin  0 ]
[ sin   cos  0 ]
[  0     0   1 ]
```
Similarly for x and y. Successive rotations are multiplied in order; the order matters.

## Denavit-Hartenberg parameters
Each link is described by four parameters:
- a_i: link length (distance between z axes along x).
- alpha_i: link twist (angle between z axes).
- d_i: link offset (distance along z).
- theta_i: joint angle.

The standard DH transform is
```
A_i = Rot(z, theta) Trans(z, d) Trans(x, a) Rot(x, alpha)
```

Forward kinematics: multiply the A matrices to get T0n.

Example: a planar 2-link arm with lengths l1 and l2:
x = l1 cos(theta1) + l2 cos(theta1 + theta2)
y = l1 sin(theta1) + l2 sin(theta1 + theta2)
phi = theta1 + theta2

## Inverse kinematics
Given T06, find the joint variables. Methods: closed-form (geometric/algebraic) and numerical (Newton-Raphson, Jacobian inverse). Multiple solutions exist (elbow up/down, left/right, flip) and singularities may make the Jacobian singular.

For the planar 2-link arm:
cos(theta2) = (x2 + y2 - l1^2 - l2^2)/(2 l1 l2)
theta1 = atan2(y, x) - atan2(l2 sin theta2, l1 + l2 cos theta2)

## The Jacobian
The Jacobian J relates joint velocities to end-effector velocities: v = J qdot. When det J = 0 the robot is at a singularity, losing a DOF. The Jacobian is also used for force mapping tau = J^T F and for resolving redundancy.

## Quick self-check
1. What does a homogeneous transform combine? - Rotation and translation.
2. How many DH parameters per link? - Four.
3. Why does inverse kinematics have multiple solutions? - Because different joint configurations can reach the same pose.
