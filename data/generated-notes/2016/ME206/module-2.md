# Fluid Machinery (ME206) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview

This module treats axial-flow (Kaplan) turbines, characteristic curves, draft tubes, surge tanks, cavitation, governing and the similarity laws. These tools let you select a turbine for a site and predict its performance at other speeds or sizes.

## Kaplan turbine (axial flow)

A Kaplan turbine is a reaction turbine with propeller-type runner and adjustable blades, suited to low head and large discharge.

- Construction: spiral casing, guide vanes, runner with 3–8 blades, and a draft tube.
- Both guide vanes and runner blades may be adjustable (double regulation), giving high part-load efficiency.
- Velocity triangles show flow entering radially and leaving axially; work is \(u(v_{u1}-v_{u2})\) when \(u_1=u_2\) (same radius, axial flow).
- Degree of reaction is low (high specific speed), typically 0.4–0.7.

**Exam tip:** In axial flow \(u_1 \approx u_2\), so Euler's equation simplifies to \(W=u(v_{u1}-v_{u2})\); this is a common exam shortcut.

## Characteristic curves of turbines

Curves of head \(H\), power \(P\) and efficiency \(\eta\) against speed or discharge:

- **Main (constant head) characteristics:** \(\eta\), \(P\), \(Q\) versus \(N\) at constant \(H\).
- **Operating (constant speed) characteristics:** \(P\), \(\eta\), \(Q\) versus \(H\) at constant \(N\).
- **Muschel (constant power) curves:** speed versus discharge while power is kept constant.
- **Hill diagram:** contour plot of efficiency over speed and discharge for a whole family.

The best-efficiency point (BEP) is where the machine should operate when possible.

## Theory of draft tubes

A draft tube converts the kinetic energy at the runner outlet into pressure, recovering head.

- A conical draft tube (diffuser) slows the flow, reducing the exit loss.
- Efficiency of draft tube: \(\eta_d = \frac{v_2^2 - v_3^2}{2g}\) divided by the ideal available, with \(v_2\) runner exit and \(v_3\) tailrace.
- It permits the runner to be placed above the tailrace level while maintaining a negative pressure at the runner exit.
- Types: conical, elbow, and straight divergent.

## Surge tanks

A surge tank is a vertical shaft near the turbine on the penstock that absorbs water-hammer pressure variations.

- It reduces pressure rise when the turbine load suddenly drops (water rushes into the tank).
- It supplies water when load increases suddenly.
- It shortens the opening that must withstand water hammer and improves governing response.
- Types: simple, restricted-orifice and differential surge tanks.

## Cavitation in turbines

Cavitation occurs when local pressure drops below the vapour pressure, forming bubbles that collapse and damage surfaces.

- It causes pitting, noise, vibration and efficiency loss.
- It is measured by Thoma's cavitation factor \(\sigma = \frac{H_a - H_v - H_s}{H}\), where \(H_s\) is the suction head, \(H_a\) the atmospheric head and \(H_v\) the vapour pressure head.
- Avoid it by keeping the runner low relative to the tailrace and limiting specific speed.

## Governing of turbines

The governor regulates speed by controlling the guide-vane opening (and, for Kaplan, the blade angle) as load changes.

- An oil-pressure governor with a servo controls the wicket gates.
- In Kaplan turbines, double regulation adjusts blades and gates together for better part-load efficiency.

## Specific speed, type number and scale laws

Specific speed \(N_s = \frac{N\sqrt{P}}{H^{5/4}}\) (unit-dependent), or dimensionless type number \(\nu\) derived from it. It classifies the turbine: Pelton (low), Francis (medium), Kaplan (high).

Similarity (affinity) laws for geometrically similar machines:

\[ Q \propto N D^3, \qquad H \propto N^2 D^2, \qquad P \propto N^3 D^5. \]

Unit quantities (for \(H=1\), \(D\) fixed): unit speed \(N_u = N/\sqrt{H}\), unit discharge \(Q_u = Q/\sqrt{H}\), unit power \(P_u = P/H^{3/2}\). These allow performance to be compared across installations and sizes.

**Exam tip:** Affinity laws apply only between geometrically similar machines at the same efficiency; say so when using them.

## Quick self-check

1. **What does a draft tube do?** Recovers kinetic energy at the runner exit and allows the runner to be set above the tailrace.
2. **Which turbine suits low head and large discharge?** The Kaplan turbine.
3. **State the three affinity relations.** \(Q\propto ND^3\), \(H\propto N^2D^2\), \(P\propto N^3D^5\).
