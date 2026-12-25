# Introduction to Robotics (MRT301) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats mobile robots: locomotion and its key issues, legged, wheeled and aerial robots, differential-drive kinematics, holonomic and nonholonomic constraints, motion control, industrial applications and robot selection.

## Locomotion and key issues
Locomotion is the ability to move from place to place. Key issues are stability (static or dynamic), ground contact and traction, terrain adaptability, energy efficiency, payload, actuation, sensing and control. Different mechanisms trade these off: wheels are efficient on smooth ground, legs handle rough terrain and stairs, and rotors enable flight.

## Legged, wheeled and aerial mobile robots
Legged robots use walking gaits - statically stable when the centre of gravity projects inside the support polygon at all times, dynamically stable when it does not (running, hopping). Wheeled robots use differential drive, car-like (Ackermann) steering, synchro drive or omnidirectional/mecanum wheels. Aerial robots include quadrotors (four rotors, vertical take-off and hover) and fixed-wing aircraft (efficient cruise, no hover). Each has a workspace and terrain niche.

## Mobile robot kinematics - differential drive
A differential-drive robot has two independently driven wheels on a common axis plus castors. With wheel radius r, wheel angular speeds ωr (right) and ωl (left) and wheel separation L:
- Linear velocity v = r(ωr + ωl)/2
- Angular velocity ω = r(ωr − ωl)/L
- Turning radius R = v/ω = (L/2)(ωr + ωl)/(ωr − ωl)

The instantaneous centre of curvature (ICC) lies on the wheel axis. With the robot pose (x, y, θ), straight motion gives ẋ = v cos θ, ẏ = v sin θ, θ̇ = 0; pure rotation gives θ̇ = ω with v = 0.

## Workspace, degrees of freedom and holonomy
The workspace is the set of reachable poses. A differential-drive robot has 3 pose coordinates (x, y, θ) but only 2 controllable inputs (v, ω) - it can reach any pose but cannot move sideways instantaneously. A holonomic robot (omnidirectional wheels) can move in any direction independently; a nonholonomic robot is constrained by its rolling wheels (no lateral slip), so its velocity directions are restricted even though its configuration space is full. Degrees of freedom of the mobile base: 2 for planar position plus 1 for orientation.

## Motion control
Open-loop control commands wheel velocities for a computed path (dead reckoning), but errors accumulate from wheel slip and calibration. Feedback control uses odometry (encoders), IMU, LiDAR, sonar or cameras to correct the pose, often by a PID loop on heading and position, or by path-following controllers (pure pursuit, vector field). Localisation methods include Kalman filters and SLAM.

## Industrial applications and robot selection
Applications include medical robotics (surgical assistants, rehabilitation), material handling (AGVs, AMRs), pick-and-place, welding, painting and assembly. Robot selection criteria are: number of axes (DOF), work volume or envelope, payload capacity, speed, stroke and reach, repeatability (spread of repeated returns to a point), precision and accuracy, and operating environment (temperature, dust, cleanroom, hazardous). Repeatability and accuracy are often confused: accuracy is closeness to the commanded pose, repeatability is consistency of returning to the same pose.

## Quick self-check
1. Give the differential-drive velocity equations. - v = r(ωr + ωl)/2 and ω = r(ωr − ωl)/L.
2. Why is a differential-drive robot nonholonomic? - It cannot move sideways instantly (no lateral velocity) even though it can reach any pose.
3. What is the difference between repeatability and accuracy? - Repeatability is returning consistently to the same pose; accuracy is reaching the commanded pose.
