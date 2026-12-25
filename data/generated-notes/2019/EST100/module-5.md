# Engineering Mechanics (EST100) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats rotational motion of rigid bodies, plane motion through the instantaneous centre, and mechanical vibrations. It covers angular kinematics, the rotational equation of motion, simple harmonic motion, and the effect of damping.

## Kinematics of Rotation
For a rigid body rotating about a fixed axis:

- ω = dθ/dt (angular velocity), α = dω/dt = ω dω/dθ (angular acceleration).
- For constant α: ω = ω₀ + αt, θ = ω₀t + ½αt², ω² = ω₀² + 2αθ.
- Relations to linear quantities of a point at radius r: v = rω, a_t = rα, a_n = rω².

## Equation of Motion for a Rigid Body Rotating About a Fixed Axis
Newton's second law for rotation: ΣM = I α, where I is the mass moment of inertia about the axis and ΣM the net external moment. For rotation under a constant moment M:

- α = M/I (constant), and the kinematics equations above apply.
- Kinetic energy of rotation: KE = ½ I ω².
- Angular momentum: H = I ω; impulse-momentum: ∫M dt = Iω₂ - Iω₁.

**Exam tip:** check units - I in kg·m², M in N·m, α in rad/s² - and convert rpm to rad/s with ω = 2πN/60.

## Plane Motion and Instantaneous Centre
In plane motion a body translates and rotates simultaneously. At any instant there exists an **instantaneous centre of rotation (IC)** - a point of zero velocity - about which the body may be treated as purely rotating.

- Locate the IC by drawing perpendiculars to the velocity directions at two points; their intersection is the IC.
- Then v = ω × r from the IC, and ω is the same for every point.
- The IC changes from instant to instant; its acceleration need not be zero.

## Simple Harmonic Motion (SHM)
SHM is oscillation in which acceleration is proportional to displacement and directed towards the mean position: a = -ω² x.

- Displacement: x = A sin(ωt + φ); velocity: v = Aω cos(ωt + φ); acceleration: a = -Aω² sin(ωt + φ).
- Maximum velocity = Aω; maximum acceleration = Aω².
- Time period T = 2π/ω and frequency f = 1/T.

## Free Vibration, Degree of Freedom and Damping
- **Degree of freedom:** number of independent coordinates needed to describe a system's configuration; a single mass on a spring has one DOF.
- **Undamped spring-mass system:** m ẍ + k x = 0, giving ωₙ = √(k/m) and T = 2π√(m/k).
- **Damped system:** m ẍ + c ẋ + k x = 0. The damping ratio ζ = c/(2√(km)) classifies the motion as underdamped (ζ < 1, oscillatory decay), critically damped (ζ = 1, fastest non-oscillatory return) or overdamped (ζ > 1). Damping reduces amplitude and slightly lowers the natural frequency.

**Exam tip:** for a spring-mass system remember ωₙ depends only on k and m; adding damping does not change the static deflection but changes the frequency to ωd = ωₙ√(1 - ζ²).

## Quick self-check
1. Write the rotational equation of motion. → ΣM = I α.
2. What is the instantaneous centre? → The point in a body's plane of motion that has zero velocity at that instant, about which the body may be treated as rotating.
3. Find the natural frequency of a 2 kg mass on a 800 N/m spring. → ωₙ = √(800/2) = 20 rad/s, f ≈ 3.18 Hz.
