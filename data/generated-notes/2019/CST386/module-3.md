# Wireless Networks And Iot Applications (CST386) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with the data side of IoT: how data is organised, acquired and stored, how big-data analytics applies, how cloud platforms provide storage and services, and what sensor and actuator technologies generate the data. It also covers participatory sensing, industrial/automotive IoT, sensor communication protocols and wireless sensor networks.

## Data Acquiring and Storage - Organization of Data
IoT data comes as streams (time-stamped sensor readings), events, logs and media. Organisation choices:
- **Structured** (relational tables with schemas), **semi-structured** (JSON, XML), **unstructured** (images, audio, text).
- **Time-series** stores index by timestamp and device for fast range queries.
- Metadata (device id, location, unit) is separated from raw measurements; retention policies roll old raw data into aggregates.

## Big Data
Big data is characterised by the **Vs**: volume, velocity, variety, veracity and value. IoT is a major producer: many devices, high frequency, heterogeneous formats. Technologies include distributed file systems (HDFS), batch engines (MapReduce, Spark), stream processors (Kafka, Flink), and NoSQL stores (Cassandra, MongoDB, InfluxDB). Analytics ranges from descriptive (dashboards), diagnostic (root cause), predictive (forecasting, anomaly detection) to prescriptive (recommended actions).

## Acquiring Methods, Management Techniques and Storage Technologies
Acquisition: sensors and actuators, gateways, APIs, message brokers (MQTT/AMQP), log shippers, and edge pre-processing (filtering, aggregation, compression) to reduce bandwidth.
Management: schema/registry, quality checks, deduplication, encryption, access control, lifecycle/retention, and governance.
Storage: edge buffers, relational databases for metadata, time-series databases for metrics, object stores (S3-compatible) for media and archives, and data lakes/lakehouses for analytics. Tiering (hot/warm/cold) balances cost and latency.

## Cloud Computing for Data Storage - IoT Cloud Platforms
Cloud computing provides on-demand compute, storage and services with pay-per-use, elasticity and managed operations (IaaS, PaaS, SaaS). IoT platforms offer device registry, ingestion, rules, dashboards and APIs.
- **Xively** (formerly Pachube) was an early IoT data platform: feeds/channels with time-series data and simple HTTP APIs, now discontinued.
- **Nimbits** is an open-source data historian/cloud service for sensor values with rules and charts.
- Other platforms: AWS IoT, Azure IoT Hub, Google Cloud IoT (retired), ThingSpeak, IBM Bluemix/Watson IoT. Typical features: device identity, MQTT/HTTP ingestion, storage, visualization and alerting.

## Sensor Technologies for IoT Devices
A sensor converts a physical quantity (temperature, light, pressure, motion, humidity, gas, current) into an electrical signal. Properties that matter: range, sensitivity, accuracy, resolution, linearity, drift, response time, power and cost. Examples: thermistor/LM35 (temperature), LDR (light), HC-SR04 (ultrasonic distance), DHT11/22 (humidity/temperature), accelerometer, GPS, camera.

## Participatory Sensing
Users' mobile devices act as sensors, voluntarily or implicitly contributing data (traffic, noise, air quality, photos). Issues: privacy, incentive design, data quality and trust, coverage bias. It complements fixed sensor networks.

## Industrial IoT and Automotive IoT
**Industrial IoT (IIoT):** predictive maintenance, machine diagnostics, production optimisation, digital twins, safety - requires reliability, determinism and harsh-environment hardware (often Modbus/OPC-UA, LoRa, 5G). **Automotive IoT:** telematics, fleet tracking, OTA updates, driver assistance, V2X communication - requires functional safety and low latency.

## Actuators for Various Devices
Actuators convert commands into physical action: relays, motors (DC, stepper, servo), solenoids, valves, pumps, LEDs, displays and buzzers. Drivers are needed because a microcontroller pin cannot supply power: transistor/MOSFET stages, H-bridges for direction, and relays for isolation. Feedback control (e.g. PID) closes the loop between sensor and actuator.

## Sensor Data Communication Protocols
- **Wired:** I2C (two-wire, addressed devices), SPI (fast, four-wire), UART (point-to-point), 1-Wire, CAN (automotive), Modbus/RS-485 (industrial).
- **Wireless:** 802.15.4, BLE, Zigbee, Z-Wave, LoRaWAN, NB-IoT, Wi-Fi.
- **Application:** MQTT, CoAP, HTTP. Choice depends on range, data rate, power and topology.

## Wireless Sensor Network Technology
A WSN is a set of sensor nodes with radio, processor and battery that cooperate to monitor an area. Characteristics: constrained energy, self-organization, multi-hop routing, redundancy. Key concerns:
- **Energy:** radio dominates; duty cycling, aggregation and efficient MAC (e.g. 802.15.4, TSCH) are essential.
- **Routing:** LEACH-style clustering, RPL for IP-based meshes.
- **Localization and time synchronisation** support meaningful data.
- **Challenges:** limited bandwidth, node failure, security, deployment cost. Applications: precision agriculture, habitat monitoring, industrial monitoring.
**Exam tip:** Energy/survival-time is the central design constraint of WSNs - explain it with duty cycling and data aggregation.

## Quick self-check
1. *What are the Vs of big data?* - Volume, velocity, variety (plus veracity and value).
2. *Why prefer a time-series database for sensor data?* - It indexes by timestamp and device, giving fast range queries and efficient compression of metrics.
3. *What is the difference between a sensor and an actuator?* - A sensor converts a physical quantity into a signal (input), while an actuator converts a signal into physical action (output).
