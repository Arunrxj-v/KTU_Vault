# Plc And Scada (RAT393) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Module 4 explains SCADA (supervisory control and data acquisition): the architecture that collects field data from PLCs and RTUs, presents it to operators, stores history and raises alarms, and the communication and security issues that come with connecting the plant to a network.

## What SCADA does

SCADA is a software system that supervises a distributed process. It acquires measurements from remote stations, allows an operator to send commands, displays the plant state graphically, logs data, and generates alarms and reports. It does not normally close fast control loops itself; the PLC or RTU at each station does that, while SCADA supervises at a slower rate.

## Architecture

- Field instruments and actuators.
- PLCs or remote terminal units (RTUs) at each station, collecting data and executing local logic.
- Communication network (serial, Ethernet, radio, fibre, cellular).
- SCADA server (master terminal unit) that polls the stations and stores data.
- HMI workstations for operators.
- Historian database and report server.
- Engineering workstation for configuration.

Data flows upward as measurements and status, and downward as setpoints and commands. A tag (a named data point) represents each value, with attributes such as address, scale, alarm limits and engineering units.

## HMI, alarms and historian

An HMI shows animated mimics, trends, alarm banners and control dialogs. Alarm handling includes priority, acknowledgment, time-stamping and filtering to avoid alarm flooding. The historian stores time-series data for trends, performance calculations and regulatory reporting.

## Communication protocols

Common industrial protocols:

- Modbus RTU/TCP: simple master–slave, widely supported.
- DNP3: designed for utilities, with time-stamped events.
- Profibus/Profinet and EtherNet/IP: fieldbus and industrial Ethernet.
- IEC 61850: substation automation.
- OPC UA: vendor-neutral, secure data exchange between SCADA and other systems.

Polling, scan rates and network latency decide how fresh the displayed data is. Redundant networks and servers improve availability.

## DCS versus SCADA

A DCS (distributed control system) is tightly integrated, with controllers, operator stations and engineering tools from one vendor, and is typical of continuous process plants. SCADA is more open and geographically distributed, typical of water, power and oil/gas pipelines. Modern systems increasingly overlap.

## Security

SCADA networks face the same threats as IT but with physical-process consequences. Good practice: network segmentation (zones and conduits), no direct internet exposure, role-based access, patching with vendor approval, backups, audit logs, and staff training. Never test a plant network without authorization.

## Applications

Power generation, transmission and distribution; water and wastewater; oil and gas pipelines; manufacturing lines; traffic control; building management.

**Exam tip:** Draw the hierarchy field → RTU/PLC → network → SCADA server → HMI and label the protocols; then state one function at each level.

## Quick self-check

1. What is the role of an RTU? Answer: to collect field data, run local logic and communicate with the SCADA master.
2. Name two SCADA protocols. Answer: Modbus and DNP3 (also OPC UA, Profibus).
3. Why segment a SCADA network? Answer: to limit the spread of attacks and accidental faults between control zones.
