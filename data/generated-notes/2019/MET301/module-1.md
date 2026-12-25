# MECHANICS OF MACHINERY (MET301) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module establishes the language of kinematics: links, pairs, chains, mechanisms and machines, and the mobility criteria that decide whether a mechanism can move. It then studies common linkages through their inversions, straight-line motion mechanisms and the steering gears used in vehicles.

## Basic Concepts of Kinematics and Dynamics

- **Kinematics** studies motion without considering forces; **dynamics** includes forces and inertia.
- A **mechanism** is a system of connected rigid links producing constrained motion; a **machine** is a mechanism that transmits power and does useful work.
- **Planar mechanisms** have all points moving in parallel planes; **spatial mechanisms** move in three dimensions.
- **Kinematic pair (joint):** a connection between two links allowing constrained relative motion - *lower pairs* have surface contact (revolute, prismatic, screw, cylindrical, spherical, planar) and *higher pairs* have point or line contact (cam-follower, gear teeth).
- A **kinematic chain** is an assembly of links with relative motion; a **mechanism** is a kinematic chain with one link fixed; an **inversion** is a different fixed link of the same chain.

## Mobility Analysis

**Kutzbach criterion** for planar mechanisms:

n = 3(L - 1) - 2j - h

where L = number of links, j = number of lower pairs, h = number of higher pairs. **Grübler's criterion** is the same formula restricted to lower pairs only: n = 3(L - 1) - 2j.

*Example:* for a four-bar chain, L = 4, j = 4, so n = 3(4-1) - 2(4) = 1 degree of freedom.

**Grashof's criterion:** a four-bar has at least one fully rotating link if s + l ≤ p + q, where s and l are the shortest and longest links and p, q are the other two. If the shortest link is fixed it becomes a double crank; if adjacent to the fixed link, a crank-rocker; if opposite, a double rocker.

**Exam tip:** Count the fixed link as one link and count a ternary link once - most errors in DOF come from miscounting links or joints.

## Common Linkages and Inversions

- **Four-bar chain:** inversions include the crank-rocker, double-rocker, drag-link (double crank), beam engine, coupling rod of a locomotive and Watt's indicator mechanism.
- **Slider-crank chain:** inversions include the reciprocating engine, the crank-and-slotted-lever (quick return), Whitworth quick return and the oscillating cylinder.
- **Double slider crank chain:** inversions include the elliptical trammel, Scotch yoke and Oldham coupling.

## Straight-Line Motion Mechanisms

- **Exact:** Peaucellier mechanism (two equal long links plus a rhomboid cell of four equal links; one point traces a true straight line), and Hart's mechanism (a symmetrical five-bar linkage with selected proportions).
- **Approximate:** Watt's mechanism (crossed or uncrossed four-bar arrangement whose point traces an approximate straight line over a short range), historically used in indicator mechanisms.

## Steering Gears

- **Davis steering gear:** an exact (accurate) mechanism with sliding pairs and a trapezoidal linkage; it suffers more wear because of the sliding joints.
- **Ackermann steering gear:** an approximate four-bar linkage with only turning pairs; the inner wheel turns through a larger angle than the outer wheel so that all wheels roll about a common instantaneous centre on the rear-axle extension.

**Exam tip:** For the comparison question, remember Davis = exact but sliding pairs; Ackermann = approximate but practically used because it has only turning pairs.

## Quick self-check

1. Find the degrees of freedom of a four-bar mechanism. - n = 3(4-1) - 2(4) = 1.
2. State Grashof's criterion. - s + l ≤ p + q for a four-bar to have at least one fully rotating link.
3. Why is Ackermann steering preferred over Davis steering? - It uses only turning pairs, so it wears less, though it is approximate.
