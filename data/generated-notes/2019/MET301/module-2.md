# MECHANICS OF MACHINERY (MET301) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module develops the two classical methods of mechanism analysis: velocity analysis by relative motion and by instantaneous centres, followed by acceleration analysis including the Coriolis component. The methods are applied to planar mechanisms with up to six links and to quick-return mechanisms.

## Velocity Analysis by Relative Motion

- The velocity of a point on a rotating link is v = ω × r, perpendicular to the link.
- Relative velocity: **v_B = v_A + v_BA**, where v_BA is perpendicular to the connecting link AB.
- Procedure: draw the velocity polygon to scale, starting from a fixed point; plot known vectors; draw direction lines for the unknown components; their intersection closes the polygon (vector equation solved graphically).
- The **velocity image**: the triangle of velocities of points on a rigid link is similar to the link's shape, which lets the velocity of any point on the link be found.

**Exam tip:** Always mark the direction of each velocity vector before drawing the polygon - a wrong perpendicular gives a wrong answer regardless of scale.

## Instantaneous Centre Method

An **instantaneous centre (I-centre)** is the point about which a body appears to rotate at a given instant (the point of zero velocity relative to another body).

- Number of I-centres for n links: **n(n - 1)/2**.
- **Kennedy's theorem:** for three bodies moving relative to one another, their three I-centres lie on a straight line.
- Procedure: locate primary centres (pairs directly connected by a joint) and then secondary centres using Kennedy's theorem; the velocity of any point is v = ω × (distance from the relevant I-centre).

*Example:* in a slider-crank mechanism the I-centre of the piston relative to the frame lies on the line of stroke, perpendicular to it through the crank's I-centre - giving piston velocity from the crank angular velocity.

**Exam tip:** I-centre method gives velocities quickly, but it cannot give accelerations - switch to relative acceleration for those.

## Acceleration Analysis

- Acceleration of a point on a link: **a_B = a_A + a_BA(radial) + a_BA(tangential)**.
- Radial (centripetal) component = ω²r or v²/r, directed towards the centre of rotation; tangential component is perpendicular to the link.
- Solve with an acceleration polygon, exactly as for velocities.
- **Coriolis acceleration** appears when a slider moves along a rotating link: **a_c = 2ωv**, where ω is the angular velocity of the link and v is the relative sliding velocity. Its direction is the relative velocity rotated by 90° in the direction of ω.

Coriolis effects are essential in the **crank and slotted lever** quick-return mechanism (the slider slides along the oscillating slotted lever) and in the **Whitworth quick return** mechanism (the slider slides in a rotating slotted lever).

**Exam tip:** Omit Coriolis only when either the sliding velocity or the link angular velocity is zero; forgetting it is the most common acceleration-analysis error.

## Quick self-check

1. How many I-centres exist for a six-link mechanism? - n(n-1)/2 = 6×5/2 = 15.
2. State Kennedy's theorem. - The three I-centres of any three bodies in relative motion are collinear.
3. When does Coriolis acceleration occur? - When a slider slides along a rotating link; a_c = 2ωv.
