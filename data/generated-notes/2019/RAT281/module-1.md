# Basics Of Robotics (RAT281) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces robotics as a field: what a robot is, how it is described anatomically, and how degrees of freedom determine its motion capability. It sets the vocabulary used in the rest of the notes.

## Definition and history of robotics
A robot is a programmable, multi-functional machine that can sense its environment and act on it, either autonomously or under human control.

- The word comes from the Czech "robota" (forced labour), used in Karel Čapek's play in 1920.
- Unimate (1961) was the first industrial robot, used by General Motors for die casting and welding.
- Modern robots range from fixed industrial arms to mobile robots, drones, and humanoids.
- Robotics draws on mechanical engineering, electronics, control theory, and computer science.

**Exam tip:** Define a robot by its three capabilities - programmability, sensing, and actuation - rather than by human shape.

## Robot anatomy
The anatomy of a manipulator consists of the arm, the wrist, and the end-effector, driven by actuators and connected by joints.

- Links: rigid bodies; joints: connections that constrain relative motion.
- Common joints: revolute (R, rotation), prismatic (P, translation), cylindrical, spherical, and screw.
- The base, shoulder, elbow, and wrist form the kinematic chain.
- The end-effector (gripper, tool) performs the task; the wrist orients it.
- Actuators provide motion; sensors measure joint position, force, vision.

**Exam tip:** Count joints, not links, when asked for the number of degrees of freedom of a serial arm.

## Degrees of freedom
Degrees of freedom (DOF) are the independent motions a robot can perform.

- A rigid body in space has six DOF: three translations and three rotations.
- Grübler's criterion for planar/spatial mechanisms: DOF = λ(N - 1 - j) + Σ f_i, where λ = 3 (planar) or 6 (spatial), N links, j joints, f_i joint freedoms.
- A serial arm needs at least 6 DOF for arbitrary position and orientation; redundant robots have more than 6, aiding obstacle avoidance.
- The workspace is the set of reachable positions; dexterity varies within it.

**Exam tip:** Example - a 6-axis industrial robot has 6 revolute joints, so it can place its tool at any pose in a reachable region.

## Robot configurations
The main manipulator geometries differ in the coordinate system of their first three joints.

- Cartesian (PPP): rectangular work envelope, simple control.
- Cylindrical (RPP): rotating column with radial and vertical motion.
- Spherical/polar (RRP): rotating base and shoulder with radial extension.
- Articulated/anthropomorphic (RRR): most versatile and common industrial configuration.
- SCARA (RRP horizontal plus vertical): fast planar assembly operations.
- Delta and parallel robots: high speed and stiffness in a smaller envelope.

**Exam tip:** The configuration determines the shape of the workspace - sketch it when comparing them.

## Robot applications and classification
- Industrial: welding, painting, assembly, pick-and-place, machining.
- Medical, agricultural, service, space, and military.
- Classified by control (remote, teach-pendant, autonomous), by drive (electric, hydraulic, pneumatic), or by geometry.
- Automation levels range from fixed automation through programmable robots to flexible and intelligent systems.

**Exam tip:** Justify a robot choice by task requirement - payload, speed, repeatability, and workspace - not by sophistication alone.

## Quick self-check
1. How many degrees of freedom has a rigid body in space? - Six.
2. Which robot configuration has a rectangular workspace? - Cartesian (PPP).
3. What is an end-effector? - The tool or gripper at the end of the arm that performs the task.
