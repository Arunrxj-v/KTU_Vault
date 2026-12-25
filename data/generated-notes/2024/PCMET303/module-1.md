# Fluid Mechanics and Machinery (PCMET303) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module builds the foundation of fluid mechanics: the properties that distinguish fluids, viscosity, pressure and its measurement, and fluid statics. It closes with hydrostatic forces on surfaces and the stability of immersed and floating bodies.

## Fluid properties and types of fluids
A fluid is a substance that deforms continuously under the action of a shear stress.
- **Density** ρ = m/V (kg/m³); **specific weight** γ = ρg (N/m³); **specific volume** v = 1/ρ.
- **Specific gravity** is the ratio of a fluid's density to that of water at 4 °C (1000 kg/m³).
- **Dynamic viscosity** μ (Pa·s) measures resistance to shear; **kinematic viscosity** ν = μ/ρ (m²/s).
- Liquids are nearly incompressible and form a free surface; gases are compressible and fill any container.

**Exam tip:** Unit conversions are frequent in numericals: 1 poise = 0.1 Pa·s and 1 stoke = 10⁻⁴ m²/s.

## Newton's law of viscosity
For a Newtonian fluid, the shear stress is proportional to the velocity gradient:
τ = μ (du/dy)
- du/dy is the rate of shear strain and μ is the constant of proportionality.
- It explains the linear velocity profile of Couette flow between a fixed and a moving plate.
- Non-Newtonian fluids (dilatant, pseudoplastic, Bingham plastic) do not follow this linear relation.

## Pressure and pressure measurement
Pressure is the normal force per unit area, p = F/A, expressed in Pa or bar, or as a head h = p/(ρg).
- **Absolute pressure** is measured from perfect vacuum; **gauge pressure** from the local atmosphere.
- **Vacuum pressure** is a negative gauge pressure, so p_abs = p_gauge + p_atm.
- A **piezometer** is a simple vertical tube open to atmosphere that measures the gauge pressure of a liquid.

## Manometers
- **Simple U-tube manometer:** for a gas of negligible weight, p = ρ_m g h, where ρ_m is the manometer liquid density and h the deflection.
- **Differential manometer:** used across a pipeline element; write the pressure equation along the tube from one end to the other.
- Going down the tube adds pressure (ρgh); going up subtracts it.

**Exam tip:** Write the manometer equation end-to-end in one pass - downward is +ρgh, upward is -ρgh - to avoid sign errors.

## Hydrostatic force and centre of pressure
For a plane surface submerged in a liquid:
- F = ρg A h̄, where h̄ is the vertical depth of the centroid.
- The centre of pressure is y_p = ȳ + I_c/(A ȳ), with ȳ measured along the plane from the free surface and I_c the second moment about the centroid.
- For a vertical rectangular gate of height H and width b: F = ρg b H²/2, and the centre of pressure lies 2H/3 below the surface.

## Buoyancy, metacentre and stability
- Archimedes' principle: the buoyant force equals the weight of displaced fluid, F_B = ρ g V.
- The **metacentre** M is the point where the vertical through the new centre of buoyancy meets the original equilibrium line.
- **Metacentric height** GM = BM - BG, with BM = I/V (I = second moment of the waterplane area, V = displaced volume).
- A floating body is stable if GM > 0, neutral if GM = 0, and unstable if GM < 0.

## Quick self-check
1. Define kinematic viscosity and give its unit. - ν = μ/ρ, measured in m²/s.
2. How is absolute pressure obtained from gauge pressure? - Add the atmospheric pressure.
3. When is a floating body stable? - When the metacentre lies above the centre of gravity (GM > 0).
