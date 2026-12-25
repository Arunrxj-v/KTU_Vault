# INDUSTRIAL ROBOTICS (MNRUT409) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module treats the geometry of motion: how positions and orientations are represented, how the Denavit-Hartenberg (D-H) convention describes a serial arm, how forward kinematics maps joint variables to the end-effector pose, and how trajectories are planned in joint or Cartesian space. It is the mathematical core needed before dynamic analysis and control.

## Fundamental and Composite Rotations

**Definition:** A fundamental rotation is a rotation about one coordinate axis; a composite rotation combines several.

Rotation matrices (right-handed, angle θ):

- Rₓ(θ) = [[1, 0, 0], [0, cosθ, −sinθ], [0, sinθ, cosθ]]
- R_y(θ) = [[cosθ, 0, sinθ], [0, 1, 0], [−sinθ, 0, cosθ]]
- R_z(θ) = [[cosθ, −sinθ, 0], [sinθ, cosθ, 0], [0, 0, 1]]

Composite rotations multiply in the order the rotations occur: for roll–pitch–yaw, R = R_z(yaw)·R_y(pitch)·Rₓ(roll). Rotations do not commute, so order matters.

**Tiny example:** Rotating point P = [1, 0, 0]ᵀ by 90° about z gives [0, 1, 0]ᵀ.

## Homogeneous Coordinates and Transformations

**Definition:** Homogeneous coordinates append a scale factor (1 for points, 0 for direction vectors) so that rotation and translation combine into one matrix.

T = [[R (3×3), d (3×1)], [0 0 0, 1]], and P′ = T·P.

For a point rotated by π about z and then translated by 3 along y:

T = [[−1, 0, 0, 0], [0, −1, 0, 3], [0, 0, 1, 0], [0, 0, 0, 1]], so P = [3, 0, −1, 1]ᵀ becomes [−3, 3, −1, 1]ᵀ.

**Exam tip:** Composite transforms are applied right-to-left: the rightmost matrix acts first on the point.

## Kinematic Parameters and D-H Representation

**Definition:** The D-H convention assigns four parameters to each joint–link pair.

- θᵢ: joint angle (revolute, variable)
- dᵢ: link offset along zᵢ₋₁
- aᵢ: link length along xᵢ
- αᵢ: link twist about xᵢ

The transform is Aᵢ = R_z(θᵢ)·T_z(dᵢ)·Tₓ(aᵢ)·Rₓ(αᵢ), giving

Aᵢ = [[cθ, −sθcα, sθsα, a·cθ], [sθ, cθcα, −cθsα, a·sθ], [0, sα, cα, d], [0, 0, 0, 1]].

For a revolute joint θ is the variable; for a prismatic joint d is the variable.

## Direct Kinematics – The Arm Equation

**Definition:** Forward (direct) kinematics computes the end-effector pose from the joint variables: T₀ⁿ = A₁·A₂·…·Aₙ (the arm equation).

**2-DOF planar elbow example:** link lengths L₁, L₂, joint angles θ₁, θ₂:

x = L₁cosθ₁ + L₂cos(θ₁+θ₂), y = L₁sinθ₁ + L₂sin(θ₁+θ₂), φ = θ₁ + θ₂.

For a 3-DOF arm, extend the same product with a third A matrix; the result is a 4×4 pose matrix whose position column gives the wrist centre and whose rotation block gives orientation.

**Exam tip:** For a two-link planar arm, be able to write both A matrices, multiply them, and quote the position equations.

## Forward vs Inverse Kinematics

**Definition:** Inverse kinematics finds joint variables that place the end effector at a desired pose.

- Forward: unique solution, straightforward matrix product.
- Inverse: often multiple solutions (elbow up/down, wrist flips), may have no solution outside the workspace, and requires geometric or algebraic solution.

**Exam tip:** A one-line comparison plus the multiplicity/workspace point is usually enough for a short answer.

## Joint Space Trajectory Planning

**Cubic polynomial:** θ(t) = a₀ + a₁t + a₂t² + a₃t³. With θ(0) = θ₀, θ(t_f) = θ_f and zero end velocities:

a₀ = θ₀, a₁ = 0, a₂ = 3(θ_f − θ₀)/t_f², a₃ = −2(θ_f − θ₀)/t_f³.

**Linear trajectory with parabolic blends:** the middle segment moves at constant velocity with parabolic (constant-acceleration) blends at the start and end, avoiding infinite acceleration. With blend time t_b and total time t_f:

θ̇ = (θ_f − θ₀)/(t_f − t_b), acceleration = θ̇/t_b.

**Exam tip:** Cubic gives smooth position and velocity but can overshoot; parabolic blends give a trapezoidal velocity profile and are the standard industrial choice.

## Cartesian Space Planning

**Definition:** The path is specified for the end-effector pose (straight lines, circles) and inverse kinematics is solved at each sample point.

- Produces a predictable path shape, essential for welding and painting.
- Computationally heavier, and can pass near singularities or outside the workspace.
- Joint-space planning is simpler and faster but the end-effector path is not a straight line.

**Exam tip:** "Joint space is cheaper, Cartesian space gives straight-line accuracy" summarises the distinction.

## Quick self-check

1. Why does the order of composite rotations matter? — Rotation matrices do not commute, so R_zR_y ≠ R_yR_z.
2. How many parameters does one D-H row use, and which are variable? — Four (θ, d, a, α); θ for revolute joints or d for prismatic joints.
3. What is the velocity profile of a linear trajectory with parabolic blends? — A trapezoid: constant acceleration, constant velocity, constant deceleration.
