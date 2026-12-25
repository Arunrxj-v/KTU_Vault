# MECHANICS OF MACHINERY (PBMET404) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Once a mechanism's structure is known, the next step is to find the velocities and accelerations of its links. This module does that by two methods for velocity - relative-velocity polygons and instantaneous centres - and then extends the analysis to acceleration, including the Coriolis component that appears when a slider moves along a rotating link.

## Relative velocity method
Definition: for two points A and B on a rigid link, v_B = v_A + v_BA, where v_BA is perpendicular to AB and equals ω × AB.
- Draw a velocity polygon to scale: from the pole o plot v_A, then from its tip draw a line perpendicular to AB.
- Velocity image theorem: the polygon of the velocities of points on one link is similar to the link and rotated by 90°.
- Slider-crank example: from the crank-pin velocity tip draw perpendicular to the connecting rod; its intersection with the line of stroke through the pole fixes the slider velocity.

**Exam tip:** Work link by link and mark the images; with up to six links the polygon grows but the procedure is unchanged.

## Instantaneous centres and Kennedy's theorem
Definition: an instantaneous centre (I-centre) is the point about which a link momentarily rotates, so its velocity there is zero.
- For n links there are n(n - 1)/2 I-centres; six links give 15.
- Kennedy's theorem: for three bodies in relative motion, their three I-centres are collinear.
- Angular velocity ratio: ω3/ω2 = (I12 I23)/(I13 I23).
- Indirect centres are located by applying Kennedy's theorem to two sets of links sharing that centre, typically with perpendiculars from known centres.
- Example: the centres between fixed and moving links at the joints are direct; the rest are found by this line-of-centres construction.

**Exam tip:** Velocity of a point = ω × (distance to its I-centre); quick-return and similar mechanisms are fastest by this method.

## Acceleration analysis: relative acceleration
Definition: a_B = a_A + a_BA, with a_BA = a_BA^n + a_BA^t.
- Normal component a^n = ω²·AB = v²/AB, directed from B toward A.
- Tangential component a^t = α·AB, perpendicular to AB.
- Draw the acceleration polygon like the velocity polygon, using the acceleration image theorem for intermediate points.
- Slider-crank: the slider acceleration is found by closing the polygon along the line of stroke.

**Exam tip:** Draw normal components parallel to the link and tangential ones perpendicular to it; consistent directions avoid sign errors.

## Coriolis acceleration
Definition: when a body slides along a rotating link, the absolute acceleration includes a_c = 2ωv, with ω the link's angular velocity and v the sliding velocity.
- Direction: rotate the sliding velocity through 90° in the sense of ω.
- It appears in the crank-and-slotted-lever and Whitworth quick-return mechanisms, where a slider moves in a rotating slot.
- Full relation for such a slider: centripetal (ω² × radius from pivot) + sliding acceleration along the slot + Coriolis (2ωv).

**Exam tip:** Omitting the Coriolis term is the standard error in quick-return acceleration questions.

## Quick self-check
1. How many instantaneous centres does a six-link mechanism have? - 15, from n(n - 1)/2.
2. State Kennedy's theorem. - The three I-centres of three bodies in relative motion lie on one straight line.
3. Magnitude and direction of the Coriolis acceleration? - 2ωv, directed 90° from the sliding velocity in the sense of ω.
