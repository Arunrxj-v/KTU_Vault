# Plc And Data Acquisition Systems (MR305) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the operator and supervisory layers above the PLC: human-machine interfaces (HMI), SCADA systems, PLC-to-PC communication and the distinction between supervisory control and direct digital control.

## HMI - need and types
An **HMI** (human-machine interface) lets an operator observe and command a machine or process: viewing values and trends, changing setpoints and recipes, acknowledging alarms and logging data. Without an HMI the operator must watch lamps and pushbuttons, which is slow and unsafe for complex processes.

**Types:** text/graphic operator panels; touch-screen panels; PC-based HMI software; SCADA clients; web/mobile HMI. An **alarm** is an indication that a process variable or condition is abnormal (high level, over-temperature, communication failure); in the PLC an alarm is a bit or comparison result that the HMI displays and logs with time stamps.

**Past KTU question:** What is the need of HMI?
**Past KTU question:** Explain different types of HMI.
**Past KTU question:** What is the need for HMI system? What is alarm in PLC?
**Past KTU question:** What is meant by human machine interface?

## SCADA system and architecture
**SCADA** (Supervisory Control and Data Acquisition) is a system that gathers field data and lets an operator supervise distributed processes. Its architecture:
- **Field level:** sensors, actuators and controllers (PLCs, RTUs).
- **Communication level:** industrial networks (Ethernet/TCP-IP, Modbus, Profibus, radio, cellular).
- **Supervisory level:** SCADA server with a tag database, alarm server, historian and report generator.
- **Client level:** operator HMI workstations, engineering station and remote clients.

**Working:** the server polls the field devices cyclically, stores values in tags, evaluates alarms and trends, refreshes the displays, and sends operator commands (setpoints, start/stop) back to the controllers. The historian keeps time-stamped data for analysis.

**Past KTU question:** Explain SCADA system and its working.
**Past KTU question:** Explain the architecture of SCADA with a neat diagram.

## Connecting a PLC to a PC
Physical options: serial RS-232/RS-485, USB, or Ethernet. Steps: select the matching port and cable, set the protocol and address, configure the driver in the PC software, and test communication by uploading/downloading the program.

Common **protocols:** Modbus RTU (serial) and Modbus TCP, Profibus/Profinet, EtherNet/IP, DeviceNet, and OPC UA at the software layer. Protocols define addressing, function codes, data format and error checking.

**Past KTU question:** How PLC can be connected to PC?
**Past KTU question:** Write various steps to connect PLC and computer. Also explain various PLC communication protocols.

## Supervisory control vs direct digital control
- **Supervisory computer control:** the computer (or SCADA) sets setpoints and monitors, while local controllers/PLCs execute the loops. It is safer if the computer fails, and the loop stays local.
- **Direct Digital Control (DDC):** the computer directly computes and outputs the control signal to the valves/actuators for many loops, replacing analog controllers.

**Comparison:** DDC centralizes control (flexible algorithms, easy retuning) but is vulnerable to computer failure and needs real-time reliability; supervisory control distributes the loop work (robust, scalable) but has less direct algorithmic control.

**Past KTU question:** Explain in detail about supervisory computer control and direct digital control. Also compare their features.

## Quick self-check
1. **What does an HMI add over pushbuttons and lamps?** Visualisation, setpoint changes, alarms and data logging.
2. **Which SCADA component stores time-stamped process data?** The historian.
3. **What is the key difference between DDC and supervisory control?** DDC computes the control output directly; supervisory control only sets points for local controllers.
