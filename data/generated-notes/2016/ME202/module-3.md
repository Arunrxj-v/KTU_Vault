# Advanced Mechanics of Solids (ME202) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Axisymmetric problems - thin and thick pressurised cylinders and rotating disks - come first because they depend only on r. The module then turns to unsymmetrical bending, the shear centre and Winkler-Bach theory for curved beams.

## Thin cylinders under internal pressure
A cylinder is thin-walled when t ≪ r (r/t ≥ 10), so the radial stress is negligible.
- Hoop stress: σθ = pr/t (circumferential, the dominant stress).
- Longitudinal stress: σz = pr/(2t) for closed ends.
- Maximum shear stress: τmax = pr/(2t) in the wall plane.
**Exam tip:** Remember σθ = 2σz - a typical 1-mark check.

## Thick cylinders pressurised inside and outside
When r/t < 10 the radial stress cannot be ignored and the Lamé equations apply.
- Internal pressure: both stresses are tensile, with σθ,max = p(b² + a²)/(b² - a²) at the bore.
- External pressure: both σr and σθ are compressive, with maximum magnitude at the bore.
- Shrink-fitted compound cylinders use an initial interference to even out the hoop stress across the wall.
**Exam tip:** As the wall becomes infinitely thick, the bore hoop stress tends to p, not zero.

## Rotating disks
For a solid disk the centrifugal body force ρω²r enters the radial equilibrium:
- d/dr(r σr) - σθ + ρ ω² r² = 0.
- Combining with compatibility and Hooke's law gives, for a solid disk of radius a:
  σr = (3 + ν)/8 · ρ ω² (a² - r²)
  σθ = (3 + ν)/8 · ρ ω² (a² - (1 + 3ν)/(3 + ν) · r²)
- At the centre σr = σθ = (3 + ν) ρ ω² a²/8; a disk with a central hole has a higher peak at the hole.
**Exam tip:** The disk solution is Lamé's general solution plus a particular integral for the ρω²r² term.

## Unsymmetrical bending of beams with two axes of symmetry
The load is not in a principal plane, so both M_y and M_z act.
- σx = M_y z/I_y - M_z y/I_z (signs depend on the chosen axes).
- The neutral axis passes through the centroid but is inclined to the principal axes.
- Deflections follow from v″ = M_z/EI_z and w″ = M_y/EI_y.
**Exam tip:** Resolve the load into components along the principal axes and superpose two symmetric-bending solutions.

## Shear centre
The shear centre is the point through which a transverse load causes bending without twisting.
- For doubly symmetric sections it coincides with the centroid.
- For a channel it lies on the axis of symmetry, outside the web, at e = (1/F)∫ q(s) ω(s) ds from the shear-flow distribution.
- Thin-walled open sections are torsionally weak, so loading away from the shear centre causes twist.
**Exam tip:** I-section: centroid = shear centre; channel: offset outside the web; angle section: near the corner.

## Winkler-Bach theory for curved beams
Bending stress in a curved beam is hyperbolic, not linear, because fibre length varies with radius.
- Neutral-axis radius: r_n = A/∫(dA/r); eccentricity e = R - r_n, where R is the centroidal radius.
- Stress: σ = M (r - r_n)/(A e r), with M taken about the centroidal axis; it is zero at r_n and maximum at the inner fibre.
- For a rectangular section b × h: r_n = h/ln[(R + h/2)/(R - h/2)].
**Exam tip:** r_n lies between R and the inner fibre, so the inner-fibre stress exceeds the straight-beam value Mc/I.

## Quick self-check
1. What is the hoop stress in a thin cylinder? → σθ = pr/t.
2. Where is the shear centre of a channel section? → On the axis of symmetry, outside the web, not at the centroid.
3. Why is the neutral axis of a curved beam not at the centroid? → Because the strain varies hyperbolically with r, giving r_n = A/∫(dA/r) ≠ R.
