# Engineering Mechanics (EST100) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces dynamics: the kinematics and kinetics of rectilinear and curvilinear translation. It applies Newton's second law and D'Alembert's principle to bodies on horizontal and inclined surfaces and to connected bodies, and introduces impulse-momentum, work-energy and projectile motion.

## Rectilinear Translation: Kinematics
For motion along a straight line with constant acceleration a:

- v = u + a t
- s = u t + ½ a t²
- v² = u² + 2 a s

where u and v are initial and final velocities, s displacement and t time. These equations apply only for constant acceleration; otherwise integrate a = dv/dt or a = v dv/ds.

## Kinetics and D'Alembert's Principle
Newton's second law: ΣF = m a, where m is mass and a the acceleration of the centre of mass.

- **D'Alembert's principle:** the algebraic sum of external forces and the inertia force equals zero. Writing the inertia force as -m a (opposite to acceleration) lets a dynamics problem be solved as a statics equilibrium problem: ΣF + (-m a) = 0.
- Work-energy equation: U₁₋₂ = ΔKE = ½ m v² - ½ m u².
- Impulse-momentum equation: ∫F dt = m v - m u.

**Exam tip:** D'Alembert is often the fastest route when several connected bodies move together; draw each FBD with the inertia force included.

## Motion on Horizontal and Inclined Surfaces
On a horizontal surface with applied force P and friction:

- ΣFy = 0 ⇒ N = m g (plus any vertical component of P).
- ΣFx = m a ⇒ P cos θ - μN = m a.

On an incline of angle α:

- Down the plane: m g sin α - μ m g cos α = m a.
- Up the plane: P - m g sin α - μ m g cos α = m a.

The condition for the body to just start sliding is tan α = μ.

## Motion of Connected Bodies
For bodies connected by a string over a pulley, write the equation of motion for each body and use the constraint that their accelerations are equal in magnitude (string inextensible, massless pulley). Add the equations to eliminate tension, or solve simultaneously.

## Curvilinear Translation and Projectile Motion
For motion along a curved path, the acceleration has two components: tangential a_t = dv/dt and normal a_n = v²/r (towards the centre of curvature).

Projectile motion (neglecting air resistance) is the classic curvilinear translation case:

- Horizontal: x = u cos θ · t (uniform velocity).
- Vertical: y = u sin θ · t - ½ g t².
- Time of flight: T = 2u sin θ/g; range: R = u² sin 2θ/g; maximum height: H = u² sin²θ/(2g).

**Exam tip:** resolve the projectile into independent horizontal and vertical motions; the only link is time t.

## Quick self-check
1. State D'Alembert's principle. → The external forces plus the inertia force (-ma) are in equilibrium.
2. Write the range formula for a projectile. → R = u² sin 2θ/g.
3. A 10 kg block on a rough horizontal plane (μ = 0.3) is pulled with 50 N. Find the acceleration. → Friction = 0.3×10×9.81 ≈ 29.4 N; a = (50-29.4)/10 ≈ 2.06 m/s².
