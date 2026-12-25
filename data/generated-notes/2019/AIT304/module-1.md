# Robotics And Intelligent System (AIT304) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces robotics and mobile robot mobility: robot classification, locomotion, steering and manoeuvrability, holonomic versus non-holonomic motion, omnidirectional and differential drives, and the dynamic characteristics of mobile robots.

## Classification of mobile robots
Wheeled robots are fast, stable and energy-efficient on flat ground but struggle with stairs and rough terrain. Legged robots handle irregular terrain and stairs but are mechanically complex, slower and less efficient. Aerial robots (drones) cover 3D space quickly but have limited payload and endurance. The choice depends on terrain, payload, speed and energy budget.
**Past KTU question:** Compare wheeled, legged, and aerial mobile robots.

## Robot design factors
Key factors influencing design: task and environment, payload, speed and accuracy requirements, degrees of freedom, power source, cost, reliability, safety, size/weight, sensors and control electronics, and maintainability.
**Past KTU question:** List and define the factors influencing the design of a robot.

## Steerability and manoeuvrability
Steerability is the ability to change the direction of motion - the degree of freedom to orient the robot's path. Manoeuvrability is the ability to move in the workspace in an agile way; in mobile-robot theory it is often decomposed into degrees of mobility (driving) and degrees of steerability. A robot with high manoeuvrability can reach a configuration adroitly; car-like robots are less manoeuvrable than omni-drive robots.
**Past KTU question:** Define the terms Steerability, and Manoeuvrability.

## Holonomic vs non-holonomic
A holonomic robot can move in any direction independently (e.g. omni-direction wheels or Mecanum wheels) - the number of controllable degrees of freedom equals the configuration-space dimension. A non-holonomic robot has constraints on velocity, e.g. a car cannot move sideways, so some configurations require manoeuvres (parallel parking). Differential drive is non-holonomic.
**Past KTU question:** Differentiate between holonomic and nonholonomic robots.

## Omnidirectional vs differential drive
An omnidirectional wheeled mobile robot uses wheels with rollers (Mecanum or omni) so it can translate in any direction without rotating first. A differential-drive robot has two independently driven wheels and a castor; it can move forward and turn, but must rotate to change heading. The differential drive is simpler, cheaper and easier to model, while omni-drive gives superior manoeuvrability in tight spaces.
**Past KTU question:** Define an omnidirectional wheeled mobile robot. How does its movement differ from a differential-drive robot?

## Significance of differential drive
Differential drive is simple, robust and cheap, needs only two driven wheels, allows a zero turning radius (spin in place), and has a well-understood kinematic model that is used in many robots and teaching platforms.
**Past KTU question:** Write the significance of differential drive, in mobile robotics.

## Wheel types
Four basic wheel types: fixed (standard) wheel, steerable wheel, castor wheel (offset/centered) and omnidirectional/ball wheel. Fixed wheels give simple motion, steerable wheels allow variable heading, castors balance stability, and omni-wheels enable holonomic motion.
**Past KTU question:** List and explain the features of four basic wheel types used for an application.

## Dynamic characteristics of mobile robots
Dynamics covers mass and inertia, forces/torques and friction, wheel slip, actuator limits, acceleration and braking, stability (centre of gravity, tipping), and the resulting differential equations of motion used to predict trajectories and design controllers.
**Past KTU question:** Briefly describe the Dynamic characteristics of Mobile robot.

## Quick self-check
1. Which robot is holonomic: differential drive or omni-drive? - Omni-drive.
2. Define manoeuvrability. - The ability to move adroitly in the workspace, combining mobility and steerability degrees of freedom.
3. Why does a differential drive have zero turning radius? - Driving the wheels in opposite directions spins the robot about its centre.
