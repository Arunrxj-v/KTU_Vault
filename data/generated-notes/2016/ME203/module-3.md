# Mechanics Of Fluids (ME203) - Module 3
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Fluid dynamics applies Newton's second law to a fluid particle. Euler's equation follows for an inviscid fluid, and its integration gives Bernoulli's equation, which underlies the pitot tube, venturimeter and orifice meter.

## Forces on a fluid element and Euler's equation
Consider a cylindrical element of cross-section dA and length ds along a streamline. Pressure forces, gravity and acceleration give

    p dA - (p + dp/ds ds) dA - rho g dA ds cos(theta) = rho dA ds a

which reduces to

    (1/rho) dp/ds + g dz/ds + dv/dt = 0

For steady flow, integrating along a streamline gives

    p/(rho g) + z + v2/(2g) = constant

This is Bernoulli's equation: pressure head + elevation head + velocity head = total head.

**Exam tip:** State the assumptions - steady flow, incompressible fluid, inviscid (frictionless) flow, along a streamline. Marks are often lost for omitting them.

**Past KTU question:** Derive Euler's equation of motion and obtain Bernoulli's equation from it.

## Applications of Bernoulli's equation
### Pitot tube and pitot-static tube
A pitot tube brings the flow to rest, so the stagnation pressure is p0 = p + 0.5 rho V2. Therefore

    V = Cv sqrt(2 g h)

where h is the differential head. In a pitot-static tube the static and stagnation orifices are combined, and the mean velocity is often about 0.8 of the central velocity.

Example: 300 mm pipe, h = 60 mm of water, Cv = 0.98. Centre velocity = 0.98 sqrt(2 x 9.81 x 0.06) = 1.063 m/s; mean = 0.85 m/s; Q = (pi/4)(0.3)^2 x 0.85 = 0.060 m3/s.

**Past KTU question:** Pitot-static tube in a 300 mm pipe - find the discharge; explain the working of the pitot tube and pitot-static tube with sketches.

### Venturimeter
For a horizontal venturimeter with inlet area A1 and throat A2,

    Q = Cd A1 A2 sqrt(2 g H) / sqrt(A1^2 - A2^2)

where H is the differential head in metres of the flowing liquid. If the manometer reads x of a liquid of relative density Sm, then H = x (Sm - 1).

**Past KTU question:** Venturimeter with 30 cm inlet and 10 cm throat - find the rate of flow and Cd, given that 4 per cent of the differential head is lost.

### Orifice meter
For a tank discharging through an orifice, the theoretical velocity is sqrt(2 g h), and Q = Cd A sqrt(2 g h), with Cd = Cc x Cv.

**Past KTU question:** Using Buckingham's pi theorem, derive the velocity through a circular orifice as a function of head, diameter, viscosity, density and gravity.

## Energy equation for a pipeline
Between two sections with a pump or losses:

    p1/(rho g) + z1 + V1^2/(2g) = p2/(rho g) + z2 + V2^2/(2g) + h_L

Example: a pipe 200 m long slopes down 1 in 100, tapering from 600 mm to 300 mm, carrying 100 litres/s of oil (specific gravity 0.8), gauge pressure upstream 60 kN/m2. V1 = 0.354 m/s, V2 = 1.415 m/s; substituting gives the downstream pressure, neglecting losses.

**Past KTU question:** Tapered sloping pipe - find velocities at both ends and the pressure at the lower end.

## Quick self-check
1. What is the total head in Bernoulli's equation? - p/(rho g) + z + V2/(2g).
2. On what principle does the pitot tube work? - Stagnation pressure gives the velocity from V = sqrt(2 g h).
3. Why is Cd less than one for a venturimeter? - Friction and non-uniform velocity distribution cause losses.
