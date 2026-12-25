# Autotronics (MR407) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview

Modern vehicles are distributed computing systems. This module describes the in-vehicle communication buses that connect ECUs, the diagnostic services that keep vehicles serviceable, and the software architecture that coordinates embedded control safely.

## In-vehicle communication networks

- **CAN (Controller Area Network):** a multi-master, differential bus (CAN-H/CAN-L) with priority-based arbitration; data rates typically 125 kbit/s-1 Mbit/s for powertrain, and CAN-FD for higher payloads. Messages carry an identifier, not sender addresses, so several ECUs can consume the same data.
- **LIN (Local Interconnect Network):** a low-cost single-wire master-slave bus for switches, mirrors and seat control.
- **FlexRay:** time-triggered and deterministic, used for safety-critical chassis and drive-by-wire applications.
- **Automotive Ethernet:** high bandwidth for cameras, infotainment and ADAS domain controllers.
- **Wireless:** Bluetooth, Wi-Fi and V2X (DSRC/C-V2X) extend connectivity beyond the vehicle.

**Key idea:** different buses trade cost, bandwidth, determinism and fault tolerance depending on the domain.

## Diagnostics and OBD-II

On-board diagnostics help technicians and regulators inspect vehicle health.

- The ECU continuously monitors sensors and actuators and stores **diagnostic trouble codes (DTCs)** when a fault is confirmed.
- A **freeze frame** records operating conditions (speed, load, temperature) at the moment of the fault.
- **OBD-II** standardises the diagnostic connector, protocols (e.g. CAN) and PIDs (parameter IDs) so any scan tool can read emissions-relevant data.
- **Scan tools** read codes and live data, actuate components and clear codes after repair.
- Readiness monitors (catalyst, oxygen sensor, EVAP) must pass before an emissions test.

Diagnostics illustrate closed-loop supervision: plausibility checks, rationality tests and circuit tests.

## ECU software architecture and safety

A modern ECU runs layered software:

- **Hardware abstraction / drivers:** direct access to peripherals.
- **Real-time operating system:** schedules tasks with hard deadlines.
- **Application software:** control algorithms such as injection timing.
- **Communication stack:** CAN/LIN/ethernet messaging.

**AUTOSAR** standardises these layers (classic platform for hard real time, adaptive platform for high-performance computing) so software can be reused across suppliers.

Functional safety (ISO 26262) manages risk with ASIL levels, redundancy, watchdogs and fail-safe or fail-operational modes. Security (ISO/SAE 21434) addresses message spoofing, firmware tampering and over-the-air update protection.

## Summary table

| Technology | Typical use | Characteristic |
|---|---|---|
| CAN | Powertrain, body | Multi-master, robust, arbitration |
| LIN | Simple actuators | Low cost, master-slave |
| FlexRay | Chassis, safety | Time-triggered, deterministic |
| Ethernet | ADAS, infotainment | High bandwidth |
| OBD-II | Diagnostics | Standardised access |

## Quick self-check

1. **How does CAN decide who transmits when the bus is busy?** Arbitration by message identifier priority.
2. **What is a DTC?** A diagnostic trouble code stored when a monitored fault is confirmed.
3. **Why is AUTOSAR useful?** It standardises ECU software layers, improving reuse and interoperability.
