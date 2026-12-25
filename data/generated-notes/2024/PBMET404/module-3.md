# MECHANICS OF MACHINERY (PBMET404) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module has two halves. The first is kinematic synthesis: deciding the type and number of links and then the dimensions that make a planar mechanism produce a required motion, path or function. The second is cam design: choosing cam and follower type, describing follower motion with displacement diagrams, and constructing the cam profile graphically.

## Type, number and dimensional synthesis
Definition: synthesis is the inverse of analysis - designing a mechanism that gives a specified output.
- Type synthesis: choose the mechanism family (four-bar, cam, slider-crank). Number synthesis: choose how many links and joints for the required DOF. Dimensional synthesis: find the link lengths and angles.
- Methods: graphical (pole and centre-point), analytical (Freudenstein's equation) or optimisation.
- The specification is motion, path or function generation.

## Motion, path and function generation; precision points
- Motion (rigid-body guidance) generation: the coupler must take prescribed positions and orientations.
- Path generation: a coupler point must follow a prescribed curve, with or without specified timing.
- Function generation: the output angle must be a prescribed function y = f(x) of the input angle.
- Precision points are the positions where the synthesis is exact; the error between them is the structural error, and Chebychev spacing minimises its maximum.

## Chebychev spacing and Freudenstein's equation
Chebychev spacing for n precision points between x0 and x(n+1):
x_i = (x0 + x(n+1))/2 - ((x(n+1) - x0)/2) cos[(2i - 1)π/(2n)], i = 1...n.
Freudenstein's equation for a four-bar (crank a, coupler b, rocker c, frame d, input θ2, output θ4):
K1 cos θ2 - K2 cos θ4 + K3 = cos(θ2 - θ4), with K1 = d/a, K2 = d/c, K3 = (a² - b² + c² + d²)/(2ac).
- Three precision pairs give three linear equations in K1, K2, K3; solve them, choose a scale, then recover the link lengths.

**Exam tip:** Exactly three precision points are satisfied by this method; more points need error minimisation.

## Cams: types of cam and followers
Definition: a cam is a rotating or oscillating element whose contour drives a follower through a prescribed motion.
- Cams: wedge, radial (disc), spiral, cylindrical (drum), globoidal, conjugate.
- Followers: knife-edge, roller, flat-faced, mushroom (spherical); reciprocating or oscillating; radial or offset.
- Follower return: gravity, spring, or positive drive (grooved or conjugate cam).

## Displacement diagrams and follower motion laws
The displacement diagram plots lift s against cam angle θ for a rise h over angle β.
- Uniform velocity: s = hθ/β, v = hω/β, a = 0 between the ends but infinite at the ends (infinite jerk), so it needs modification.
- SHM: s = (h/2)(1 - cos(πθ/β)); v = (πhω/2β) sin(πθ/β); a = (π²hω²/2β²) cos(πθ/β); v_max = πhω/2β, a_max = π²hω²/2β².
- Uniform acceleration (parabolic): first half s = 2h(θ/β)², v = 4hωθ/β², a = 4hω²/β²; the second half mirrors it; v_max = 2hω/β at mid-lift.
- Cycloidal: s = h[θ/β - (1/2π) sin(2πθ/β)]; v = (hω/β)[1 - cos(2πθ/β)]; a = (2πhω²/β²) sin(2πθ/β); a_max = 2πhω²/β².

**Exam tip:** In order of smoothness: uniform velocity (infinite jerk), SHM (acceleration jumps), uniform acceleration (finite jerk jumps), cycloidal (smoothest).

## Graphical cam profile synthesis
Steps for a knife-edge follower:
1. Draw the base circle of radius r.
2. Divide the cam angle into equal parts and lay off the follower displacement for each division along radial lines.
3. Mark the follower positions 1', 2', ... and join them smoothly to obtain the profile.
- Roller follower: first draw the pitch curve through the roller centres, then draw roller circles and take the inner envelope as the actual profile.
- Offset follower: draw the offset circle and take the displacement lines tangent to it; the offset changes the pressure angle and side thrust.

## Quick self-check
1. What are precision points? - Positions where the synthesised mechanism exactly satisfies the specification.
2. Maximum acceleration in SHM follower motion? - a_max = π²hω²/(2β²).
3. Why is the cycloidal law preferred at high speed? - It avoids acceleration jumps and hence large jerk at the ends of the stroke.
