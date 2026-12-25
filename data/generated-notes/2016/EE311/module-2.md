# Electrical Drives & Control For Automation (EE311) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module turns the DC machine into a motor: torque and speed equations, the torque-speed characteristics of shunt, series and compound motors, and how speed, torque and power vary with motor current. It also covers starting, losses, efficiency and the load test, with simple numerical problems.

## Principles of DC motors
A current-carrying armature conductor in a magnetic field experiences a force, producing torque. The rotating armature also induces a back emf that opposes the supply:

- **Back emf:** E_b = PΦNZ/(60A) = kΦN
- **Armature circuit:** V = E_b + IₐRₐ
- **Torque:** T = (PΦIₐZ)/(2πA) N·m, so T ∝ ΦIₐ
- **Speed:** N ∝ (V − IₐRₐ)/Φ

Speed can therefore be controlled by varying terminal voltage, field flux or armature resistance.

## Torque-speed characteristics
- **Shunt motor:** flux is nearly constant, so speed stays almost constant and droops slightly with load. Suitable where a constant speed is wanted.
- **Series motor:** flux is proportional to armature current before saturation, so T ∝ Iₐ² and speed falls sharply as load rises. It must never be started without load.
- **Compound motor:** cumulative compounding adds torque at load with a slight droop; differential compounding gives nearly constant speed.

Variation of speed, torque and power with motor current: torque rises with current, speed falls, and mechanical power P = Tω rises until the load demands it. At no load the shunt motor draws little current; the series motor races.

## Applications
- **Shunt:** machine tools, blowers, centrifugal pumps.
- **Series:** cranes, hoists, traction, vacuum cleaners.
- **Compound:** presses, elevators, rolling mills.

## Starting
At standstill E_b = 0, so Iₐ = V/Rₐ would be dangerously high. A starter resistance is inserted in series with the armature (three-point or four-point starter) or the supply voltage is reduced. As the motor speeds up, the starter is cut out stage by stage.

## Losses and efficiency
Losses are copper losses (armature and field), iron losses (hysteresis and eddy current) and mechanical losses (friction and windage). Efficiency:

**η = output / (output + losses) = input − losses / input**

No-load tests (Swinburne's test), brake tests and direct load tests are used to estimate or measure efficiency.

## Load test
In a direct load test the motor drives a brake or dynamometer. Voltage, current and speed are measured while torque is applied, and:

- Output power = torque × angular speed
- Input power = V × I
- Efficiency = output/input

**Exam tip:** In numericals, find E_b = V − IₐRₐ first, then use E_b = kΦN for speed problems; torque is proportional to ΦIₐ.

## Quick self-check
1. Why is a starter needed for a DC motor? At start E_b = 0, so Iₐ = V/Rₐ is excessive.
2. Which motor may not be started unloaded, and why? The series motor, because its speed rises dangerously as load falls.
3. State the torque equation. T = PΦIₐZ/(2πA) N·m.
