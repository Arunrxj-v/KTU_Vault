# SURVEYING & GEOMATICS (PBCET304) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
Module 2 deals with terrain representation and measurement: contour maps, area and volume computation, the mass diagram for earthwork, and triangulation as horizontal control.
## Contouring: characteristics
A **contour** joins points of equal elevation.
- Close spacing indicates a steep slope; wide spacing a gentle slope.
- Uniform spacing means a plane surface; a V points upstream in a valley and downstream on a ridge.
- Contours never cross except at an overhanging cliff; a closed contour with hachures inside is a depression.
## Contouring: methods
- **Direct method:** points on each contour are located by levelling and plotted; accurate but slow.
- **Indirect method:** the area is surveyed (grid, cross sections or tacheometry) and contours interpolated between spot levels; faster and common.
## Contouring: uses
- Choosing sites and alignments with suitable gradients.
- Volume and reservoir-capacity computation.
- Drainage, irrigation and route selection; reading landforms from maps.
## Area by offsets to a base line
With a base line chained along the boundary and perpendicular offsets at equal interval h:
- **Mid-ordinate rule:** A = h × (sum of mid-ordinates).
- **Trapezoidal rule:** A = h[(O1 + On)/2 + O2 + O3 + ... + O(n−1)].
- **Simpson's rule:** A = h/3[(O1 + On) + 4(sum of even ordinates) + 2(sum of odd ordinates)].
**Exam tip:** Simpson's rule needs an even number of divisions; with odd divisions, treat the last strip separately.
## Area by dividing into triangles
Split the figure into triangles whose vertices are survey stations.
- Each triangle by Heron's formula: A = √[s(s−a)(s−b)(s−c)], s = (a+b+c)/2.
- Add the areas; the shoelace formula A = ½Σ(Xi·Yi+1 − Xi+1·Yi) is an alternative.
**Exam tip:** A quadrilateral is usually split along one diagonal into two triangles.
## Volume of level section: trapezoidal and prismoidal formulae
For a level section of formation width b, side slope s:1 and central depth d: A = bd + sd².
- **Trapezoidal formula:** V = h[(A1 + An)/2 + A2 + ... + A(n−1)] for equal spacing h.
- **Prismoidal formula:** V = h/3[(A1 + An) + 4(A2 + A4 + ...) + 2(A3 + A5 + ...)].
The prismoidal formula is exact for prismoids; the trapezoidal one is approximate.
## Mass diagram: construction, characteristics and uses
A **mass diagram** plots cumulative volume against distance along an alignment.
- **Construction:** compute cross-section areas and volumes between stations, then plot cumulative sums against chainage.
- **Characteristics:** rising ordinates mean surplus cut, falling ones mean fill; the maximum ordinate ends free haul; zero crossings are balance points; area under the curve represents haul.
- **Uses:** economical distribution of spoil, balancing cut and fill, locating borrow pits and spoil banks, and finding average haul.
## Triangulation figures and stations
**Triangulation** builds a network of well-shaped triangles on one precisely measured base line with accurate angles.
- Figures: single chain, braced quadrilateral, central-point quadrilateral, double chain and polygon.
- Keep angles between 30° and 120° for well-conditioned triangles.
- **Triangulation stations** are stable, monumented, intervisible points whose coordinates are computed.
## Intervisibility of stations
Two stations are intervisible if the line of sight clears the ground and obstructions.
- Raise the instrument or signal with a tower or beacon if needed.
- Check by comparing the elevation of the line of sight with the ground profile, allowing for curvature and refraction (refraction ≈ 1/7 of curvature).
## Satellite stations and reduction to centre
- A **satellite (eccentric) station** is occupied when the main station cannot be.
- **Reduction to centre** transfers observed angles to the main station using the eccentric distance and the angles to adjacent stations; corrections are small and of opposite sign at the two ends.
**Exam tip:** Know why reduction to centre is applied and what "eccentric station" means.
## Quick self-check
1. What do very closely spaced contours indicate? - A steep slope.
2. Which volume formula is exact for prismoids? - The prismoidal formula.
3. What does a rising mass-diagram ordinate represent? - Accumulated surplus of cut over fill.
