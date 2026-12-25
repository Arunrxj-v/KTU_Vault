# Kinematics And Dynamics Of Mechanisms (RAT202) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module develops velocity and acceleration analysis of planar mechanisms, using graphical and analytical methods. Loop-closure equations and the special acceleration terms are the core tools.

## Loop closure equations
A closed kinematic chain can be described by vector loop equations that must sum to zero.

- For a four-bar with vectors r1 (frame), r2, r3, r4: r2 + r3 = r1 + r4 (taking directions consistently).
- Differentiating once gives velocity relations, twice gives acceleration relations.
- Writing each vector as r e^(jθ) and separating real and imaginary parts yields two scalar equations for the unknowns.
- The method applies to four-bar, slider-crank, and general linkages.

**Past KTU question:** Explain the loop-closure equation with an example; illustrate the loop-closure equation for a four-bar and slider-crank mechanism.

**Exam tip:** For a slider-crank, replace the slider vector by a fixed direction plus a variable length, so the unknowns are the crank angle and slider position.

## Velocity analysis
Velocity of a point on a rotating link is v = ω × r, magnitude ωr, perpendicular to the link.

- Graphical method: draw the velocity vector polygon from the instantaneous centre or from the relative velocity equation v_B = v_A + v_B/A.
- Instantaneous centre method: at the instant, each link rotates about a centre determined by the intersection of perpendiculars.
- Analytical method: differentiate the loop-closure equation.
- Forward velocity analysis finds the output velocity from the input motion; inverse velocity analysis finds the input needed for a prescribed output (useful in control and trajectory planning).

**Past KTU question:** What is the difference between forward velocity analysis and inverse velocity analysis? How do velocity images help in analysing complex linkages?

**Exam tip:** The velocity image of a link is similar to the link itself, rotated 90°, with a scale factor - this makes complex linkage analysis fast.

## Acceleration analysis
Acceleration has two components for a rotating link: tangential (αr) and centripetal/normal (ω²r), directed toward the centre of rotation.

- Relative acceleration: a_B = a_A + a_B/A, where a_B/A has normal ω²·AB and tangential α·AB components.
- Coriolis acceleration appears when a point slides along a rotating link: a_c = 2 ω × v_rel, magnitude 2ωv, perpendicular to the sliding direction.
- Coriolis occurs in mechanisms with a sliding pair on a rotating link, such as quick-return and oscillating-cylinder mechanisms.
- Graphical acceleration polygon and analytical differentiation give the same result.

**Past KTU question:** What is a centripetal and tangential component of acceleration? What is the Coriolis component of acceleration, and in which situation does it occur?

**Exam tip:** Do not forget the Coriolis term whenever a slider moves along a rotating link - it is the most common exam error.

## Worked velocity example
Slider-crank: crank OA = 150 mm, connecting rod AB = 600 mm, crank speed 300 rpm clockwise. ω = 2πN/60 = 31.4 rad/s. At crank angle 45° from IDC, the velocity of the crank pin A is ω·OA = 4.71 m/s. Using v_B = v_A + v_B/A with the slider constrained horizontally, the velocity polygon gives the slider velocity and the angular velocity of AB. The acceleration polygon adds the normal components ω²·OA and ω²_AB·AB plus the tangential unknowns.

**Exam tip:** Keep a consistent scale and direction convention; label the polygon clearly.

## Quick self-check
1. What are the two components of the acceleration of a point on a rotating link? - Normal (centripetal, ω²r) and tangential (αr).
2. When does Coriolis acceleration occur? - When a point slides along a link that is itself rotating.
3. What does a velocity image of a link look like? - A similar figure rotated by 90° and scaled by ω.
