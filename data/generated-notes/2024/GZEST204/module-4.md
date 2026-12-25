# Basic Electrical & Electronics Engineering (GZEST204) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers electronic instrumentation: the quality of measurements, common sensors and their principles, and an introduction to the Internet of Things with smart-city applications.
## Quality of measurements
- Accuracy: closeness of a reading to the true value.
- Precision: repeatability of readings (agreement among values), independent of accuracy.
- Sensitivity: change in output per unit change in input.
- Resolution: smallest input change that produces a detectable output change.
**Exam tip:** a precise instrument can still be inaccurate when it has a systematic offset.
## Sensors and transducers
A sensor responds to a physical quantity; a transducer converts one form of energy into another (often into an electrical signal).
- Pressure: strain gauge (resistance changes with strain), Bourdon gauge (a curved tube straightens with pressure, mechanically moving a pointer).
- Temperature: RTD (platinum wire, resistance grows with temperature, positive coefficient), thermocouple (Seebeck emf from two dissimilar metals).
- Proximity: capacitive sensor (target changes capacitance), ultrasonic sensor (echo time of sound), accelerometer (proof-mass displacement sensed electrically to measure acceleration).
## Internet of Things (IoT)
IoT connects physical objects with sensing, communication and processing, typically in layers: perception/devices, network, and application/cloud.
- Architecture: sensors/actuators → connectivity (Wi-Fi, LoRa, cellular) → data processing/analytics → user applications.
- An IoT node usually contains a sensor, a microcontroller, a communication module and a power source; edge processing filters data before it is sent to the cloud.
- Smart city examples: street lighting with ambient-light and motion sensing for energy saving; smart parking with occupancy sensors guiding drivers to free spaces.
- In smart street lighting, luminaires dim when no movement is detected and report failures to a central dashboard; in smart parking, magnetometers or ultrasonic sensors publish free-slot information to an app.
- Challenges: security, privacy, interoperability, latency and power constraints.
## Role of instrumentation in these systems
- The measurement chain decides overall quality: a good sensor with poor conditioning still gives a poor reading.
- Digital processing allows calibration, averaging and fault detection that analog systems cannot easily provide.
- Choosing the right sensor depends on range, accuracy, response time, environment and cost.
## Quick self-check
1. Distinguish accuracy from precision. Accuracy is closeness to the true value; precision is repeatability.
2. Which temperature sensor has a positive temperature coefficient? RTD.
3. Name the IoT layers. Perception, network, application.
