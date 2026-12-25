# INTERNET OF THINGS (ECT458) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 covers what happens to IoT data after it is sensed: where it is stored on constrained hardware, how cloud platforms host and process it, and how analytics turns it into useful information.

## Storage technologies for IoT hardware
- **Volatile memory:** loses content when power is removed, e.g. **DRAM** (fast, high density, needs refresh) and SRAM (cache/working memory). DRAM is used as temporary buffer for sensor data and stacks.
- **Non-volatile memory:** retains data without power, e.g. flash.
  - **Embedded (MTP/OTP):** multiple-time programmable or one-time programmable cells, used for small configuration data and keys.
  - **External flash (NAND/NOR):** NOR for code and random access, NAND for high-density bulk data at lower cost.
  - **eflash (embedded flash):** on-chip flash in microcontrollers for firmware and logs.
  - **UFS (Universal Flash Storage):** high-performance flash for gateways and phones.
  - **eMMC (embedded MultiMediaCard):** managed flash for embedded Linux devices.
- **Trade-offs:** speed, endurance, cost, density, power and write granularity. Log-structured and wear-levelling schemes extend flash life.

**Exam tip:** match each technology to a role (working memory vs code storage vs bulk data) rather than memorising a list.

## Cloud and IoT
Cloud computing provides on-demand, elastic compute, storage and services over a network, so devices can stay simple while processing happens remotely.

**Cloud architecture:** typically front-end clients, back-end services, storage, compute and networking, plus security and management layers; service models sit on top.

## Service models
- **SaaS (Software as a Service):** ready-to-use applications over the internet (e.g. IoT dashboards). Consumer manages only their data.
- **PaaS (Platform as a Service):** a managed platform for developing and running applications (e.g. IoT device registries, message brokers, analytics). Consumer manages applications, not the platform.
- **IaaS (Infrastructure as a Service):** virtual machines, networks and storage on demand. Consumer manages the OS and everything above.

**Advantages of cloud:** elasticity, pay-per-use, global reach, managed security and reliability, no upfront capital cost, and fast integration with analytics and AI services.

## Commercial IoT platforms
- **Microsoft Azure IoT Suite:** IoT Hub for device connectivity and management, device provisioning, edge capabilities, plus analytics services.
- **Google Cloud IoT Platform:** device registry, MQTT bridge, integration with BigQuery and dataflow analytics (note the service has evolved over time).
- **IBM Watson IoT Platform:** device registration, MQTT messaging, visualisation and Watson analytics.

## IoT analytics
Analytics processes IoT data at different levels:

- **Descriptive:** monitoring dashboards and summaries of what happened.
- **Diagnostic:** root-cause analysis of anomalies.
- **Predictive:** models that forecast failures or demand.
- **Prescriptive:** recommend actions.

Processing happens at the **edge** (fast, local, bandwidth-saving) or in the **cloud** (large-scale storage and machine learning). Streaming pipelines, time-series databases and visualisation tools are typical components.

## Quick self-check
1. *Why is NAND flash preferred for bulk IoT data storage?* It offers high density and low cost per bit, though with block-erase and limited endurance.
2. *Which cloud model gives a ready-made IoT dashboard?* SaaS, since the application is fully managed.
3. *What is the difference between edge and cloud analytics?* Edge analytics runs near the device for low latency and bandwidth savings; cloud analytics handles large-scale storage and machine learning.
