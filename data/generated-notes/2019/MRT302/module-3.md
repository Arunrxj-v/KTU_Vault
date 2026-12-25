# Robotics and Automation (MRT302) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers robotic vision and the kinematic description of mobile robots. It presents the vision pipeline, coordinate transformations, and the mobility analysis of wheeled robots including holonomic and nonholonomic configurations.

## Robotic vision pipeline
Machine vision gives a robot information about its environment through a sequence of stages.
- Sensing: acquire an image with a camera and lighting.
- Pre-processing: noise removal, filtering, contrast enhancement.
- Segmentation: group pixels into regions or objects.
- Description: compute features (edges, corners, area, centroid).
- Recognition and interpretation: classify objects and decide what they mean for the task.
**Exam tip:** Remember the order: sensing → pre-processing → segmentation → description → recognition → interpretation.

## Feature extraction and camera interfacing
Features reduce an image to compact, useful measurements.
- Edge detection (Sobel, Canny), corner detection, blob analysis, and texture measures.
- Shape descriptors: area, perimeter, circularity, moments.
- Interfacing: frame grabber or direct camera link, pixel clock and synchronization signals, buffering into memory.
- Real-time constraints demand efficient algorithms and often hardware acceleration.
**Exam tip:** Explain why features are used: they reduce data and are more robust than raw pixels.

## Representation of transformations
Robot poses are described by homogeneous transformations.
- Pure translation: `T = [[I, t],[0, 1]]`, where `t` is the displacement vector.
- Pure rotation about an axis: a rotation matrix `R` embedded in a `4×4` homogeneous matrix.
- Combined transformation: `T = [[R, t],[0, 1]]`; composition corresponds to matrix multiplication.
- Transformations relative to a rotating frame are composed in the order of the frames, not simply added.
**Exam tip:** Matrix order matters: `T_AB T_BC = T_AC`, but `T_AB T_BC ≠ T_BC T_AB` in general.

## Differential-drive wheeled mobile robot
A differential drive has two independently driven wheels on a common axis plus castors.
- Linear velocity `v = (v_r + v_l)/2`; angular velocity `ω = (v_r - v_l)/L`, where `L` is the wheel separation.
- The instantaneous centre of rotation lies on the wheel axis; straight motion when wheels turn equally.
- A differential drive cannot move sideways: it is nonholonomic.
- Odometry integrates wheel encoder motion but accumulates error.
**Exam tip:** Derive `v` and `ω` from the two wheel speeds; numericals are common.

## Degree of mobility and wheel configurations
Mobility analysis determines how a wheeled robot can move.
- Degree of mobility is the number of independently controllable velocity components.
- Wheel types: fixed, steerable, castor, and Swedish (omnidirectional) wheels.
- A standard differential drive has mobility two (forward and rotation) but one steering constraint.
- Different wheel configurations trade mechanical simplicity for manoeuvrability.
**Exam tip:** Count controllable velocities and constraints separately; "degree of mobility" is not the same as "degrees of freedom".

## Holonomic and nonholonomic robots
Holonomic robots can move in any direction independently of orientation; nonholonomic robots cannot.
- A differential-drive robot is nonholonomic: it cannot translate sideways without rotating.
- Omnidirectional platforms with Swedish wheels are holonomic: independent translation and rotation.
- Nonholonomic constraints are non-integrable velocity constraints; they reduce the reachable configurations but do not eliminate them.
- Path planning differs: nonholonomic planners must respect the constraints.
**Exam tip:** The defining test is whether the robot can move in an arbitrary direction from a given configuration without changing its orientation.

## Omnidirectional wheeled mobile robots
Omnidirectional robots use specialized wheels to move in any direction.
- Swedish (Mecanum or omni) wheels have rollers at an angle; each wheel contributes a velocity vector.
- Three or four wheels in a symmetric layout give full planar mobility.
- Wheel speeds are obtained from the inverse kinematics of the desired `(vx, vy, ω)`.
- Advantages: tight spaces and precise docking; disadvantages: lower efficiency and sensitivity to floor quality.
**Exam tip:** For a four-wheel Mecanum robot, wheel speed combines `vx`, `vy` and `ω`; remember the signs alternate diagonally.

## Quick self-check
1. What is the order of the vision pipeline? Answer: Sensing, pre-processing, segmentation, description, recognition, interpretation.
2. What is the linear velocity of a differential drive? Answer: `v = (v_r + v_l)/2`.
3. Is a differential-drive robot holonomic? Answer: No, it is nonholonomic because it cannot move sideways.
