# Mechanics Of Solids And Mechanics Of Machines (ME211) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the kinematics of mechanisms: the vocabulary of links, pairs and chains, the inversions of the four-bar and slider-crank, and the graphical and analytical methods used to find velocities and accelerations.

## Terminology and definitions
- **Link:** a rigid body (or a part of one) in a mechanism.
- **Kinematic pair:** a connection between two links that allows relative motion - lower pairs (sliding, turning, screw, e.g. pin joint) and higher pairs (cam-follower, gear teeth, point/line contact).
- **Kinematic chain:** an assembly of links and pairs that produces constrained motion; a **mechanism** is a chain with one fixed link; a **machine** uses the mechanism to transmit force and do work.
- **Degrees of freedom** (Kutzbach/Gruebler criterion for plane mechanisms): \(F = 3(L-1) - 2J_1 - J_2\), where \(L\) is the number of links, \(J_1\) lower pairs and \(J_2\) higher pairs.

**Exam tip:** count carefully - a link with several joints still counts once, and a roller follower is a higher pair.

## Inversions of the four-bar and slider-crank
An **inversion** fixes a different link of the same chain, producing a fundamentally different mechanism.

Four-bar inversions:
- Fix the shortest link: **double crank** (both adjacent links rotate fully).
- Fix a link adjacent to the shortest: **crank-rocker**.
- Fix the link opposite the shortest: **double rocker**.

Slider-crank inversions:
- Fix the frame: **engine/compressor** (crank rotates, slider reciprocates).
- Fix the crank: **oscillating cylinder** engine.
- Fix the connecting rod: **Whitworth quick-return** mechanism.

The **Grashof condition** \(s + l \le p + q\) (shortest plus longest no more than the other two) predicts the presence of a full crank.

## Velocity analysis
**Definition:** velocity of a point on a link is \(v = \omega r\), perpendicular to the link for rotation, and along the link for translation.

- **Instantaneous centre method:** locate the instantaneous centre of relative rotation for each pair of links; velocities are proportional to distance from the centre.
- **Relative velocity polygon:** draw vectors \(v_B = v_A + v_{B/A}\), closing the polygon. Use a scale and measure magnitudes.
- **Acceleration polygon:** includes the centripetal term \(\omega^2 r\) directed toward the centre and the tangential term \(\alpha r\) perpendicular to it.

**Coriolis acceleration** \(2\omega v\) appears when a point slides along a rotating link.

## Analytical and computer methods
Analytical kinematics writes the loop-closure equations. For a slider-crank with crank radius \(r\), connecting rod \(l\), crank angle \(\theta\):

\[
x = r\cos\theta + \sqrt{l^2 - r^2\sin^2\theta}
\]

Differentiating gives velocity and acceleration of the slider. Computer software (e.g. multi-body dynamics packages or simple scripts) solves these equations numerically for many positions, allowing motion synthesis and optimisation.

## Quick self-check
1. *State the Kutzbach criterion.* \(F = 3(L-1) - 2J_1 - J_2\) for plane mechanisms.
2. *Name the three four-bar inversions.* Double crank, crank-rocker and double rocker.
3. *What is Coriolis acceleration?* \(2\omega v\), arising when a point slides along a rotating link.
