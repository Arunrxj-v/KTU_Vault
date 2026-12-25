# Industrial Automation (MRT294) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Modern factories are networks of controllers, computers and robots rather than isolated machines. This module covers industrial communication, SCADA and HMI, industrial robots, flexible manufacturing and the move toward Industry 4.0.

## Industrial communication networks

Industrial networks are classified by level:

- **Fieldbus / device level** - Modbus RTU, Profibus DP, CANopen, DeviceNet; deterministic, robust, often RS-485 or CAN physical layers.
- **Control / plant level** - Profinet, EtherNet/IP, EtherCAT, Modbus TCP; Ethernet-based with real-time extensions.
- **Enterprise level** - standard Ethernet, OPC UA, MQTT for cloud/IT integration.

Key ideas:

- **Determinism** - real-time control needs bounded latency, which standard Ethernet does not guarantee; EtherCAT and Profinet IRT add it.
- **OSI model** - fieldbuses often implement only layers 1, 2 and 7.
- **Master/slave** (Modbus) versus producer/consumer or token models.
- **OPC UA** provides secure, platform-independent data exchange and information models - a bridge between OT and IT.

**Exam tip:** Be able to explain Modbus addressing (slave ID, function code, register, CRC) as a concrete example.

## SCADA and HMI

**SCADA** (Supervisory Control and Data Acquisition) collects data from remote RTUs/PLCs and lets operators monitor and command a plant.

Typical SCADA architecture:

1. **Field devices** - sensors, actuators, PLCs, RTUs.
2. **Communication** - wired or wireless (leased line, radio, cellular).
3. **SCADA server** - data acquisition, alarms, historians, tag database.
4. **Client/HMI** - graphical screens, trends, alarm lists, reports.

**HMI** (Human-Machine Interface) is the local operator panel - touch screen or PC - showing process graphics, alarms and recipes. Good HMI design follows alarm rationalisation, clear colour coding and minimal navigation depth.

## Industrial robots

A robot is a programmable, multi-axis manipulator. Common types:

- **Articulated arm** - 6 axes, versatile welding/handling.
- **SCARA** - fast horizontal assembly.
- **Delta** - very fast pick-and-place.
- **Cartesian/gantry** - large work envelopes.
- **Collaborative robot (cobot)** - force-limited and safe beside humans.

Key specifications: payload, reach, repeatability (typically ±0.02-0.1 mm), speed and degrees of freedom. Robot programming may be teach-pendant, lead-through or offline (simulation-based).

## Flexible manufacturing and CIM

A **flexible manufacturing system (FMS)** combines CNC machines, robots, automated guided vehicles and a central control computer to process a variety of parts with minimal changeover. **Computer-integrated manufacturing (CIM)** links design (CAD), planning (CAM/CAPP), production and business systems into one information flow.

Benefits: small batch sizes become economical, less work-in-progress, fast changeover. Challenges: high software complexity, capital cost and the need for standardised data.

## Industry 4.0

Industry 4.0 describes connected, data-driven manufacturing: IIoT sensors, edge computing, digital twins, predictive maintenance, additive manufacturing and AI-based optimisation. The key enablers are cheap sensing, open protocols (OPC UA, MQTT), cloud/edge analytics and cybersecurity. Because OT systems were not designed with security in mind, network segmentation and defence in depth are essential.

## Quick self-check

1. Why is standard Ethernet not sufficient for real-time control?
Answer: It has non-deterministic latency and collisions/queuing; real-time variants such as EtherCAT or Profinet IRT bound the cycle time.
2. What are the main components of a SCADA system?
Answer: Field devices/RTUs/PLCs, communication network, SCADA server (tags, alarms, historian), and HMI clients.
3. Define FMS.
Answer: A computer-controlled manufacturing system that handles a variety of parts with minimal changeover, using CNC machines, robots, material handling and central scheduling.
