# Engineering Graphics (BE110) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with sections of solids and development of surfaces: cutting a solid by a section plane inclined to one reference plane, determining the true shape of the section, and unfolding the lateral surface of solids into a flat pattern.

## Sections of Solids
- A solid is cut by a **section plane**; the cut face is shown **hatched** in the view where it appears, and the portion between the observer and the plane is removed (left in, right out convention varies - follow the question).
- **Section plane positions:** perpendicular to HP and parallel to VP (vertical plane), perpendicular to VP and parallel to HP (horizontal plane), inclined to HP or VP but perpendicular to the other.
- The section plane's edge is shown as a chain line with thick ends in the view where it appears as a line; label the cutting plane (e.g. A-A).
- **True shape of section:** draw the section in the auxiliary plane parallel to the section plane, either by projection from the two views or by rotating the section line into the plane of the view (the classic method).
- Points of intersection are found where the cutting plane meets each edge or generator of the solid.

## Sections of Standard Solids
- **Prism/pyramid:** the cutting plane intersects lateral edges; the section is a polygon whose vertices lie on those edges.
- **Cylinder:** the section is an ellipse when the plane cuts all generators obliquely, a rectangle when axial, a circle when perpendicular to the axis.
- **Cone:** the section may be an ellipse, parabola or hyperbola depending on the angle between the plane and the generators (conic sections); a plane parallel to one generator gives a parabola.

## Development of Surfaces
Development is the true-shape unfolding of the surface of a solid onto a plane.
- **Prism:** lateral surface develops into a rectangle of width equal to the perimeter of the base and height equal to the axis length; add the base polygon for the complete development.
- **Pyramid:** each lateral face is a triangle with the true edge lengths; use the true length of slant edges obtained by rotation.
- **Cylinder:** develops into a rectangle $2\pi r \times h$.
- **Cone:** develops into a sector of a circle: radius = slant height $l$, sector angle $\theta = 360°(r/l)$.
- **Truncated solids:** the section boundary is plotted on the development as a curve by transferring the distances along each generator from the base.
- **Methods:** parallel-line method (prisms, cylinders), radial-line method (pyramids, cones), triangulation method (irregular surfaces such as transition pieces).

**Exam tip:** For a truncated cone, divide the plan into equal parts (generators), project each generator to the elevation, measure its true remaining length, then plot it on the developed sector - a standard exam problem.

## Quick self-check
1. What determines the true shape of a section? - A view taken in a plane parallel to the section plane.
2. What is the development of a cone's lateral surface? - A circular sector of radius equal to the slant height, with sector angle $360°\,r/l$.
3. Which section is obtained when a plane parallel to a cone's axis cuts it? - A hyperbola (when the plane cuts both nappes, or one branch on a finite cone).
