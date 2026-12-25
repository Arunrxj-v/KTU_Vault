# INTRODUCTION TO ROBOTICS (RAT301) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers locomotion and mobile robots, differential-drive kinematics, holonomic versus nonholonomic constraints, motion control, industrial applications and robot selection criteria.

## Locomotion and key issues
Locomotion is the way a robot moves through its environment. Key issues: stability, terrain characteristics, contact type, propulsion, energy efficiency and environmental interaction.

- **Legged robots:** discontinuous contact; good on rough terrain, but complex stability and gait control.
- **Wheeled robots:** simple, efficient on flat ground; drive styles include differential, Ackermann (car-like) and omnidirectional.
- **Aerial robots:** flight platforms such as quadrotors - high mobility but limited payload and endurance.

## Mobile robot kinematics - differential drive
A differential drive has two independently driven wheels (radius r, wheelbase L) plus a caster. With wheel angular speeds \(\omega_L\), \(\omega_R\):

\[
v=\frac{r(\omega_R+\omega_L)}{2},\qquad \omega=\frac{r(\omega_R-\omega_L)}{L}
\]

For a desired (v, ω): \(\omega_R=(v+L\omega/2)/r\), \(\omega_L=(v-L\omega/2)/r\).

Pose update: \(\dot x=v\cos\theta\), \(\dot y=v\sin\theta\), \(\dot\theta=\omega\).

For a straight move from \((x_0,y_0)\) to \((x_1,y_1)\): heading \(\theta=\arctan\frac{y_1-y_0}{x_1-x_0}\) and distance \(d=\sqrt{(x_1-x_0)^2+(y_1-y_0)^2}\).

## Mobile robot workspace - DOF, holonomic and nonholonomic
- **Holonomic robot:** the number of controllable degrees of freedom equals the configuration DOF - e.g., an omnidirectional platform can move in x, y and rotate simultaneously.
- **Nonholonomic robot:** velocity constraints are non-integrable - a differential-drive robot can reach any pose but cannot strafe sideways instantly (like a car that cannot move sideways).
- The workspace is the set of poses reachable by the robot.

## Motion control
- **Open-loop control:** commanded wheel speeds without sensing; drifts because of wheel slip and calibration errors.
- **Feedback control:** uses encoders, IMU, GPS or vision to correct position - e.g., go-to-goal with PID on heading and distance.

## Industrial applications
Medical (surgical assistance, rehabilitation), material handling, pick-and-place, welding, painting, inspection and agricultural robots.

## Robot selection
Criteria: number of axes, work volume, capacity (payload) and speed, stroke and reach, repeatability, precision and accuracy, operating environment, and cost.

- **Repeatability:** ability to return to the same position repeatedly.
- **Accuracy:** closeness to the commanded position.

Typically repeatability is better than accuracy.

**Exam tip:** Use the dartboard analogy - repeatable but inaccurate darts cluster off-centre; the distinction is a common exam question.

## Quick self-check
1. Wheel speeds of a differential drive for v=0.2 m/s and ω=0? → Both wheels at 0.2/r.
2. Is a differential-drive robot holonomic? → No, it is nonholonomic.
3. Which is usually better, accuracy or repeatability? → Repeatability.
