# Robotics And Automation (221TME007) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the vocabulary and hardware of industrial robotics: what a robot is, how it is assembled from links, joints and actuators, how its mobility is counted, and how robots are classified. It closes with the automation concepts that place a robot inside a manufacturing system.

## Robot definition and anatomy
A robot is a reprogrammable, multifunctional manipulator designed to move material, parts, tools or specialised devices through variable programmed motions to perform a variety of tasks.

Key points:
- The manipulator consists of a base, an arm, a wrist and an end effector.
- Links are connected by joints, which are either revolute (rotary) or prismatic (sliding).
- Actuators drive the joints; sensors measure joint or task state; the controller coordinates everything.
- The term "reprogrammable" separates robots from fixed-purpose machinery.

**Exam tip:** The words *reprogrammable* and *multifunctional* are the classic distinguishing features of a robot in exam definitions.

## Degrees of freedom and configuration
Degrees of freedom (DoF) are the number of independent motions a mechanism can perform. A free rigid body in space has 6 DoF: three for position and three for orientation.

For a mechanism, mobility can be counted with the Kutzbach–Grübler criterion:

`M = 6(N - J - 1) + Σ f_i`

where `N` is the number of links including the fixed frame, `J` the number of joints, and `f_i` the DoF of joint `i`. For planar mechanisms the leading constant is 3 instead of 6.

Tiny example: a 6-revolute open-chain arm has `N = 7`, `J = 6`, each `f_i = 1`, so `M = 6(7 - 6 - 1) + 6 = 6`.

**Exam tip:** The number of joints is not always the DoF count - a 7-joint arm is redundant, and closed chains reduce mobility.

## Robot classifications
Robots are grouped by geometry, drive, control and application.

- Geometry: Cartesian (PPP), cylindrical (RPP), spherical/polar (RRP), SCARA, articulated (RRR) and delta (parallel).
- Drive: electric, hydraulic or pneumatic.
- Control: limited-sequence, playback, point-to-point, continuous-path and intelligent/sensor-based.
- Application: pick-and-place, welding, painting, machining, assembly and inspection.

The geometry fixes the shape of the work envelope: Cartesian robots give a box, cylindrical robots a cylinder, and articulated arms a roughly spherical envelope.

**Exam tip:** SCARA arms are popular for planar assembly because they are stiff vertically but compliant in the horizontal plane.

## Basic automation concepts
Automation is the substitution of human effort by machines in a process. Its hierarchy runs from device to machine to cell to system to plant.

- Fixed (hard) automation: dedicated equipment, very high volume, almost no flexibility.
- Programmable automation: batch production with reprogrammable equipment.
- Flexible automation (FMS): handles a family of parts with quick changeover.

A robot work cell contains the robot, end effector, part feeders, fixtures, guards, sensors and an interlocked controller or PLC.

**Exam tip:** Compare fixed and flexible automation on volume versus product variety - it is a standard short-answer question.

## Quick self-check
1. How many DoF does a free rigid body in space have? Six: three translational, three rotational.
2. Which robot geometry gives a cylindrical work envelope? The cylindrical (RPP) configuration.
3. What distinguishes point-to-point from continuous-path control? P2P only guarantees the end points; continuous path interpolates the entire trajectory.
