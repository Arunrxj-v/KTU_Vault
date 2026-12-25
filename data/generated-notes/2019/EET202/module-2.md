# DC Machines & Transformers (EET202) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module mirrors the generator study for DC motors: back emf and torque, classification and characteristics, starting and braking, speed control and efficiency, finishing with the standard tests used to determine losses and performance.

## Back emf and torque equation
In a motor the rotating armature induces a back emf Eb = P phi N Z / (60 A), opposing the supply. Thus V = Eb + Ia Ra, and the armature current is Ia = (V - Eb)/Ra.

Torque: electromagnetic torque T = P phi Ia Z / (2 pi A) (N m), proportional to phi and Ia. Shaft torque is less than electromagnetic torque by mechanical losses.

## Classification, characteristics and steady-state equations
- Separately excited and shunt: nearly constant speed, speed N proportional to Eb/phi.
- Series: flux proportional to Ia (before saturation), so torque proportional to Ia^2 - high starting torque, used for traction and hoists.
- Compound: combines both.
- Characteristics: torque-armature current, speed-armature current and speed-torque curves. Series motors must never run unloaded.

## Starting of DC motors
At start Eb = 0, so Ia = V/Ra is dangerously large. A 3-point starter limits starting current with series resistance in the armature circuit, and includes:
1. A no-volt release (holds handle when supply is present).
2. An overload release (trips on excess current).
3. Resistances progressively cut out as the motor accelerates.
**Exam tip:** Explain why a starter is essential - it protects against the high starting current and failure of field supply.

## Braking
- Regenerative braking: the motor acts as a generator, returning energy when speed exceeds no-load speed.
- Dynamic braking: the armature is disconnected from supply and connected across a resistor, dissipating energy.
- Plugging: armature supply reversed, giving strong braking with very high current.

## Speed control
- Field control: increase Rf -> If and phi decrease -> speed rises. Simple, but only above base speed.
- Armature control: vary armature voltage (or add series resistance) -> speed changes below base speed; series-resistance control is lossy, voltage control is efficient.

## Power flow, losses and efficiency
Motor input V IL -> developed power Eb Ia -> mechanical output. Losses as in the generator: copper, core, friction and windage, field. Efficiency eta = output/(output + losses); maximum efficiency again at copper loss = constant losses.

## Testing: Swinburne's, Hopkinson's, retardation
- Swinburne's test (no-load test): run the motor at no load, measure no-load current and field current, calculate constant losses; estimate efficiency at any load without loading the machine. Cannot predict stray-load loss or check commutation.
- Hopkinson's test (back-to-back): two identical machines coupled, one as motor and one as generator; losses are measured from supply input to the pair - full-load test with low energy consumption.
- Retardation test: the machine is run up and allowed to decelerate with the supply off; from the speed-time curve and inertia, friction, windage and, with a flywheel, the moment of inertia are found.
- Separation of rotational losses: core loss varies with speed, friction/windage differ; running at different excitations separates iron loss from mechanical loss.

## Quick self-check
1. Why is a starter needed for a DC motor? - Because at zero speed there is no back emf, so the armature current is very high.
2. Which motor has torque proportional to the square of the current? - The series motor (before saturation).
3. What does Swinburne's test determine? - Constant losses, from which efficiency can be estimated.

