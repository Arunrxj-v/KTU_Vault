# Process Automation (IC403) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces industrial automation from the bottom up: what automation is, how automation systems are architected, how measurements are characterised, and how far a plant can be automated. It also covers flow lines and transfer mechanisms, data acquisition, and the PLC with its main functions.

## Introduction to Automation
Automation is the use of instruments, control devices and computers to operate a process with little or no direct human intervention. It replaces repetitive, hazardous or precision-limited manual actions with a programmed measure–decide–act sequence.

- Every loop has a sensor, a controller and a final control element.
- Benefits: consistent quality, higher throughput, safety and better data.
- Concerns: capital, skilled maintenance, reliability and cybersecurity.

**Exam tip:** Define automation through its three basic elements (measurement, decision, actuation); a one-line definition rarely earns full marks.

## Architecture of Industrial Automation Systems
Automation is usually drawn as a five-level pyramid.

- **Field level:** sensors, transmitters, actuators and valves.
- **Control level:** PLCs, DCS controllers and relays.
- **Supervisory level:** SCADA/HMI, alarms and trends.
- **Management (MES) level:** scheduling, quality and production tracking.
- **Enterprise (ERP) level:** planning, purchasing, inventory and sales.

Data flows upward as information and downward as set-points and commands, separated by networks and time scales from milliseconds to days.

**Exam tip:** Sketch the pyramid with one device labelled per level; questions often ask for the levels in order.

## Measurement System Characteristics
A measurement system converts a physical variable into a usable signal, described by static and dynamic characteristics.

- **Static:** range, span, accuracy, precision, sensitivity, resolution, linearity, hysteresis, dead band, drift and threshold.
- **Dynamic:** speed of response, time constant, dead time, damping ratio and bandwidth.
- **Example:** a 4–20 mA transmitter over 0–200 °C has a 200 °C span and 12.5 °C/mA, so 12 mA means 100 °C.

Accuracy is agreement with the true value; precision is repeatability. A reading can be precise without being accurate.

**Exam tip:** Expect distinctions between accuracy and precision, and between hysteresis and dead band.

## Levels of Automation
- **Manual:** the operator performs and decides.
- **Mechanised:** tools supply power, but the operator still controls.
- **Semi-automatic:** the machine runs the sequence; the operator loads or supervises.
- **Automatic:** the machine runs the sequence with occasional intervention.
- **Fully automatic / computer integrated:** the system also monitors and optimises itself.

A second classification is by production strategy: **fixed** (high volume, one product), **programmable** (batch, reconfigured by program) and **flexible** (product variants with little changeover).

**Exam tip:** Use fixed/programmable/flexible for automation *types* and the manual-to-automatic ladder for automation *levels*.

## Automated Flow Lines and Transfer Mechanisms
An automated flow line is a fixed sequence of workstations linked by a transfer system.

- **Transfer mechanisms:** belt, roller and chain conveyors, rotary indexing tables, walking-beam and lift-and-carry units, pick-and-place units, shuttle and pallet systems.
- **Synchronous lines** move all parts together, so the slowest station limits the rate; **asynchronous lines** allow buffers and independent cycles.
- Buffers, starved/blocked stations and transfer time determine efficiency, and transfer accuracy limits station accuracy.

**Exam tip:** Line rate is set by the bottleneck station plus transfer time, not by the average station.

## Data Acquisition and Management
Data acquisition (DAQ) collects process signals and converts them into digital information.

- **Chain:** sensor → signal conditioning (amplify, filter, isolate) → multiplexer → ADC → controller or computer.
- Key settings: sampling rate (Nyquist: above twice the highest signal frequency), resolution in bits, input range and anti-alias filtering.
- **Management:** timestamping, scaling, calibration, cleaning, logs and historians, and secure access such as OPC UA.

**Exam tip:** A 12-bit ADC over 0–10 V gives 10/4096 ≈ 2.44 mV resolution; be ready to compute it.

## Introduction to PLC and PLC Functions
A PLC (programmable logic controller) is an industrial computer that reads inputs, executes a stored program and drives outputs.

- **Hardware:** CPU, power supply, digital/analog I/O modules (relay, transistor, TRIAC outputs), communication modules and programming device.
- **Scan cycle:** input scan → program execution → output update → housekeeping, repeated continuously; scan time sets the shortest detectable pulse.
- **Functions:** ladder logic, timers and counters, arithmetic and comparison, PID, sequencers and shift registers, communication (Modbus, EtherNet/IP, PROFINET), data logging and HMI interfacing.
- Ladder logic runs left to right, top to bottom, rung by rung.

**Exam tip:** Draw the scan cycle and explain that a pulse shorter than one scan may be missed.

## Quick self-check
1. Which automation level runs the sequence but still needs an operator to load parts?
   Answer: Semi-automatic.
2. Accuracy versus precision?
   Answer: Accuracy is closeness to the true value; precision is repeatability.
3. Three phases of the PLC scan cycle?
   Answer: Input scan, program execution, output update.
