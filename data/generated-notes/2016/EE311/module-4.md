# Electrical Drives & Control For Automation (EE311) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats the three-phase induction motor, the main industrial drive: construction (squirrel cage and slip ring), the rotating magnetic field, torque-slip characteristics, no-load and blocked-rotor tests, circle diagrams and the common starting methods.

## Construction and types
- **Stator:** three-phase winding distributed in slots, fed from a three-phase supply.
- **Squirrel-cage rotor:** bare conducting bars shorted by end rings - robust, cheap, but with high starting current and low starting torque.
- **Slip-ring (wound) rotor:** three-phase winding brought out through slip rings - rotor resistance can be added for starting torque and speed control.

## Rotating magnetic field
Three currents displaced by 120° in three windings displaced by 120° in space produce a resultant flux of constant magnitude rotating at synchronous speed:

**N_s = 120f / P rpm**

This field cuts the rotor conductors, inducing emf and current, and the rotor is dragged along by interaction of the fields (Lenz's law). The rotor always runs below synchronous speed to allow relative motion.

## Slip
**s = (N_s − N)/N_s**, so rotor frequency f_r = sf, and rotor emf per phase = sE₂. At standstill s = 1; at no load s is close to zero.

## Torque-slip characteristics
The torque developed is proportional to rotor input divided by synchronous speed:

**T = (k s E₂² R₂) / (R₂² + (sX₂)²)**

- At low slip T ∝ s (stable region).
- Maximum torque occurs when **R₂ = sX₂** (maximum slip s_m = R₂/X₂).
- Starting torque occurs at s = 1; for a cage motor it is modest but current is 5-8 times rated.
- Adding rotor resistance shifts maximum torque towards standstill (slip-ring motors).
The characteristic is stable on the rising part (below s_m) and unstable beyond it.

## No-load and blocked-rotor tests
- **No-load test:** motor runs freely; input gives magnetising current, friction and windage, and core loss. Yields shunt-branch parameters.
- **Blocked-rotor test:** rotor locked, reduced voltage applied; gives series parameters R₂' and X₂'.
These tests, like the transformer's OC and SC tests, determine the equivalent circuit.

## Circle diagram
The approximate circle diagram is drawn from no-load current, blocked-rotor current and phase angle. It graphically gives line current, power factor, input power, output power, torque and slip at any load, and shows maximum torque and power factor. Maximum output occurs at the point where the tangent to the circle is parallel to the output line.

## Starting methods
- **Direct-on-line (DOL):** simplest; high starting current (5-8 times rated), allowed only for small motors.
- **Auto-transformer starting:** reduced voltage taps (50-80%), starting current reduced with the square of the tap ratio.
- **Star-delta starting:** motor starts in star on a delta-rated winding, reducing phase voltage by √3 and line current to one third; starting torque also falls to one third.
- **Rotor-resistance starting:** for slip-ring motors, inserting rotor resistance raises starting torque and limits current.

**Exam tip:** Remember s = (N_s − N)/N_s and maximum torque at R₂ = sX₂; star-delta reduces both starting current and torque to one third.

## Quick self-check
1. What is synchronous speed for a 4-pole motor at 50 Hz? 120 × 50/4 = 1500 rpm.
2. At what slip is torque maximum? At s = R₂/X₂.
3. Why is a slip-ring motor preferred for high starting torque? External rotor resistance can be added, shifting maximum torque to standstill.
