# Robotics Engineering (MR302) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces robotics: definitions, the anatomy of a manipulator, degrees of freedom, classifications and the basic components of a robotic system.

## What is a robot?
A robot is a programmable, multi-functional manipulator designed to move material, parts, tools or specialised devices through variable programmed motions for the performance of a variety of tasks (Robotics Industries Association definition). Key attributes are programmability, a mechanical structure, sensors, a controller and an energy source.

Asimov's three laws of robotics are a fictional ethical guideline:
1. A robot may not injure a human or allow harm through inaction.
2. A robot must obey humans unless this conflicts with the first law.
3. A robot must protect its own existence unless this conflicts with the first two laws.

## Anatomy of a robot
- Manipulator or arm: the mechanical structure.
- Links: rigid segments connected by joints.
- Joints: revolute (rotary) or prismatic (linear).
- End effector: gripper, tool or welding torch.
- Actuators: electric, hydraulic or pneumatic.
- Sensors: encoders, force, vision, proximity.
- Controller: executes the program and closes the servo loops.
- Power supply.

## Degrees of freedom
The number of independent motions of the mechanism. A rigid body in space has six degrees of freedom (three translation, three rotation). Industrial arms commonly have 5-6 DOF for positioning and orientation; redundant manipulators have more than six. Each joint adds one DOF for revolute and prismatic joints.

## Robot configurations
- Cartesian (gantry): three linear axes, rectangular work envelope.
- Cylindrical: rotary base, linear radial and vertical axes.
- Spherical (polar): two rotary and one linear axis.
- Articulated (revolute): three rotary axes, anthropomorphic.
- SCARA: two horizontal rotary joints and a vertical axis, fast for assembly.
- Parallel manipulator (delta robot): high speed, limited workspace.

## Classification
- By control: non-servo (limited sequence, pick-and-place) and servo-controlled (point-to-point, continuous path).
- By drive: electric, hydraulic, pneumatic.
- By application: welding, painting, assembly, handling, inspection.
- By generation: first generation (teach-and-replay), second (sensors), third (adaptive/autonomous).

## Work envelope and workspace
The reachable set of end-effector positions, determined by link lengths and joint limits. Accessibility, dexterity and the presence of singularities (where Jacobian rank drops) matter in design.

## Quick self-check
1. How many DOF has a rigid body in space? - Six.
2. What is a revolute joint? - A rotary joint.
3. Which configuration has only linear axes? - Cartesian.

## Key formulas
For a serial chain, DOF = number of joints (for a simple open chain in 3-D with 6-DOF task). Gruebler's criterion: M = 6(n - 1) - sum c_i, where n is the number of links and c_i the constraints of each joint.
