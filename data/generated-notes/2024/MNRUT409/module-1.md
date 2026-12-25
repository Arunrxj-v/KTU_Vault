# INDUSTRIAL ROBOTICS (MNRUT409) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module builds the basic vocabulary of industrial robotics: the families of robots, the mechanical anatomy of a manipulator, the performance figures used when choosing a robot for an application, the end effectors it carries, and the standard joint configurations. These ideas recur in later modules, where kinematics, dynamics and applications depend on the structure described here.

## Types of Robots

**Definition:** Robots are classified by how they move and where they operate.

- **Manipulators:** fixed-base arms made of links and joints; the classic industrial robot used for handling, welding and assembly.
- **Mobile robots:** move through their environment. Wheeled robots (differential drive, omni-directional, Ackermann steering) are the most common; legged robots (biped, quadruped) handle rough terrain; aerial robots (multirotor, fixed-wing) operate in three-dimensional space.

**Exam tip:** Be ready to contrast a manipulator (fixed base, dexterous arm) with a mobile robot (moving base, limited manipulation) in one or two lines.

## Anatomy of a Robotic Manipulator

**Definition:** The manipulator is an assembly of rigid **links** connected by **joints**, moved by **actuators** and coordinated by a **controller** using **sensor** feedback.

- **Joints:** revolute (R, rotational) or prismatic (P, linear).
- **Actuators:** electric (servo motors), hydraulic or pneumatic.
- **Sensors:** encoders/resolvers for joint position, tachometers, force/torque sensors, vision.
- **Open kinematic chain:** every link is connected in a single serial path from base to end effector (the usual manipulator).
- **Closed kinematic chain:** links form loops (e.g. four-bar or parallel mechanisms), giving higher stiffness but a smaller workspace.
- **Degrees of freedom (DOF):** the number of independent motions. For a mechanism, DOF = 6(N − J − 1) + Σfᵢ in space (3(N − J − 1) + Σfᵢ in a plane), where N = links, J = joints, fᵢ = DOF of joint i.

A six-DOF arm is the minimum for arbitrary position and orientation of the end effector.

## Robot Considerations for an Application

**Definition:** The performance envelope that decides whether a robot fits a task.

- **Number of axes:** each joint/axis adds a DOF; 4 axes suit simple handling, 6 suit general manipulation.
- **Work volume:** the 3-D region the end effector can reach.
- **Capacity and speed:** payload (kg) and cycle rate.
- **Stroke and reach:** travel per axis and maximum radial distance from the base.
- **Repeatability:** closeness of repeated visits to the same taught point.
- **Precision:** the resolution/closeness of grouped points around a target.
- **Accuracy:** closeness of the achieved point to the commanded point. Repeatability is usually better than accuracy.
- **Operating environment:** clean room, hazardous, high-temperature or wash-down conditions.
- **Point-to-point (PTP) vs continuous path (CP) control:** PTP controls only the end point of each move (pick-and-place); CP interpolates the whole path (welding, painting).

**Exam tip:** A robot is often repeatable but not accurate; both figures are normally quoted in datasheets.

## End Effectors

**Definition:** The device attached to the wrist that interacts with the work object.

- **Mechanical grippers:** jaws or fingers driven by electric, pneumatic or hydraulic actuators; can have two or more fingers.
- **Magnetic grippers:** electromagnets or permanent magnets for ferromagnetic parts only.
- **Vacuum grippers:** suction cups fed by a vacuum pump or venturi; ideal for flat, smooth, lightweight sheets.
- **Active grippers** use a powered actuator to close/open; **passive grippers** rely on springs, magnets, vacuum cups or compliance without a controlled actuator.

Gripper choice depends on part weight, shape, material, surface finish and required gripping force.

## Robot Configurations

**Definition:** The arrangement of joints from base to wrist defines the arm geometry.

- **PPP (Cartesian/gantry):** three prismatic axes; rectangular work volume; simple control.
- **RPP (cylindrical):** one rotation plus two translations; cylindrical work envelope.
- **RRP (spherical/polar):** two rotations plus one translation; spherical envelope.
- **RRR (articulated/jointed arm):** anthropomorphic, most dexterous, most common industrial arm.
- **SCARA** (Selective Compliance Assembly Robot Arm): two horizontal revolute joints plus a vertical prismatic axis (RRP-like); compliant horizontally, rigid vertically; fast, ideal for assembly and pick-and-place.
- **PUMA** (Programmable Universal Machine for Assembly): six-axis articulated arm with a spherical wrist; a benchmark welding/assembly robot.

**Exam tip:** Sketch the structure and workspace for each configuration; the exam frequently asks for the four basic configurations with diagrams.

## Quick self-check

1. What is the difference between repeatability and accuracy? — Repeatability is the scatter of repeated visits to the same point; accuracy is how close the robot gets to the commanded point.
2. Which configuration is a SCARA robot? — A horizontal RRP-type arm (two revolute joints plus a vertical prismatic axis).
3. When is point-to-point control sufficient? — When only the destination matters (pick-and-place, machine loading), not the intermediate path.
