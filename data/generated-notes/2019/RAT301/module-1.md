# INTRODUCTION TO ROBOTICS (RAT301) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces robot terminology and anatomy, manipulator configurations, wrist and end-effector design, and trajectory planning with obstacle avoidance.

## Robot definitions and types
A **robot** is an automatically controlled, reprogrammable, multipurpose manipulator programmable in three or more axes. **Robotics** is the science and technology of robots.

Types of robots:
- **Manipulators** - fixed-base arms for handling and assembly.
- **Mobile robots** - wheeled, legged and aerial platforms.
- **Other classes** - humanoid, collaborative, medical and service robots.

## Anatomy of a manipulator, kinematic chains and degrees of freedom
A manipulator is a chain of **links** connected by **joints** (revolute R or prismatic P), driven by **actuators** (electric, hydraulic, pneumatic), monitored by **sensors** (position, force, vision) and coordinated by a **controller**.

- **Open kinematic chain:** each joint connects exactly two links in series - a typical industrial arm.
- **Closed kinematic chain:** links form a loop - parallel mechanisms such as a Stewart platform.
- **Degrees of freedom (DOF):** the number of independent motion variables; six DOF are required for arbitrary position and orientation in space.

## Robot configurations and features
Configurations are named by the joint sequence: **PPP** (Cartesian/gantry), **RPP** (cylindrical), **RRP** (spherical/polar), **RRR** (articulated/elbow).

- **SCARA** - two parallel revolute joints for compliant horizontal motion plus a vertical prismatic axis; fast for assembly.
- **PUMA** - articulated RRR arm with a three-axis wrist; six DOF and high dexterity.
- Classification by motion control: point-to-point, continuous path; servo or non-servo. Drive technologies: electric, hydraulic, pneumatic.
- **3R concurrent wrist:** three intersecting revolute axes (roll-pitch-yaw) that orient the tool without changing position.

## End effectors
Classified as grippers and tools:

- **Mechanical, magnetic, vacuum and adhesive grippers.**
- **Active** grippers (driven) versus **passive** grippers (e.g., spring loaded).
- Selection considerations: payload, part shape and fragility, cycle time, gripping force, accuracy and environment. Special tools include welding torches, spray guns and drills.

**Exam tip:** Gripper selection is a frequent question - mention force, shape, material, speed and cost.

## Trajectory planning and obstacle avoidance
- **Task** (goal), **path** (geometric route), **trajectory** (path plus time history of position, velocity and acceleration).
- **Joint-space planning:** a cubic polynomial \(q(t)=a_0+a_1t+a_2t^2+a_3t^3\) uses the start and end positions and velocities to fix the four coefficients; linear trajectory with parabolic blends (LSPB) gives constant speed with smooth acceleration at the ends; via points split the motion into segments.
- **Cartesian-space planning:** interpolate the end-effector pose directly - intuitive but may hit joint limits or singularities.
- **Point-to-point (PTP)** cares only about the final pose; **continuous path (CP)** must follow the whole path.
- **Artificial potential field:** an attractive potential to the goal \(U_{att}=\frac12k_{att}\rho_{goal}^2\) plus a repulsive potential from obstacles; the robot moves along \(F=-\nabla U\). The main drawback is trapping in local minima.

## Quick self-check
1. What does 6 DOF mean? → Six independent motions giving arbitrary position and orientation.
2. How many coefficients does a cubic polynomial joint trajectory have? → Four, fixed by position and velocity boundary conditions.
3. Main drawback of potential fields? → Local minima.
