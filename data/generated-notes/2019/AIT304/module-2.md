# Robotics And Intelligent System (AIT304) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the anatomy and kinematics of robotic manipulators: links, joints and end effectors, degrees of freedom, common joint configurations, coordinate transformations and the factors that shape manipulator design.

## Anatomy of a robotic manipulator
A manipulator consists of a fixed base, a chain of links connected by joints (revolute R or prismatic P), actuators driving the joints, sensors (encoders, force/torque), a controller, and an end effector at the tool flange. Revolute joints rotate, prismatic joints translate. The arrangement of joints defines the workspace and the kinematics.

End effectors include two-finger and multi-finger grippers, suction cups, magnetic grippers, welding torches, spray guns and drills. Selection depends on the object's shape, weight, material, required force and precision: grippers for solid parts, suction for flat smooth surfaces, magnetic for ferrous metals, and process tools for welding or painting.
**Past KTU question:** Explain the anatomy of a robotic manipulator with a neat diagram. What are the various types of end effectors used in robotics, and how are they selected based on task requirements?

## Degrees of freedom (DOF)
DOF is the number of independent joint motions. Six DOF allow arbitrary position and orientation of the end effector in 3D space; fewer DOF restrict tasks (e.g. 3-DOF pick-and-place), and extra DOF create redundancy that improves dexterity and obstacle avoidance but makes inverse kinematics and control harder. Examples: a 3-DOF Cartesian arm for simple assembly, a 6-DOF welding robot, a 7-DOF redundant arm for human-like reach.
**Past KTU question:** Explain how degrees of freedom influence the complexity of tasks a robotic manipulator can perform, with examples.

## Common configurations: PPP, RPP, RRP, RRR
- PPP (Cartesian/gantry): three prismatic joints, a rectangular workspace, simple control, good for pick-and-place.
- RPP (cylindrical): one revolute and two prismatic joints, a cylindrical workspace, good for reaching around a vertical axis.
- RRP (spherical-like, often used in SCARA variants): two revolute joints for orientation and one prismatic for reach, compact and fast for planar tasks.
- RRR (articulated): three revolute joints, a flexible spherical-ish workspace, most human-like but with complex kinematics and more workspace singularities.
**Past KTU question:** Describe how PPP, RPP, RRP, and RRR robot configurations differ in structure and movement capabilities.

## Coordinate transformations
A point is transformed by rotation matrices and translation vectors, often combined in homogeneous 4×4 matrices:
T = [[R, t], [0 1]].

Example: P = (7, 3, 1), first rotate 90° about z: (x, y, z) → (-y, x, z) = (-3, 7, 1). Then rotate 90° about y: (x, y, z) → (z, y, -x) = (1, 7, 3). Then translate [4, -3, 7]: (5, 4, 10). So the final coordinates are (5, 4, 10).
**Past KTU question:** A point P (7, 3, 1) ... rotation of 90° about z, then 90° about y, then translation [4, -3, 7]. Find the coordinates.

## Modularity for code reuse
Modular robot software separates perception, planning, control and hardware abstraction into reusable components with clear interfaces. Benefits: code reuse across robots, easier testing, swapping sensors or algorithms, and community sharing; costs: interface overhead and integration effort.

**Past KTU question:** Discuss the concept of Modularity for code reuse and sharing.

## Quick self-check
1. How many DOF are needed for arbitrary pose in 3D? - Six.
2. Which configuration has three prismatic joints? - PPP (Cartesian).
3. After a 90° rotation about z, what happens to (7, 3)? - It becomes (-3, 7).
