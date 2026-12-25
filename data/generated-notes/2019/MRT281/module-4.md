# Introduction to Sensors and Actuators (MRT281) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers controls in NC machines - stepping motors and feedback devices (encoders, resolvers, inductosyn, tachogenerators) - and fluidic control: the Coanda effect, basic fluidic devices and logic gates, bistable flip-flops, OR/NOR/XOR gates and fluidic sensors.

## Stepping motors in NC machines
NC (numerical control) machines use stepper motors for open-loop axis positioning: each pulse moves the table by one increment (lead / steps per revolution). For higher accuracy, closed-loop servo motors with feedback replace steppers. The controller generates pulse trains, and the direction line sets the sign.

## Feedback devices: encoders
Encoders convert position into digital codes - incremental (A/B quadrature, index) or absolute (Gray code). Resolution = 360°/counts per revolution; quadrature gives 4× resolution. Used on motor shafts and machine slides with linear glass scales.

## Resolvers
A resolver is a rotary transformer with sine/cosine stator windings and a rotor winding. Output amplitude is modulated by rotor angle: Vs = Vm·sin(θ)·sin(ωt), Vc = Vm·cos(θ)·sin(ωt). A resolver-to-digital converter computes θ = atan(Vs/Vc). Advantages: rugged, accurate, works in harsh environments.

## Inductosyn
The inductosyn is a precision linear or angular position transducer: two printed windings on a scale and slider, spaced a fraction of a pitch apart. The phase (or amplitude) of the induced signal varies linearly with position - giving very high resolution (micrometres) for machine-tool axes.

## Tachogenerators
A tachogenerator is a small generator whose output voltage is proportional to speed (V = Ke·ω), used as a velocity feedback device in servo systems. DC tacho: simple, output with brush noise; AC tacho: needs demodulation. Advantages: direct speed signal, high bandwidth; limits: brush wear, ripple, temperature drift.

**Exam tip:** compare encoders, resolvers, inductosyn and tacho by what they measure and their environment robustness.

## Fluid logic control and the Coanda effect
Fluidic logic performs logic with fluid streams instead of electrons - robust in explosive, high-temperature or radiation environments. The **Coanda effect** is the tendency of a jet to attach to a nearby wall or surface and follow its curve. This lets a fluid jet be deflected and switched, building logic elements without moving parts.

## Basic fluidic devices and logic gates
- **Bistable flip-flop:** two cross-coupled NOR-type elements hold one of two states - the fluid memory element (set/reset).
- **OR gate:** two input jets merge into one output path - output if either input is present.
- **NOR gate:** an input jet deflects the power jet away from the output - output only if no input is present.
- **Exclusive OR gate:** output when exactly one input is present, achieved through jet-interaction geometry.

**Exam tip:** sketch the jet paths for OR and NOR and label input/control/output.

## Fluidic sensors
- **Backpressure sensor:** a jet aimed at a target; when the target is close, flow is obstructed and pressure rises in the supply line - the pressure change signals proximity.
- **Cone jet proximity sensor:** a jet surrounded by a conical shroud; nearby objects change the entrainment pressure - contactless detection.
- **Interruptible jet sensor:** an emitter-receiver pair; an object breaking the jet changes receiver pressure - object detection.

These are used in grippers, level detection and hazardous environments.

## Quick self-check
1. What does a resolver measure, and how? Angle, via sine/cosine amplitude modulation decoded with atan.
2. State the Coanda effect. A fluid jet tends to attach to and follow a nearby surface.
3. How does an interruptible jet sensor detect an object? The object breaks the jet between emitter and receiver, changing receiver pressure.
