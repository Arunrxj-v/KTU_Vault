# DC Machines & Transformers (PCEET303) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module treats the DC machine as a motor: back emf and torque, characteristics and speed control, starting and braking, and the standard tests used to determine losses and efficiency.

## DC motor fundamentals
A DC motor works because a current-carrying conductor in a magnetic field experiences force. Rotation induces a back emf Eb = φNZP/(60A) opposing the supply, so Ia = (V − Eb)/Ra. The electromagnetic torque is T = 9.55 P/N N·m when P is in watts and N in rpm, and T ∝ φIa. At steady state the torque equals the load torque plus losses; if load rises, speed falls, Eb falls, and Ia and torque rise until balance.

**Exam tip:** Back emf is the key regulator: it automatically adjusts current to match the load.

## Classification, characteristics and speed control
Shunt motors have the field in parallel, so flux is nearly constant and N ≈ (V − IaRa)/φ ∝ V/φ; they are nearly constant-speed machines. Series motors have the field in series, φ ∝ Ia (unsaturated), so T ∝ Ia² and N ∝ 1/√T; they suit traction and must never be started unloaded. Compound motors combine both, giving a drooping characteristic with good starting torque.

Speed control: field control reduces flux to raise speed (limited by commutation and saturation), armature control varies terminal or armature resistance to lower speed, and voltage control (Ward-Leonard) gives smooth wide-range control.

**Exam tip:** Draw the characteristic shapes (shunt flat, series hyperbolic) and label the axes; questions often ask for sketch and explanation.

## Starting, braking and testing
At start Eb = 0, so Ia = V/Ra is dangerously large; a 3-point starter inserts external resistance that is cut out as speed builds, with a no-volt release (holds the handle while field current is present) and an overload release. Braking methods: regenerative (Eb > V, energy returned to supply), dynamic (armature disconnected and closed through a resistor) and plugging (armature or field reversed; severe current, so protective resistance is needed).

Testing: Swinburne's test runs the machine at no load to find constant losses; efficiency is then predicted at any load from the losses. Hopkinson's test puts two identical machines back to back (one motor, one generator), so the supply provides only the losses; it is accurate at full load. The retardation test measures no-load rotational losses from the rate of deceleration; separation of losses varies field current and speed to split core, friction and windage.

**Exam tip:** Swinburne's cannot be used on series motors because they cannot run light; remember the assumption that constant losses do not change with load.

## Quick self-check
1. Why is a series motor never started unloaded? Its speed at low load can rise to a destructive value.
2. What protects a starter if the field fails? The no-volt release.
3. Which test is most accurate at full load? Hopkinson's back-to-back test.
