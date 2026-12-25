# Mechanics Of Solids And Mechanics Of Machines (ME211) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the transmission of motion and force among machine elements: gear trains that combine gears into speed reducers, friction in threads and bearings, and friction drives such as clutches, belts, ropes and brakes.

## Gear trains
**Definition:** a gear train is two or more gears meshing to transmit motion from one shaft to another.

- **Simple train:** each shaft carries one gear; overall ratio \(N = (\text{product of driven teeth})/(\text{product of driving teeth})\).
- **Compound train:** more than one gear on a shaft; larger ratio in a compact space.
- **Epicyclic (planetary) train:** one or more gears rotate about axes that themselves rotate. The **tabular method** is standard: assume the arm fixed, tabulate speeds for each gear, then add arm speed.
- **Automotive transmission:** uses sliding-mesh, constant-mesh or epicyclic trains to provide different ratios.

**Exam tip:** for epicyclic trains, sign conventions for internal and external gears matter - internal meshing reverses rotation, external does not.

## Friction
**Definition:** friction is the resistance to relative motion between contacting surfaces.

- **Statics:** \(F \le \mu N\); kinetic friction is usually lower than static friction.
- **Angle of friction** \(\phi = \tan^{-1}\mu\); the resultant reaction is inclined at \(\phi\) to the normal.
- **Rolling friction** is much lower than sliding friction - the basis of ball and roller bearings.

**Friction in threads:** for a screw thread carrying a load \(W\):
- Torque to raise a load: \(T = W\tan(\alpha + \phi)\,r_m\) for a square thread.
- For a V-thread, replace \(\mu\) by \(\mu/\cos\beta\), where \(\beta\) is the half thread angle.
- Efficiency \(= \tan\alpha/\tan(\alpha+\phi)\); if \(\phi \ge \alpha\) the screw is self-locking.

## Friction drives
- **Friction clutches:** flat plate, cone and centrifugal types transmit torque through friction surfaces: \(T = \mu W r_m\) (uniform wear) or \(\mu W r_m\) with appropriate mean radius (uniform pressure).
- **Belt and rope drives:** ratio \(N_1/N_2 = d_2/d_1\) (ignoring slip). The tension ratio \(T_1/T_2 = e^{\mu\theta}\) (rope) or \(e^{\mu\theta/\sin\beta}\) (V-belt), where \(\theta\) is the angle of contact. Centrifugal tension reduces power transmitted: \(T_c = mv^2\).
- **Brakes:** shoe and band brakes use the same friction principles; the braking torque depends on the normal force and friction radius.
- **Tractive resistance** is the force opposing vehicle motion - rolling resistance, air resistance, gradient and acceleration.

**Exam tip:** belts fail by slipping when \(T_1/T_2\) exceeds \(e^{\mu\theta}\); increasing the wrap angle (larger pulley or idler) is the usual fix.

## Quick self-check
1. *What is the tabular method used for?* Solving epicyclic gear train speeds by tabulating motion relative to the arm and then adding arm speed.
2. *When is a screw self-locking?* When the friction angle is greater than the helix angle (\(\phi > \alpha\)).
3. *State the belt tension ratio.* \(T_1/T_2 = e^{\mu\theta}\), where \(\theta\) is the angle of wrap.
