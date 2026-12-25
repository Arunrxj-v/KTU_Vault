# Robotics and Automation (MRT302) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module introduces robotics: degrees of freedom, robot types and the anatomy of manipulators, standard configurations, mobile robot classes, dynamic characteristics, end effectors, ethics and applications. It establishes the vocabulary used in the rest of the course.

## Degrees of freedom and robot types
A rigid body in space has six degrees of freedom (DOF): three translations and three rotations.
- A manipulator's DOF equals the number of independently actuated joints; six DOF are needed for arbitrary position and orientation.
- Additional joints give redundancy; fewer than six restrict reachable poses.
- Robot types include manipulators, mobile robots, humanoids, and specialized machines.
- The workspace is the set of poses reachable by the end effector.
**Exam tip:** Count DOF as the number of independent joints, not the number of links.

## Anatomy of a robotic manipulator
A manipulator is a chain of links connected by joints, driven by actuators and coordinated by a controller.
- Links: rigid members; joints: revolute (R) or prismatic (P).
- Actuators: electric, hydraulic or pneumatic; sensors measure position, velocity, force.
- The controller computes commands from the path plan and feedback.
- The end effector performs the task at the end of the chain.
**Exam tip:** Draw the link–joint–link chain and label the base, arm, wrist and end effector.

## Robot configurations: PPP, RPP, RRP, RRR
Configuration is described by the joint sequence from base to wrist.
- PPP: three prismatic joints, like a gantry crane; simple kinematics, large rectangular workspace.
- RPP: revolute waist plus prismatic arm; cylindrical-type workspace.
- RRP: two revolute joints plus prismatic; spherical-type reach.
- RRR: all revolute, the most common articulated arm; flexible but more complex kinematics.
- The wrist typically adds RRR for orientation, giving six DOF overall.
**Exam tip:** Match each configuration to its workspace shape: rectangular, cylindrical, spherical, articulated.

## Mobile robots
Mobile robots move through their environment rather than manipulating objects from a fixed base.
- Wheeled robots: differential drive, Ackermann steering, omnidirectional wheels; simple and efficient on flat ground.
- Legged robots: handle rough terrain and stairs but need complex balance control.
- Aerial robots (drones): multirotors and fixed-wing; agility versus endurance.
- Underwater and surface-water robots: operate in marine environments for inspection, mapping and rescue.
**Exam tip:** Give one advantage and one limitation for each category rather than only naming them.

## Dynamic characteristics
These describe how quickly and effectively a robot performs motion.
- Speed of motion: maximum velocity of the end effector or joints.
- Load-carrying capacity: payload the robot can manipulate without losing accuracy or stability.
- Speed of response: bandwidth of the control system, settling time and accuracy.
- These trade off: higher payload usually lowers achievable speed and acceleration.
**Exam tip:** Link the three characteristics to actuator torque, inertia and control bandwidth.

## End effectors
End effectors are the "hands" of the robot that interact with the work.
- Mechanical grippers: jaws, linkages; can be two-finger or multi-finger.
- Special tools: welding torches, drills, dispensing nozzles, inspection probes.
- Magnetic grippers: for ferromagnetic objects; vacuum grippers: for smooth, flat surfaces; adhesive grippers: for delicate parts.
- Active grippers are actuated; passive grippers use the environment or part geometry.
**Exam tip:** Choose the gripper from the object's material and geometry: magnetic for steel, vacuum for glass or smooth plastic.

## Ethics and applications
Robotics raises ethical questions beyond engineering.
- Asimov's three laws are a literary guide, not a legal framework: a robot must not harm humans, must obey orders unless that conflicts with the first law, and must protect itself unless that conflicts with the first two.
- Real practice relies on safety standards, risk assessment, and human oversight.
- Applications: manufacturing and assembly, welding, medical robotics, agriculture, logistics, exploration, service and defence.
**Exam tip:** Mention human safety and accountability when discussing ethics; simple recitation of the three laws is rarely enough.

## Quick self-check
1. How many DOF does a rigid body in space have? Answer: Six.
2. What configuration is a gantry robot? Answer: PPP.
3. What gripper suits a smooth glass sheet? Answer: A vacuum gripper.
