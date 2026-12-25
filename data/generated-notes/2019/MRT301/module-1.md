# Introduction to Robotics (MRT301) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces robots and robotics, the anatomy of a manipulator, degrees of freedom and configurations, classification, end effectors, trajectory planning and obstacle avoidance.

## Definitions and types of robots
A robot is a programmable, multi-functional machine that manipulates material, parts or tools through programmed motions. Robotics is the science and technology of designing, building and controlling robots. Manipulators are fixed-base arms; mobile robots carry their base with them (wheeled, legged); aerial robots (drones) fly. Industrial robots are typically manipulators, while mobile robots serve in service, exploration and logistics.

## Anatomy of a robotic manipulator
A manipulator consists of links connected by joints, moved by actuators, observed by sensors and coordinated by a controller. Joints are revolute (R, rotation) or prismatic (P, translation). An open kinematic chain runs from the base to the end effector with no closed loops, as in a serial arm; a closed kinematic chain has loops, giving greater stiffness (as in parallel manipulators such as the Stewart platform). The end effector carries the tool or gripper.

## Degrees of freedom and configurations
The number of degrees of freedom (DOF) is the number of independent motions - for a serial arm with 1-DOF joints it equals the number of joints. Six DOF are needed for arbitrary position and orientation in 3-D space, but many tasks need fewer (e.g. 4 for pick-and-place). Common configurations, denoted by joint sequence:
- PPP - Cartesian/gantry (all prismatic)
- RPP - cylindrical
- RRP - spherical/polar
- RRR - articulated (revolute)

SCARA (Selective Compliance Assembly Robot Arm) is typically RRP: two horizontal revolute joints and a vertical prismatic joint - horizontally compliant but vertically stiff, ideal for planar assembly. PUMA is a six-axis articulated arm with a spherical wrist.

## Classification and the 3R wrist
Robots are classified by motion-control method - point-to-point (PTP), continuous path (CP) and controlled path - and by drive technology: electric (servo/stepper), hydraulic (high force) and pneumatic (fast, simple, low accuracy). The 3R concurrent wrist has three revolute axes intersecting at one point (spherical wrist), which decouples orientation from position and allows the inverse kinematics to be split into position and orientation parts.

## End effectors and grippers
End effectors are the tools at the end of the arm: mechanical grippers, special tools (welding torch, spray gun), magnetic grippers (ferrous parts), vacuum grippers (flat, non-porous objects), adhesive grippers and expandable mandrels. Grippers are active (actuated) or passive (spring-loaded). Selection considers object weight, shape, surface, cycle time, gripping force, sensing and safety.

## Trajectory planning
Trajectory planning generates the time history of joint or end-effector positions. Tasks decompose into path planning (geometric route) and trajectory planning (timing). In joint-space planning, a cubic polynomial θ(t) = a0 + a1t + a2t² + a3t³ satisfies the boundary conditions (initial/final positions and zero velocities); linear trajectories with parabolic blends (LSPB) give constant cruise velocity with limited acceleration; via points split the motion into segments. Cartesian-space planning interpolates the end-effector pose directly: point-to-point moves need only the final pose, while continuous-path moves follow a specified curve. Joint-space planning is simple but does not control the tool path; Cartesian planning controls the path but is heavier computationally and may pass near singularities.

## Obstacle avoidance
The artificial potential field (APF) method places the robot in a potential U = U_att + U_rep: an attractive potential pulls it toward the goal (e.g. U_att = ½ kρ_goal²) and repulsive potentials push it from obstacles (U_rep = ½ η(1/ρ − 1/ρ0)² for ρ < ρ0). The robot follows the negative gradient, F = −∇U. APF is simple and real-time, but suffers local minima and oscillation in narrow passages - often remedied by random restarts or hybrid planners.

## Quick self-check
1. What is an open kinematic chain? - A chain of links with no closed loop from base to end effector.
2. Why is a SCARA arm suited to assembly? - It is compliant horizontally and stiff vertically (RRP configuration).
3. What is the main drawback of artificial potential fields? - Local minima that trap the robot before the goal.
