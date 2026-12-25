# Process Automation (IC403) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with actuation and with the computer systems that supervise a plant. It covers flow control valves, hydraulic and pneumatic systems, higher-level automation, computer-based architectures (DDC, DCS, SCADA), SCADA in process industries, and process safety automation with its levels of protection.

## Flow Control Valves
The control valve is the most common final control element; it adjusts flow by changing its opening.

- **Parts:** actuator (pneumatic diaphragm, piston or electric), valve body, trim (plug and seat), stem and positioner.
- **Types:** globe (fine control), ball and butterfly (high capacity), gate (on/off), plug and diaphragm.
- **Inherent characteristics:** linear, equal percentage, quick opening.
- **Sizing:** `Q = Cv·√(ΔP/G)` in common US units; select for the range of pressure drop, not only maximum flow.
- **Fail-safe:** air-to-open (fails closed) or air-to-close (fails open), chosen from process safety.
- Watch for cavitation, flashing, choked flow, dead band and limited rangeability.

**Exam tip:** Use equal-percentage trim when pressure drop varies widely and linear trim when it is nearly constant; always mention fail-safe action.

## Hydraulic Control Systems
These systems use pressurised liquid (usually oil) to transmit force and motion.

- **Components:** power pack (pump, reservoir, relief valve, filter), directional/pressure/flow valves, actuators (cylinder, hydraulic motor) and accumulators.
- **Advantages:** very high power density, stiff and precise positioning, good for heavy loads.
- **Disadvantages:** leakage, contamination sensitivity, fire risk, cost and maintenance.
- **Applications:** presses, turbine governors, construction machinery, servo drives and heavy valves.

**Exam tip:** When comparing with pneumatics, give at least three criteria: force, precision/stiffness, cleanliness, cost and response.

## Pneumatic Control Systems
Pneumatic systems use compressed air.

- **Components:** compressor, dryer, filter-regulator-lubricator (FRL), directional valves (3/2, 5/2), actuators (diaphragm, cylinder), positioner, nozzle-flapper.
- **Advantages:** cheap, clean, inherently safe in explosive atmospheres, simple and fast.
- **Disadvantages:** air is compressible (less stiff positioning), limited force, noisy, and needs drying and filtering.
- **Applications:** valve actuation, packaging, clamping, on/off machine functions.

**Exam tip:** Pneumatic actuation dominates control valves because of its simplicity and spring-return fail-safe behaviour.

## Higher-Level Automation Systems
Above the control layer sit systems that manage production rather than a single loop.

- **MES:** scheduling, work orders, OEE, traceability and quality.
- **ERP:** purchasing, inventory, sales and finance.
- **Others:** LIMS, warehouse management, maintenance (CMMS), APC/optimisation, digital twins and cloud/IIoT platforms.
- Their value is integration: planning data reach the shop floor and production data return to management.

**Exam tip:** Remember the order field → control → SCADA → MES → ERP, and know one function of each.

## Computer-Based Industrial Automation: DDC, DCS and SCADA
- **DDC (Direct Digital Control):** a computer directly executes the loops, sampling inputs and calculating outputs. Flexible and cheap, but often centralised, so one failure can stop many loops.
- **DCS (Distributed Control System):** autonomous controllers distributed around the plant, joined by a data highway to operator stations and an engineering workstation. Redundant, integrated, reliable and costly.
- **SCADA:** supervisory control over PLCs/RTUs with HMI, historian, alarms and telemetry, spanning wide geographic areas.
- Typical uses: DCS for large continuous plants, SCADA for utilities, pipelines and water, PLC + SCADA for discrete and batch plants.

**Exam tip:** A DCS vs SCADA answer usually turns on geography, architecture and industry; a DDC answer must stress that the computer itself closes the loop.

## SCADA for Process Industries
SCADA acquires field data and supervises remote or distributed processes.

- **Architecture:** field devices → PLC/RTU → communication network → SCADA server → HMI, historian and alarm server.
- **Functions:** data acquisition, supervisory set-points, alarm management, trending, reporting and remote control.
- **Protocols:** Modbus, DNP3, OPC UA and industrial Ethernet.
- **Security:** segmentation, firewalls, role-based access and the IEC 62443 framework.

**Exam tip:** Draw the block diagram (RTU → communication → server → HMI/historian) and list three HMI functions.

## Process Safety Automation: Levels of Process Safety and Control
Safety is built from independent layers of protection.

- **Layers:** inherent process design, the basic process control system (BPCS), alarms and operator response, the safety instrumented system (SIS), physical mitigation (relief valves, dikes) and emergency response.
- **BPCS** controls the process; the **SIS** independently brings it to a safe state using its own sensors, logic and final elements.
- **SIL** (safety integrity level) 1–4 expresses the reliability of a safety function. Average probability of failure on demand: SIL 1 = 10⁻¹–10⁻², SIL 2 = 10⁻²–10⁻³, SIL 3 = 10⁻³–10⁻⁴, SIL 4 = 10⁻⁴–10⁻⁵.
- LOPA and risk graphs determine the SIL; interlocks and emergency shutdown (ESD) implement it.

**Exam tip:** Never say the SIS controls the process: the SIS protects it by moving to a safe state. Emphasise independence from the BPCS.

## Quick self-check
1. Which valve characteristic is preferred when pressure drop varies widely?
   Answer: Equal percentage.
2. What does SIL mean?
   Answer: Safety Integrity Level, a 1–4 measure of safety-function reliability.
3. In a DCS, where does loop control reside?
   Answer: In distributed controllers on the data highway, not in one central computer.
