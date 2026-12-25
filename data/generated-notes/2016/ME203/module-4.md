# Mechanics Of Fluids (ME203) - Module 4
*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Real fluids lose energy in pipes because of friction and fittings. This module covers laminar and turbulent flow, the Hagen-Poiseuille result, the Darcy-Weisbach and Chezy equations, minor losses, the Moody chart, equivalent pipes and the phenomena of water hammer and cavitation.

## Laminar and turbulent flow
Reynolds number Re = rho V D / mu = V D / nu decides the regime: roughly Re < 2000 laminar, 2000-4000 transitional and Re > 4000 turbulent. Laminar flow is orderly and viscosity-dominated; turbulent flow is chaotic, with eddies and strong mixing.

## Laminar flow in a circular pipe: Hagen-Poiseuille
The velocity profile is parabolic:

    u(r) = (1/(4 mu)) (-dp/dx) (R2 - r2)

The maximum velocity is on the axis, u_max = -dp/dx R2/(4 mu), and the mean velocity is V = u_max/2 = -dp/dx R2/(8 mu). The mean velocity occurs at r = R/sqrt(2) = 0.707 R.

    Delta p = 32 mu V L / D2,     Q = pi Delta p D4 / (128 mu L)

**Past KTU question:** Derive the expression for frictional head loss for viscous flow through a circular pipe; derive the Hagen-Poiseuille equation; in a 200 mm pipe with u_max = 1.5 m/s find the radius of mean velocity and the velocity 4 cm from the wall.

## Darcy-Weisbach and Chezy equations
The friction head loss is

    h_f = f L V2 / (2 g D)

where f is the Darcy friction factor, and Chezy's formula is V = C sqrt(m i) with hydraulic radius m and slope i, giving

    h_f = 4 L V2 / (C2 D)

Example: D = 350 mm, L = 75 m, V = 2.8 m/s, nu = 0.012 stokes = 1.2e-6 m2/s. Re = 816,667 (turbulent). Blasius gives f = 0.316/Re^0.25 = 0.0105, so h_f = 0.0105 x 75 x 7.84/(2 x 9.81 x 0.35) = 0.90 m. Chezy with C = 55 gives h_f = 4 x 75 x 7.84/(3025 x 0.35) = 2.22 m.

**Past KTU question:** Find the head lost due to friction using the Darcy-Weisbach equation and Chezy's formula for water in a 350 mm pipe.

## Major and minor losses
Major losses are frictional losses along the pipe length. Minor losses are caused by fittings, and are written h_m = K V2/(2g). Common values are entrance 0.5, exit 1.0, sudden enlargement (V1 - V2)2/(2g), sudden contraction, bends and valves.

**Past KTU question:** Differentiate major and minor losses and list two minor losses; explain major and minor losses in pipes.

## Moody chart
The Moody chart plots friction factor f against Re for different relative roughness values e/D. In the laminar region f = 64/Re, independent of roughness. In the transition region f depends on both Re and e/D, and in the fully rough zone f depends only on e/D. Uses: finding h_f or flow rate for a given pipe.

**Past KTU question:** Explain Moody's chart and state its uses in pipe flow; compare laminar and turbulent flow in pipes.

## Equivalent pipe and power
Pipes in series can be replaced by one equivalent pipe using the head-loss equivalence:

    L/D5 = L1/D1^5 + L2/D2^5 + ...

when the same friction factor is assumed. Power required to maintain flow is P = rho g Q h_f.

**Past KTU question:** Explain the concept of an equivalent pipe and derive the expression.

## Water hammer and cavitation
Water hammer is the pressure surge caused when a flowing liquid is stopped suddenly, for example by closing a valve. The pressure rise is roughly Delta p = rho a Delta V, where a is the pressure-wave speed in the pipe. Remedies are slow closing, air vessels and surge tanks. Cavitation is the formation and collapse of vapour bubbles where the local pressure falls below the vapour pressure, causing noise, vibration and erosion.

**Past KTU question:** Explain water hammer and cavitation.

## Quick self-check
1. At what radius does the mean velocity occur in laminar pipe flow? - r = 0.707 R.
2. What does the Moody chart relate? - Friction factor to Reynolds number and relative roughness.
3. How does an equivalent pipe work? - It gives the same head loss as several pipes in series.
