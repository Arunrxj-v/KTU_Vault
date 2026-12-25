# Mechatronics (BM362) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Mechatronic design needs models that predict behaviour and controllers that shape it. This module covers system modelling, transfer functions, feedback, PID control and representative applications.

## System modelling
A model is a mathematical description of the input-output behaviour of a system.
- **Analytical models** come from physical laws; **experimental models** are identified from measured data.
- Models may be lumped or distributed, linear or non-linear, continuous or discrete.
- **Mechanical translation**: m x'' + c x' + k x = F.
- **Electrical series RLC**: L q'' + R q' + q/C = V.
- Mechanical and electrical systems are analogous (force ~ voltage, velocity ~ current), so one solution serves both.
- **Hydraulic** systems use flow resistance and capacitance.
- Non-linear systems are linearised about an operating point for control design.

## Laplace transform and transfer functions
The Laplace transform turns differential equations into algebra: L{x'(t)} = sX(s) - x(0). With zero initial conditions, the **transfer function** is G(s) = Y(s)/U(s).

For the mass-spring-damper system:

G(s) = 1/(m s² + c s + k) = (1/k) ωn²/(s² + 2ζωn s + ωn²),

where ωn = sqrt(k/m) and ζ = c/(2 sqrt(k m)).

- **Block diagrams** combine blocks in series (multiply), parallel (add) and feedback: G/(1 + GH).
- **Poles and zeros** determine behaviour; a system is stable if all poles have negative real parts.

## Control systems
- **Open-loop** control acts without measuring the output.
- **Closed-loop** (feedback) control measures the output and acts on the error. Feedback reduces sensitivity to disturbances and parameter changes and improves accuracy, but adds cost and can destabilise.
- Elements: set point, summing junction, error, controller, plant, sensor.
- **On-off control** is simple but oscillates around the set point.
- **PID** control: u = Kp e + Ki ∫e dt + Kd de/dt.
  - Proportional action gives speed of response but leaves an offset.
  - Integral action removes steady-state error but can cause windup and instability.
  - Derivative action anticipates the error, adds damping, but amplifies noise.
- Tuning methods: Ziegler-Nichols open-loop and closed-loop rules, relay auto-tuning, or careful manual tuning. Anti-windup and derivative filtering improve practical performance.

## Applications
- Temperature control of an oven (PID with slow dynamics).
- Position control of a robot joint (cascade position/velocity loops).
- Cruise control and ABS in vehicles.
- Washing machines using fuzzy or rule-based control.
- Drone and robot stabilisation.

## Quick self-check
1. **Derive ωn and ζ for the mass-spring-damper.** ωn = sqrt(k/m) and ζ = c/(2 sqrt(km)).
2. **What does integral action remove, and what risk does it add?** It removes steady-state error but risks windup and reduced stability.
3. **Why can feedback destabilise a stable plant?** Loop gain and phase shift can produce oscillation or instability at some frequencies.
