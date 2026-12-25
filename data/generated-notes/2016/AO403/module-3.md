# Aircraft Systems and Instruments (AO403) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the instruments that tell the pilot how the aircraft is moving through the air and where it is pointing: the pitot-static family (altimeter, airspeed indicator, vertical speed indicator), gyroscopic instruments (attitude indicator, turn-and-bank, directional gyro), plus the accelerometer, Mach meter and magnetic compasses.

## The pitot-static system
A pitot tube faces into the airflow and senses total pressure p_t = p_s + ½ρV²; static ports sense static pressure p_s. The difference, the dynamic pressure q = ½ρV², drives the airspeed indicator, while p_s alone drives the altimeter and vertical speed indicator.

Key points: the system must be leak-free with alternate static sources; a blocked pitot (with unblocked static) makes the ASI behave like an altimeter; a blocked static port causes ASI/altimeter/VSI errors. Pitot heat prevents icing.

**Exam tip:** "what happens if the pitot/static is blocked?" is a classic 9-mark question - reason from q = p_t − p_s.

## Altimeters
The altimeter is an aneroid capsule inside a sealed case connected to the static source; capsule deflection drives a linkage to the pointers via a calibrated scale. Types: simple (3-pointer), sensitive (with Kollsman barometric setting), servo/pneumatic, and radar (radio) altimeters for absolute height above ground.

Key points: indicated altitude is corrected for pressure setting; QNH gives height above mean sea level, QFE height above the airfield; "altimeter setting" errors are the classic source of altimetry incidents (trapped static, cold temperature, wrong QNH).

## Airspeed indicator
The ASI compares total (pitot) and static pressure with a differential capsule. Scales show IAS, and markings give V_S, V_FE, V_NE etc. TAS = IAS corrected for density, position and compressibility errors.

Key points: IAS is what matters for lift and structural limits; TAS matters for navigation; ground speed comes from navigation systems.

## Vertical speed indicator (VSI)
The VSI measures the rate of change of static pressure. A capsule connected to the static line is inside a case also fed by the static line through a calibrated leak; the pressure difference between capsule and case is proportional to climb/descent rate. Instantaneous VSI or IVSI versions use an accelerometer pump for immediate response.

Key points: it lags, especially in the standard VSI; it reads zero in level flight only after the lag settles.

## Gyroscope - properties
A gyroscope is a spinning rotor. Two properties are exploited:

- **Rigidity in space** (gyroscopic inertia): the spin axis stays fixed in inertial space - used by the attitude indicator and heading indicator.
- **Precession:** an applied torque produces motion at 90° to it - used by the turn indicator and rate gyros.

Key points: rate gyros are deliberately precessed to measure turn rate; attitude gyros are erected to gravity (vacuum-driven air jets or electrically) so they can be free gyros in roll/pitch.

## Gyro horizon (attitude indicator)
Shows pitch and bank as a miniature aircraft against a moving horizon bar, using a vertical gyro (erected to local vertical). It is the primary attitude instrument in instrument flight; it can tumble and needs caging after aerobatics, and vacuum failure makes it unreliable.

## Turn and bank indicator
The turn indicator is a rate gyro whose precession against a calibrated spring shows rate of turn (needle); the slip indicator is an inclinometer ball showing coordination (ball centred = coordinated flight). The turn coordinator adds a canted gyro showing roll rate as well. Standard rate turn = 3°/s (2-minute turn), marked at the turn rate of 180° per minute.

Key points: needle shows turn rate, ball shows slip/skid; "step on the ball" is the corrective action.

## Directional gyroscope
A directional gyro (heading indicator) is a horizontal-axis gyro free to rotate about the vertical axis, showing heading against a card. Because it drifts (apparent precession from Earth's rotation, transport wander and real drift), it must be set periodically to the magnetic compass.

## Accelerometer, Mach meter
**Accelerometer:** measures acceleration (load factor n = a/g) along an axis using a mass on a spring/force transducer; used for stall warning, structural load monitoring and autopilot feedback.

**Mach meter:** combines the pressure altitude (static) and the dynamic pressure to display M = V/a; the calculation uses the pressure ratio p_t/p_s. It warns of the critical Mach number for buffet and overspeed.

Key points: at high altitude the same IAS corresponds to a much higher Mach number - hence the Mach meter.

## Direct reading and remote reading magnetic compass
**Direct reading:** a magnetic needle/compass card floating in liquid, aligned with the horizontal component of Earth's field; simple and independent of power, but suffers turning errors (N/S), acceleration errors (E/W), oscillation and dip.

**Remote reading (flux valve) systems:** a flux valve (detector) mounted away from magnetic disturbances senses the field, sends signals to a gyro-stabilised indicator (or a slave amplifier), giving a drift-free, stable display corrected for aircraft attitude. Errors: installation, electrical, and magnetic anomalies.

**Exam tip:** compare direct vs remote compass (turning/acceleration errors vs stability/power dependence) - a common comparison question.

## Quick self-check
1. What pressures does the ASI compare? - Pitot (total) pressure against static pressure - the difference is dynamic pressure.
2. Which gyroscopic property does the turn indicator use? - Precession, driven by turn rate against a spring.
3. What is the Mach meter's basic input? - The ratio of total to static pressure (combined with altitude), giving M = V/a.
