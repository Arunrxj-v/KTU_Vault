# Aerospace Engineering And Navigation Instrumentation (IC463) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Inertial navigation determines position, velocity and attitude by measuring acceleration and rotation on board, without any external signal. This module covers the sensors, the navigation equations, and the error behaviour that makes inertial systems both indispensable and demanding.

## Accelerometers
An accelerometer measures specific force (acceleration relative to free fall).

- A proof mass on a spring deflects under acceleration; f = ma = kx, so displacement gives acceleration.
- Types: piezoelectric, capacitive MEMS, servo (force-balanced) and pendulous.
- A three-axis set measures the acceleration vector in body axes; gravity must be removed after transforming to the local level frame.

**Exam tip:** An accelerometer at rest measures +1 g upward (specific force), not zero - a common misconception.

## Gyroscopes
Gyroscopes measure angular rate or attitude.

- Mechanical spinning-mass gyros use angular momentum.
- Ring laser gyros (RLG) and fibre-optic gyros (FOG) use the Sagnac effect: two counter-propagating beams accumulate a phase difference proportional to rotation rate.
- MEMS gyros use vibrating structures and the Coriolis effect; they are small and cheap but noisier.
- Rate gyros output angular velocity; rate-integrating types give angle change directly.

**Exam tip:** Sagnac phase shift Δφ = (8πA/λc) Ω for a ring of area A - remember the proportionality to rotation rate.

## Inertial navigation principles
- A stable platform or strapdown configuration provides a reference frame.
- Strapdown systems compute attitude from gyro data, then transform specific force into the navigation frame and integrate: velocity = ∫(a − g) dt, position = ∫velocity dt.
- Schuler tuning (period ≈ 84.4 min) keeps the platform level as the vehicle moves over the earth.
- Initialisation requires precise position, velocity and attitude alignment, often aided by GNSS.

**Exam tip:** Double integration means accelerometer bias causes position error that grows quadratically with time - hence the need for aiding.

## Error sources and aiding
Bias, scale factor error, misalignment, noise and gravity-model errors degrade inertial solutions. Inertial systems are therefore integrated with GNSS, baro-altitude, Doppler velocity or star trackers, usually through a Kalman filter. Ring-laser and fibre-optic gyros have largely replaced mechanical gyros in modern aircraft and launch vehicles.

## Quick self-check
1. What is specific force? - Acceleration measured relative to free fall, including reaction to gravity.
2. Why is Schuler tuning needed? - To keep the inertial platform level as the earth curves beneath the vehicle.
3. Why does position error grow quadratically with time? - Velocity is the integral of acceleration and position is the double integral, so a bias accumulates as ½bt².
