# Mechanics Of Fluids (ME203) - Module 1
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Fluid properties decide how a fluid responds to shear, and fluid statics treats fluids at rest. This module covers viscosity and its temperature dependence, pressure measurement with manometers, forces on submerged surfaces, and the stability of floating bodies.

## Fluid properties
A fluid is a substance that deforms continuously under a shear stress, however small. Important properties are density rho, specific weight gamma = rho g, specific gravity, compressibility, surface tension and viscosity.

Viscosity is the internal friction that resists shear. Newton's law of viscosity is

    tau = mu (du/dy)

where mu is the dynamic viscosity (Pa.s = N.s/m2). The kinematic viscosity is nu = mu/rho, measured in m2/s. Unit conversions: 1 poise = 0.1 Pa.s, 1 stoke = 1e-4 m2/s.

**Exam tip:** Temperature effect is a standard question. In liquids, viscosity decreases as temperature rises because cohesive forces weaken. In gases, viscosity increases with temperature because momentum is exchanged more rapidly by molecular motion.

**Past KTU question:** Define viscosity and discuss the effect of temperature on viscosity of fluids.

A typical numerical: oil film of thickness t between a shaft of diameter D, length L, rotating at N rpm. Surface speed u = pi D N / 60, shear tau = mu u / t, area A = pi D L, force F = tau A, and power P = F u. For D = 0.4 m, L = 0.09 m, N = 190 rpm, mu = 6 poise = 0.6 Pa.s and t = 1.5 mm: u = 3.98 m/s, tau = 1592 Pa, A = 0.113 m2, F = 180 N and P = 716 W.

**Past KTU question:** Calculate the power lost in a bearing from the oil-film viscosity, shaft speed and sleeve dimensions.

## Pressure and its measurement
The hydrostatic law is dp/dz = -rho g, so for a constant-density fluid p = rho g h. Gauge is above atmosphere, vacuum below it, absolute = gauge + atmospheric.

Manometers: piezometer, U-tube manometer, differential U-tube, and inverted U-tube. Write the manometric equation by starting at one free surface and adding rho g h for each column moving down, subtracting it moving up.

Example: water in a pipe measured by a mercury U-tube with a 10 cm mercury difference, mercury surface level with the pipe centre: p = (13600 - 1000) x 9.81 x 0.10 = 12.36 kPa.

**Past KTU question:** U-tube manometer pressure calculation; inverted U-tube differential manometer with oil of specific gravity 0.8 between two pipes.

## Forces on submerged surfaces
- Total pressure: F = rho g A ybar, where ybar is the depth of the centroid.
- Centre of pressure: h_cp = ybar + I_G / (A ybar), with I_G = pi d^4/64 for a circle.
- For an annular disc of outer diameter 2 m and inner diameter 1 m, A = 2.356 m2 and I_G = pi (2^4 - 1^4)/64 = 0.736 m4.

**Past KTU question:** Hollow circular plate immersed vertically with its centre 4 m deep - find the total force and the depth of the centre of pressure.

## Buoyancy, metacentre and stability
Archimedes' principle states that the buoyant force equals the weight of displaced fluid. For a floating body the metacentre M is the point of intersection of the normal to the body and the new buoyancy force after a small tilt. With I as the second moment of the waterplane area and V the displaced volume:

    BM = I / V,    GM = BM - BG

A body is stable when GM > 0, neutral when GM = 0, and unstable when GM < 0.

**Past KTU question:** Explain the stability conditions of floating bodies; a metallic body floating at the mercury-water interface - find its density from the volumes displaced in both liquids.

## Quick self-check
1. Why does oil become thinner when heated? - Liquid cohesion falls, so viscosity decreases.
2. What is 1 poise in SI units? - 0.1 Pa.s.
3. When is a floating body stable? - When the metacentre lies above the centre of gravity (GM > 0).
