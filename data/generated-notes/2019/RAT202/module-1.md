# Kinematics And Dynamics Of Mechanisms (RAT202) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces the language of mechanism analysis: links, pairs, chains, and degrees of freedom. These concepts are needed before velocity, acceleration, and force analysis can be attempted.

## Kinematic pairs
A kinematic pair is a connection between two links that constrains their relative motion. Pairs are classified by the contact geometry and by the motion permitted.

- Lower pair: surface contact (e.g. revolute or prismatic joint); higher pair: point or line contact (e.g. cam-follower, gear teeth).
- Lower pairs transmit larger loads through a full area, while higher pairs wear faster but allow more complex motion.
- Other classifications: closed vs open, sliding vs rolling, and fluctuating vs successfully constrained.
- Degrees of freedom of a pair: f = 6 - number of constraints for spatial, or f = 3 - constraints for planar.

**Past KTU question:** Differentiate between lower and higher pair with examples.

**Exam tip:** A revolute joint (pin) is a lower pair with one relative rotation; a cam with a roller follower is a higher pair.

## Links, chains and mobility
A link is a rigid body in a mechanism; a kinematic chain is an assembly of links joined by pairs; a mechanism is a chain with one link fixed.

- Kutzbach (Gruebler) criterion for planar mechanisms: M = 3(N - 1) - 2L - H, where N is the number of links, L the number of lower pairs, and H the number of higher pairs.
- M is the mobility (degrees of freedom). M = 1 for a four-bar or slider-crank mechanism.
- Special cases: redundant constraints can make the criterion under-report mobility; over-closed mechanisms need careful counting.

**Past KTU question:** Use Kutzbach's criterion to determine the mobility of planar mechanisms; find the degrees of freedom of the following.

**Exam tip:** Example - a four-bar with N = 4, L = 4, H = 0 gives M = 3(3) - 8 = 1.

## Inversions of mechanisms
Inversion means fixing different links of the same chain in turn, producing different mechanisms with the same links and pairs.

- Slider-crank inversions: (i) crank fixed - oscillation of the slider-crank, (ii) connecting rod fixed - quick-return behaviour, (iii) slider fixed - crank-and-slotted-lever, (iv) another form gives the Whitworth quick-return.
- The inversions are used in engines, compressors, and pumping equipment.
- Four-bar inversions include crank-rocker, double-crank, and double-rocker.

**Past KTU question:** What is meant by inversion of a mechanism? List the inversions of a single slider-crank chain.

**Exam tip:** Inversion changes which link is the frame, not the geometry of the chain.

## Cam followers
A cam converts rotary motion into a prescribed follower motion. Followers are classified by shape and motion.

- Knife-edge follower: simplest, maximum wear, used for light loads.
- Roller follower: a roller at the end reduces friction and wear; most common in practice.
- Flat-faced (mushroom) follower: good for high speeds and large cams; side thrust is low.
- Spherical and offset followers: tolerate misalignment and modify the pressure angle.
- Motion types: reciprocating, oscillating, and translating with offset.

**Past KTU question:** Draw different types of followers.

**Exam tip:** The roller follower is the usual choice for industrial cams because rolling contact minimises wear.

## Grashof's condition
For a four-bar chain with link lengths s, l, p, q (shortest, longest, and the two others), the chain is a crank-rocker or double-crank family when s + l ≤ p + q.

- If the shortest link is the fixed link: double crank.
- If the shortest link is adjacent to the fixed link: crank-rocker.
- If the shortest link is the coupler: double rocker.

**Exam tip:** Equality gives a change-point mechanism - a special case where the mechanism can fold.

## Quick self-check
1. How many degrees of freedom does a revolute pair allow in a planar mechanism? - One.
2. State the Kutzbach equation for planar mechanisms. - M = 3(N - 1) - 2L - H.
3. What is an inversion? - Fixing a different link of the same kinematic chain to obtain a new mechanism.
