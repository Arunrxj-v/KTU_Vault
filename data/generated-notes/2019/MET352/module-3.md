# AUTOMOBILE ENGINEERING (MET352) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the driveline and steering: clutch construction and torque capacity, gearboxes and automatic transmissions, propeller shaft, differential and rear axle, Ackermann steering and steering geometry, and chassis frames.

## Clutch
The clutch connects and disconnects the engine and transmission, transmits torque smoothly, and dampens torsional vibrations. The general arrangement is: flywheel - clutch disc (friction lining) - pressure plate - release bearing - release lever - pedal.

**Friction clutch principle:** the clamp load `W` presses the friction faces together, and torque capacity is
`T = mu * W * n * Rm`,
where `mu` is the coefficient of friction, `n` the number of friction faces and `Rm` the mean radius of the lining. For a single-plate clutch there are two friction faces (`n = 2`), one on each side of the disc.
*Example:* `mu = 0.3`, `W = 4000 N`, `Rm = 0.15 m`, `n = 2` gives `T = 0.3*4000*2*0.15 = 360 Nm`.

**Single versus multi-plate:** a multi-plate clutch packs several discs to transmit more torque in a smaller space (motorcycles, racing, wet clutches in automatics).
**Exam tip:** Practise the numerical - most papers give `mu`, clamp load and lining radii.

## Gear box
**Necessity of gear ratios:** an engine produces useful power only in a narrow speed range, while road speed varies widely; gears match engine speed to load and speed, multiply torque at low speed, and provide reverse and neutral. The gear ratio is `i = T_out/T_in = N_in/N_out`, and the overall ratio includes the final drive.

- **Synchromesh gearbox:** a blocker ring brings the gear and sleeve to the same speed before dog engagement, avoiding clash.
- **Planetary gears:** sun gear, planet carrier and ring gear; used in automatic transmissions and overdrives.
- **Overdrive:** a ratio below 1, lowering engine speed during cruising.
- **Automatic transmissions:** AMT (automated manual), CVT (belt-and-pulley continuously variable), DCT (dual clutch), and torque converter (fluid coupling with stator) based automatics.

## Drive to wheels
- **Propeller shaft and universal joints:** transmit torque from the gearbox to the axle over varying angles and distances; Hooke joints cause cyclic speed variation, overcome by phasing joints, and a slip joint accommodates suspension travel.
- **Differential:** bevel or planetary gear set that splits torque to the wheels while allowing them to rotate at different speeds in a turn; it also provides the final drive ratio. Limited-slip differentials improve traction.
- **Rear axle:** axle shafts, housing, bearings and hubs; front-wheel-drive cars use a transaxle instead.

## Steering
**Ackermann steering mechanism:** in a turn the inner wheel steers more than the outer wheel because both should roll without side slip. Ideal geometry satisfies `cot(delta_o) - cot(delta_i) = w/L`, where `w` is the track and `L` the wheelbase; the trapezoidal linkage approximates this.

**Steering geometry:**
- **Camber:** inward/outward tilt of the wheel plane from vertical.
- **King pin inclination (KPI):** tilt of the steering axis in the front view; with camber it forms the **included angle**.
- **Caster:** tilt of the steering axis in the side view - gives self-centring.
- **Toe-in / toe-out:** wheels pointing slightly toward or away from each other to offset rolling effects.

**Steering gears:** rack and pinion, worm and sector, recirculating ball. **Power steering** is hydraulic or electric (EPS). Links include tie rods, drag links and the stub axle, together with MacPherson strut or double-wishbone layouts.

## Chassis frames
- **Ladder frame:** two side rails with cross members; strong, simple, used in trucks and SUVs.
- **Backbone frame:** central tube with outriggers.
- **Monocoque (unibody):** the body shell is the structure; lighter and stiffer, standard in passenger cars.

## Quick self-check
1. Write the torque capacity formula for a friction clutch. Answer: `T = mu*W*n*Rm`.
2. What does a differential do? Answer: It transmits torque to the wheels while allowing them to rotate at different speeds in a turn.
3. What is caster and why is it used? Answer: Tilt of the steering axis in side view; it provides self-centring of the steering.
