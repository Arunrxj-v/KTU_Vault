# Fundamentals of Electric and Hybrid Vehicles (MNMUT309) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers vehicle dynamics - the forces that resist motion, the tractive effort needed to overcome them, the driveline components that deliver torque, and braking performance - and closes with drive cycles, the standard speed-time profiles used to model, simulate and design vehicles.

## Vehicle resistance
Four resistances oppose vehicle motion:
1. **Rolling resistance** Fr = f·m·g·cosθ - tyre and road deformation; f is the rolling coefficient (~0.01-0.02 on dry asphalt), increasing with speed and load.
2. **Aerodynamic drag** Fa = ½·ρ·Cd·A·v² - air resistance; Cd is the drag coefficient, A the frontal area, ρ air density (1.225 kg/m³ at sea level).
3. **Grade resistance** Fg = m·g·sinθ - the gravity component on a slope.
4. **Acceleration resistance** Facc = δ·m·a - inertia, with δ accounting for rotating masses.

Total tractive effort: Ft = Fr + Fa + Fg + Facc.

**Exam tip:** numeric problems often ask for tractive force at a given speed and gradient - write each term before adding.

## Air resistance and vehicle performance
Aerodynamic drag grows with the square of speed, so the power to overcome it grows with the cube (P = Fa·v). Above roughly 60-80 km/h aerodynamic drag dominates and caps maximum speed. Reducing Cd (streamlining) or A improves top speed, acceleration and efficiency.

**Maximum speed** occurs when tractive effort equals total resistance and acceleration is zero: Ft = Fr + Fa + Fg.

Air resistance also affects stability - lift, side forces and crosswind sensitivity change handling - which is why spoilers, diffusers and underbody panels matter.

## Acceleration force and torque at the drive wheel
From Newton's second law, the acceleration force at the wheels is Facc = Ft - (Fr + Fa + Fg), giving a = Facc/(δ·m).

Torque required at the drive wheel: T = Ft·r, with r the wheel radius. Motor torque is scaled through the gearbox ratio i and final drive: Tmotor = T/(i·η), where η is driveline efficiency.

Tiny example: m = 1500 kg, r = 0.3 m, required tractive effort 3000 N gives wheel torque 900 N·m; with i = 9 and η = 0.9 the motor must deliver 900/(9·0.9) = 111 N·m.

**Exam tip:** always state the formula, substitute with units, then state the result - method marks dominate in numericals.

## Transmission system components
- **Clutch** - engages/disengages the engine from the driveline and allows smooth starts and gear changes.
- **Gearbox** - changes the torque-speed ratio to match load (manual, automatic, DCT, CVT; EVs use single-speed reducers).
- **Differential** - allows left and right wheels to rotate at different speeds in turns while splitting drive torque.

## Braking efficiency and performance
Braking force is limited by tyre-road friction: Fb ≤ μ·N, with μ the friction coefficient and N the normal load. Braking efficiency measures how well a brake converts pedal effort into retardation, including fade and front/rear distribution. Key measures: ideal stopping distance s = v²/(2·μ·g), ignoring reaction time, and the importance of anti-lock braking for retaining steering under lock-up. Regenerative braking recovers part of the energy in EVs and HEVs.

## Drive cycles
A drive cycle is a standard speed-time trace (with gear or brake inputs) representing real driving conditions. They are essential for repeatable emissions, fuel-economy and range testing, for sizing motors and batteries, and for simulation-based design.

- **Indian Drive Cycle (IDC)** - low average speed, frequent stops, heavy congestion.
- **Modified Indian Drive Cycle (MIDC)** - urban and extra-urban variants adapted for Indian conditions.
- **American urban drive cycle (FTP-75/UDDS)** - urban stop-and-go profile used in the US.
- **New European Drive Cycle (NEDC)** - older European profile, later supplemented by WLTP for real-world accuracy.

**Exam tip:** "Importance of drive cycles" - list repeatability, benchmarking, component sizing and regulatory certification.

## Quick self-check
1. Write the expression for aerodynamic drag. Fa = ½ρCdAv².
2. Why does drive-cycle testing matter? It gives repeatable, comparable measures for range, economy and sizing.
3. What limits braking force? Tyre-road friction (Fb ≤ μN).
