# Fluid Mechanics (PCCET302) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with the total pressure (force) and centre of pressure on submerged surfaces, and with buoyancy, flotation, metacentric height and the stability of floating and submerged bodies.

## Total pressure and centre of pressure
On any submerged surface, pressure acts normally and increases with depth.
- Total pressure F = ∫ p dA; for a plane surface, **F = ρg h̄ A**, where h̄ is the depth of the centroid and A the area.
- Centre of pressure is the point where the resultant force acts: **h* = h̄ + I_G sin²θ/(A h̄)** for a plane inclined at θ to the free surface (set sin θ = 1 for a vertical plane), where I_G is the second moment about the centroidal axis and h̄ the vertical depth of the centroid.
- For a horizontal plane surface, pressure is uniform: F = pA and the centre of pressure coincides with the centroid.

**Exam tip:** For a vertical rectangle of breadth b and height h with its top edge at the free surface: F = ρg (h/2)(bh) and h* = 2h/3 - a standard result worth memorising.

## Inclined plane surface
- h̄ = y_c sin θ, where y_c is the centroidal distance measured along the plane from the free surface and θ the inclination.
- F = ρg h̄ A and h* = h̄ + I_G sin²θ/(A h̄) - just apply the general formulas with the inclined geometry.

## Curved surfaces
- Resolve the pressure force into horizontal and vertical components.
- Horizontal component = force on the vertical projection of the area.
- Vertical component = weight of the fluid volume above the surface (real or imaginary).
- Resultant R = √(FH² + FV²) and direction tan θ = FV/FH.

## Buoyancy and flotation
- Archimedes' principle: the buoyant force equals the weight of the displaced fluid, FB = ρfluid g Vdisplaced.
- A floating body displaces its own weight: W = FB.
- Centre of buoyancy B is the centroid of the displaced volume.
- For submerged bodies: stable if the centre of gravity G is below B; if G coincides with B the body is neutral; if G is above B it is unstable.

## Metacentre and metacentric height
- Metacentre M: the point about which a floating body oscillates for small tilts; the intersection of the buoyancy force line after a small tilt with the original vertical axis.
- Metacentric height **GM = BM − BG** (with BM = I/V, I being the second moment of the waterplane area, V the displaced volume), and G the centre of gravity.
- Stability of floating bodies: GM > 0 stable, GM = 0 neutral, GM < 0 unstable.
- Analytical method: compute BM = I/V and locate G and B.
- Experimental method: tilt a floating vessel with a movable mass and use GM = w x/(W tan θ), where w is the moving weight, x its shift, W the vessel weight and θ the tilt angle.

**Exam tip:** Derive BM = I/V by considering the shift of the buoyancy force for a small angle - derivations of this type are frequently asked.

## Conditions for stability
- Submerged body: stable when B is above G.
- Floating body: stable when M is above G (GM positive).
- Increasing the waterplane area raises BM and improves stability; raising the centre of gravity reduces GM.

## Quick self-check
1. What is the centre of pressure? - The point where the resultant hydrostatic force acts.
2. State Archimedes' principle. - Upthrust equals the weight of displaced fluid.
3. When is a floating body stable? - When the metacentre is above the centre of gravity (GM > 0).
