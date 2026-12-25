# MECHANICS OF MACHINERY (MET301) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module covers kinematic synthesis - designing linkages to produce a required motion - and cam design. It introduces the synthesis types and the Chebyshev/Freudenstein tools for dimensional synthesis, then treats cam-follower systems, standard follower motions and graphical cam-profile construction.

## Kinematic Synthesis

Synthesis is the reverse of analysis: designing a mechanism to give a required output.

- **Type synthesis:** choosing the kind of mechanism (four-bar, cam, gear, etc.).
- **Number synthesis:** deciding the number of links and joints.
- **Dimensional synthesis:** determining link lengths to satisfy the motion.

Generation tasks:
- **Motion generation:** a coupler link must take prescribed positions and orientations (e.g., a wiper);
- **Path generation:** a point on the coupler must trace a prescribed path (e.g., a robot leg);
- **Function generation:** output displacement must correlate with input displacement (e.g., steering linkage).

**Precision points** are exact positions where the mechanism matches the requirement; between them there is structural error. **Chebyshev spacing** distributes the precision points to minimise the maximum error over a range:

x_i = (x_0 + x_1)/2 - ((x_1 - x_0)/2) · cos((2i - 1)π / (2n))

**Freudenstein's equation** relates four-bar link lengths to the input and output angles for function generation, and can be solved for the link ratios once enough precision points are specified.

**Exam tip:** Be able to give an example for each generation type - function (steering), path (leg), motion (wiper).

## Cams and Followers

A **cam** is a rotating or reciprocating element that gives the follower a specified motion. Follower types: knife-edge, roller and flat-faced; motion may be translating or oscillating, radial or offset. Cams may be disc, cylindrical or translating, and may be groove-closed or spring-loaded.

**Displacement diagrams** plot follower displacement against cam angle: velocity is the slope times ω, and acceleration is related to the curvature times ω².

Standard follower motions:
- **Uniform velocity:** constant slope, theoretically infinite acceleration at the ends - use modified uniform velocity in practice.
- **Simple harmonic motion (SHM):** s = (h/2)(1 - cos(πθ/β)); v_max = (πhω)/(2β); a_max = (π²hω²)/(2β²).
- **Uniform acceleration (parabolic):** s = 2h(θ/β)²; v_max = 2hω/β; a_max = 4hω²/β²; sudden jerk at the transitions.
- **Cycloidal motion:** s = h(θ/β - (1/2π) sin(2πθ/β)); v_max = 2hω/β; a_max = (2πhω²)/β²; smoothest with finite jerk.

## Graphical Cam Profile Synthesis

1. Draw the base circle (radius = minimum cam radius) and the prime circle (base circle + roller radius).
2. Divide the cam angle for each follower motion into equal intervals and draw follower positions.
3. Transfer the displacement for each angular position onto the follower line.
4. For a knife-edge follower, join the points directly to obtain the cam profile.
5. For a roller follower, draw circles of roller radius at each position and draw the envelope (tangent curve) as the cam profile.
6. For an **offset** follower, draw the offset circle and take follower centre lines tangent to it.

**Exam tip:** The pitch curve passes through the roller centres; the cam profile is the envelope of the roller circles - do not confuse the two.

## Quick self-check

1. Differentiate function and path generation. - Function generation links output displacement to input; path generation makes a coupler point trace a required path.
2. Give the Chebyshev spacing formula. - x_i = mean - half-range × cos((2i-1)π/(2n)).
3. Which standard follower motion has finite jerk? - Cycloidal motion.
