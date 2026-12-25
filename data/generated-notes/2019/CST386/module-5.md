# Wireless Networks And Iot Applications (CST386) - Module 5

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module examines the commercial side of IoT: business models and processes, how value is created and captured, the cloud platform-as-a-service offerings that host IoT solutions, and four representative case studies (smart home, environment, healthcare, agriculture).

## Business Models and Processes using IoT
A business model describes how an organisation creates, delivers and captures value. IoT shifts companies from selling products to selling outcomes and services:
- **Product-as-a-service:** sell a capability (lighting, cooling, mobility) with the device retained and maintained by the vendor.
- **Subscription/recurring revenue:** monitoring, analytics or content services on top of hardware.
- **Pay-per-use:** charge by consumption (machine hours, data volume).
- **Data monetisation:** sell insights or benchmarking (with privacy and consent safeguards).
- **Platform/marketplace:** connect device makers and users, taking a fee.
- **Freemium:** basic app free, advanced analytics paid.
IoT-enabled processes include remote monitoring, predictive maintenance, automated reordering of consumables, dynamic pricing, and digital-twin simulation for planning. Challenges: security and privacy, interoperability, upfront hardware cost, long device lifecycles, and regulation.

## Value Creation in the Internet of Things
Value comes from better decisions and automation:
- **Efficiency:** lower energy, maintenance and downtime costs (predictive maintenance).
- **New revenue:** services and insights that were impossible without connectivity.
- **Customer experience:** personalisation, convenience, proactive support.
- **Safety and compliance:** monitoring and alerts in hazardous or regulated settings.
The **value chain** spans device makers, connectivity providers, cloud platforms, application developers, integrators and end users. Value capture depends on where data and customer relationships sit. A useful frame is the value proposition (what is improved), value creation (how it is produced) and value capture (how the firm earns). IoT projects should start from a business problem, not from the technology.

## Cloud PaaS for IoT
Platform-as-a-Service supplies a ready environment - device registry, messaging, storage, rules, dashboards, APIs - so developers focus on applications.
- **Xively:** early IoT data platform with feeds/channels and HTTP APIs; later discontinued (acquired by Google). Its REST-style device-data model influenced later platforms.
- **Nimbits:** open-source sensor data historian with charts, rules and APIs; runs on Java/Google App Engine style infrastructure.
- **IBM Bluemix** (now IBM Cloud): PaaS with the Watson IoT Platform - device management, MQTT ingestion, analytics, blockchain and AI services.
- **Cisco IoT** (Jasper Control Center): connectivity management for cellular fleets - SIM lifecycle, billing, diagnostics.
- **AWS IoT:** device shadow, MQTT/HTTP ingestion, rules engine, Lambda processing, S3/TimeStream storage, SageMaker integration, Greengrass at the edge, and strong identity/security (X.509, policies).
- **TCS Connected AWS Platform:** an Indian systems-integrator offering built on AWS IoT for connected products, with devices, connectivity, analytics and dashboards for industrial customers.
Selection criteria: protocol support, scalability, security, edge capabilities, lock-in, cost and ecosystem.

## Case Study - Smart Home
Sensors (motion, door, temperature) and actuators (lights, locks, thermostats) connect through hubs/gateways (Zigbee, Z-Wave, Wi-Fi) to a cloud app. Benefits: convenience, energy savings, security alerts, automation rules. Challenges: interoperability, privacy, and secure updates. Example: a thermostat learns occupancy patterns and cuts heating when nobody is home.

## Case Study - Smart Environment
Air-quality stations, water-level sensors and weather nodes feed a city dashboard. Uses: pollution alerts, flood warning, irrigation control, wildfire detection. Value: evidence for policy and early warnings; challenges: sensor calibration, power and communications in remote areas, long deployment life. LoRaWAN/NB-IoT are typical connectivity choices.

## Case Study - Smart Healthcare
Wearables measure heart rate, SpO2, activity and glucose; hospital assets are tracked; medication dispensers remind patients. Remote patient monitoring can cut readmissions and extend care to rural areas. Critical requirements: data privacy (health records), reliability, clinical validation, and regulation of medical devices. Example: an ECG patch streams to a cloud service that flags arrhythmia for a clinician.

## Case Study - Smart Agriculture
Soil-moisture probes, weather stations, drones and livestock trackers support precision farming. Applications: automated irrigation (save water), fertiliser optimisation, pest detection from images, cold-chain monitoring. Connectivity is often long-range and low-power (LoRaWAN, NB-IoT) because fields are remote; solar power is common. Benefits: yield and cost; barriers: device cost, ruggedness, farmer training, and data ownership.
**Exam tip:** For any case study, structure the answer as problem -> devices/connectivity -> platform/analytics -> benefits -> challenges.

## Quick self-check
1. *What is product-as-a-service?* - The vendor retains the product and sells the outcome/capability as a recurring service instead of a one-off sale.
2. *Name two platforms used for IoT data and their role.* - AWS IoT provides ingestion, rules, storage and device management; Xively was an early feed-based sensor data platform.
3. *What connectivity suits remote agricultural sensors and why?* - LoRaWAN/NB-IoT, because they offer long range and low power for infrequent small payloads.
