# Process Automation (IC403) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from understanding a process to controlling it. It covers process flows and mapping, the steps of automating a process industry and the PDCA cycle, then introduces automatic control: P-I-D control and tuning, feed-forward and ratio control, and sequence control.

## Process Flows
A process flow is the ordered path of material, energy and information through a process; process mapping is its graphical representation.

- **Common maps:** block flow diagram (BFD), process flow diagram (PFD), piping and instrumentation diagram (P&ID) and flowcharts.
- **Flows:** mass, energy and information.
- **Input parameters:** raw material, utilities, energy, set-points and operator commands.
- **Output parameters:** product rate and quality, by-products, waste, and measured variables such as flow, temperature, pressure, level and composition.
- Map before automating: every stream needs a source, a destination and the variables that must be measured.

**Exam tip:** A PFD shows equipment and streams; a P&ID adds instruments, valves and control loops. State this distinction clearly.

## Automation Steps in Process Industries
1. Study and document the process; map the flows.
2. Define input/output parameters and measurement points.
3. Select instruments and final control elements.
4. Choose the control strategy: regulatory, logic/sequence or supervisory.
5. Implement in PLC/DCS and build the HMI.
6. Test (loop check, dry run), commission and tune.
7. Monitor, maintain and optimise.

Measurement, decision and actuation are the essentials of every automated step, and each step should be documented so failures can be traced.

**Exam tip:** Structure the answer as study → define → instrument → control → implement → test → optimise.

## PDCA Automation Cycle
The Plan–Do–Check–Act cycle is continuous improvement applied to automation.

- **Plan:** define the problem, model the process, choose the strategy and targets.
- **Do:** implement hardware and software and run the process.
- **Check:** compare measured output with the target; review alarms, trends and KPIs.
- **Act:** correct, retune, standardise and roll out the improvement.

"Check" depends on data acquisition, and "Act" may be automatic (feedback control) or human (retuning). The cycle repeats because the process changes over time.

**Exam tip:** Map PDCA to commissioning: Plan = design, Do = installation, Check = loop testing, Act = tuning and documentation.

## P-I-D Control
PID is the workhorse of regulatory control:

`u(t) = Kp·e(t) + Ki·∫e dt + Kd·(de/dt) + u0`, with error `e = SP − PV`.

- **Proportional (P):** output proportional to error; fast, but leaves a steady-state offset, and too much gain causes oscillation.
- **Integral (I):** integrates error and removes the offset, but can be slow and cause windup (use anti-windup).
- **Derivative (D):** responds to the rate of change, reducing overshoot, but amplifies noise (filter it).
- About 90 % of industrial loops are PID, often PI for flow and pressure.

**Exam tip:** With a step load and P-only control an offset always remains; only integral action removes it.

## PID Control Tuning
Tuning chooses Kp, Ki and Kd for a fast, stable, well-damped response.

- **Manual:** start with P, add I, then D, using small set-point steps.
- **Ziegler–Nichols closed loop:** raise gain to continuous oscillation; ultimate gain Ku, period Pu. PID: Kp = 0.6Ku, Ti = 0.5Pu, Td = 0.125Pu (PI: Kp = 0.45Ku, Ti = Pu/1.2).
- **Ziegler–Nichols open loop:** from the reaction curve, Kp = 1.2T/(L·K) using dead time L and time constant T.
- **Others:** Cohen–Coon, relay auto-tuning, model-based optimisation.
- **Criteria:** IAE, ISE, ITAE, settling time, overshoot; in practice also noise, valve wear and energy.

**Exam tip:** Z-N settings are aggressive and usually need detuning in practice.

## Feed-Forward and Ratio Control
Feed-forward control measures a disturbance and adjusts the manipulated variable before the error appears: `u = f(d)`. It is open loop and fast, but cannot correct model error, so it is combined with feedback.

Ratio control keeps one flow proportional to another: `F2 = R·F1`, used in blending, combustion air/fuel and dilution. The ratio may be operator-set or adjusted by an analyser.

**Exam tip:** Feed-forward acts on the disturbance, feedback acts on the error; ratio control is a special case of feed-forward.

## Sequence Control
Sequence control executes discrete steps in a defined order with transitions between them.

- **Implementation:** ladder logic, sequential function charts (SFC), state machines, drum sequencers.
- **Elements:** states, transitions, step actions, permissives and interlocks.
- **Example:** a batch mixer opens a feed valve, starts the agitator at high level, heats to a set-point, then discharges after a timer.
- Interlocks can force a safe state regardless of the programmed step.

**Exam tip:** Distinguish sequence control (steps) from regulatory control (continuous PID), and name SFC as the standard notation.

## Quick self-check
1. Which PID term removes steady-state offset?
   Answer: The integral term.
2. PFD versus P&ID?
   Answer: A P&ID adds instruments, valves and control loops to a PFD's equipment.
3. With F1 = 50 L/min and R = 1.2, what is F2?
   Answer: 60 L/min.
