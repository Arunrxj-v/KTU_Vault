# MECHANICS OF SOLIDS (MRT205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with compound stresses (principal stresses and Mohr's circle), stresses in thin-walled pressure vessels, and the strain energy stored in members under axial, shear, bending and torsional loads.

## Principal Planes and Principal Stresses
For a 2-D state \((\sigma_x,\sigma_y,\tau_{xy})\) the stresses on an inclined plane are:
\(\sigma_n=\frac{\sigma_x+\sigma_y}{2}+\frac{\sigma_x-\sigma_y}{2}\cos2\theta+\tau_{xy}\sin2\theta\)
\(\tau=-\frac{\sigma_x-\sigma_y}{2}\sin2\theta+\tau_{xy}\cos2\theta\)
Principal planes have \(\tan2\theta_p=\frac{2\tau_{xy}}{\sigma_x-\sigma_y}\) and:
\(\sigma_{1,2}=\frac{\sigma_x+\sigma_y}{2}\pm\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau_{xy}^2}\)
with \(\tau_{max}=\frac{\sigma_1-\sigma_2}{2}\). The two principal planes are mutually perpendicular and the shear stress on both is zero.

## Mohr's Circle for the 2-D Case
Plot \((\sigma,\tau)\): the centre is \(\left(\frac{\sigma_x+\sigma_y}{2},0\right)\) and the radius is as above. Principal stresses occur where the circle cuts the σ-axis; maximum shear is at the top and bottom. A plane rotated by θ maps to a point rotated by 2θ on the circle. The pole (origin of planes) construction lets you read the stresses on any plane graphically. For example, \(\sigma_x=100\) MPa, \(\sigma_y=20\) MPa, \(\tau_{xy}=0\) gives a circle of centre 60 MPa and radius 40 MPa, so \(\sigma_1=100\) MPa and \(\sigma_2=20\) MPa.

## Thin Cylindrical Vessel
For a cylinder of diameter D and thickness t under internal pressure p (thin-wall: t much less than D):
- Hoop (circumferential) stress: \(\sigma_h=\frac{pD}{2t}\)
- Longitudinal stress: \(\sigma_l=\frac{pD}{4t}\)
- Maximum in-plane shear: \(\frac{pD}{8t}\); maximum absolute shear (out-of-plane) is \(\frac{pD}{4t}\).
The hoop stress is twice the longitudinal stress - hence a cylinder splits along its length. These are membrane stresses; the radial stress varies from -p at the inner surface to zero outside and is neglected for thin walls.

## Thin Spherical Vessel
By symmetry both directions carry equal stress: \(\sigma=\frac{pD}{4t}\). The membrane stress is half the hoop stress of a cylinder with the same D and t, making a sphere more efficient for storing pressure.

## Strain Energy
- Axial load: \(U=\frac{P^2L}{2AE}=\frac{\sigma^2}{2E}AL\).
- Transverse shear: \(U=\int\frac{\tau^2}{2G}dV\).
- Bending: \(U=\int\frac{M^2dx}{2EI}\).
- Torsion: \(U=\frac{T^2L}{2GJ}=\int\frac{\tau^2}{2G}dV\).
Expressing energy in terms of load, geometry and material shows how each affects the stored energy; Castigliano's theorem \(\delta=\partial U/\partial P\) then gives deflections. The strain energy density is \(u=\frac{1}{2}\sigma\varepsilon=\frac{\sigma^2}{2E}\).
**Exam tip:** Strain energy is always positive - check the units (joules) and never add a negative term.

## Quick self-check
1. What is the hoop stress in a thin cylinder?
   *\(pD/(2t)\).*
2. What is the radius of Mohr's circle?
   *\(\sqrt{((\sigma_x-\sigma_y)/2)^2+\tau_{xy}^2}\), equal to the maximum shear stress.*
3. What is the strain energy in a shaft under pure torsion?
   *\(T^2L/(2GJ)\).*
