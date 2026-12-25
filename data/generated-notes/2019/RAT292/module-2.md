# Sensors And Actuators For Robots (RAT292) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module surveys sensors that measure where a robot is: position, displacement, velocity, and acceleration. These proprioceptive sensors are essential for closed-loop control of every joint.

## Potentiometers and resistive sensors
A potentiometer is a three-terminal variable resistor used as a voltage divider; the wiper voltage indicates position.

- Types: wire-wound, conductive plastic, and cermet.
- Advantages: simple, cheap, absolute output, no electronics needed.
- Disadvantages: wear from sliding contact, limited life, finite resolution, and non-linearity near the ends.
- Used for low-cost joints, throttle pedals, and valve position sensing.

**Exam tip:** Feed the pot from a stable reference voltage - any supply variation appears directly as a position error.

## Encoders
An encoder converts shaft rotation into digital pulses.

- Incremental optical encoder: a slotted disc and two photodetector channels A and B in quadrature; direction is determined by the A-B phase order, and a Z/index channel marks one revolution.
- Resolution with quadrature decoding = 360°/(4N_lines).
- Absolute encoder: Gray-coded or binary code gives the position without homing; single-turn or multi-turn.
- Magnetic and capacitive encoders are more robust than optical ones in dusty environments.
- Velocity is obtained by differentiating position over time (with filtering) or by a tachometer.

**Exam tip:** A 1000-line encoder with quadrature gives 4000 counts/rev, i.e. 0.09° per count.

## Resolvers and synchros
A resolver is a rotary transformer whose secondary windings produce sine and cosine of the shaft angle.

- Excitation at a carrier frequency (usually 400 Hz to 10 kHz).
- Outputs: V_s = V0 sin θ sin ωt, V_c = V0 cos θ sin ωt; a resolver-to-digital converter demodulates them.
- Advantages: absolute, robust to temperature, radiation, and vibration; used in harsh environments and aerospace.
- Synchros are similar but with three outputs at 120° apart, historically used in naval and aircraft systems.

**Exam tip:** Because the resolver is analogue and transformer-coupled, it is essentially immune to dirt and wear - the reason it survives in aerospace.

## Linear displacement sensors
- LVDT (linear variable differential transformer): primary excitation with two secondary windings; the differential amplitude is proportional to displacement. Advantages: high resolution, frictionless, robust; limitations: small range, needs AC excitation.
- Linear encoders: optical or magnetic scale for precise machine-tool axes.
- Laser interferometers: sub-micrometre accuracy for calibration.
- Capacitive and eddy-current sensors: non-contact, high bandwidth, short range.

**Exam tip:** The LVDT output is zero at mid-stroke and reverses phase on either side - a phase-sensitive demodulator is needed.

## Velocity and acceleration sensors
- Tachometer: a DC generator giving a voltage proportional to speed; used for velocity feedback.
- Encoder differentiation: simple but noisy at low speed; observer-based estimation is better.
- Accelerometer: a seismic mass on a piezo-electric element produces charge proportional to acceleration; high natural frequency means wide bandwidth. Used for vibration monitoring, tilt estimation, and inertial navigation.
- Gyroscopes: measure angular rate (MEMS, fibre-optic, ring-laser).
- IMU: accelerometer + gyroscope (+ magnetometer) with sensor fusion for attitude estimation.

**Exam tip:** Accelerometers cannot distinguish gravity from acceleration - the measurement includes the gravity component.

## Quick self-check
1. How is direction determined in an incremental encoder? - From the phase order of channels A and B.
2. What is the LVDT output at mid-stroke? - Zero volts.
3. Why do accelerometers have a high natural frequency? - To keep their operating range well below resonance, giving a flat response.
