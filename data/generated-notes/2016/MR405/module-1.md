# Embedded Systems (MR405) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces embedded systems and their design challenges, the IC technologies used to implement them, register-transfer (RT) level components, custom single-purpose processor design and optimisation, and the FSMD model that connects datapath and controller design.

## Embedded system overview
**Definition:** An embedded system is a dedicated computer - processor, memory, I/O and software - built inside a larger product to perform a specific function, usually under real-time, power, size and cost constraints.
- Examples: washing machines, pacemakers, ABS controllers, microwave ovens.
- It is *dedicated* (one application) rather than general purpose, and often interacts with physical sensors and actuators.
- A typical architecture is a processor core plus custom peripherals on a single chip (SoC).

## Design challenges: optimising design metrics
Embedded design is an exercise in multi-objective optimisation.
- Common metrics: NRE cost, unit cost, size, performance (latency and throughput), power, flexibility, time-to-market, maintainability.
- Improving one metric usually worsens another - the classic trade-off. For example, more hardware gives speed but raises unit cost and power.
- Good design selects the right implementation technology and architecture for the application's constraint profile.

**Exam tip:** Listing metrics with a trade-off example is the standard 5-mark answer.

## IC technology
- **Full custom / VLSI:** every transistor and mask designed by hand. Best performance, density and power; highest NRE cost and design time - justified only for very high volume.
- **Semi-custom ASIC:** gate arrays (pre-fabricated transistors, custom interconnect) and standard-cell designs. Middle ground in NRE, performance and unit cost.
- **PLD / FPGA:** programmable logic, zero mask NRE, field-reconfigurable; higher unit cost, lower performance and higher power than ASICs.
Rule of thumb: NRE dominates at low volume, unit cost dominates at high volume.

## RT-level combinational and sequential components
- **Combinational components** have no memory: multiplexers, decoders, encoders, adders, comparators, ALU operations. Output depends only on inputs.
- **Sequential components** store state: registers, counters, shift registers - clocked elements whose output depends on present input and past state.
- At the **register-transfer level** a design is described as registers plus operations and transfers performed once per clock cycle.

## Custom single-purpose processor design
- A **custom single-purpose processor** is hardware built to execute exactly one program/task - a dedicated accelerator - consisting of a datapath and a controller.
- RT-level design flow: capture behaviour (often as an FSMD), then partition into datapath (registers, functional units, multiplexers) and FSM controller.
- **Optimising** the processor targets: reduce clock period (shorten the critical path, pipeline), reduce cycles per operation (more hardware, parallelism), reduce size (share functional units, multiplexed datapaths), reduce power (clock gating, lower switching activity).

**Exam tip:** Remember the four optimisation goals - time, size, power and cost - and one technique for each.

## FSMD, datapath and FSM
- **FSM:** states, transitions and outputs; a **Moore** machine's output depends only on the state, while a **Mealy** machine's output depends on state and input.
- **FSMD (FSM with datapath):** an FSM extended with variables and datapath operations - transitions may contain assignments and conditions on variables. It is a formal model of a complex sequential system before it is split into hardware.
- **Datapath:** registers, functional units and interconnect that move and transform data.
- **Controller:** the FSM that asserts control signals each cycle to configure the datapath.
- Performance: execution time = clock period × number of clock cycles.

## Quick self-check
1. Name four embedded design metrics. - NRE cost, unit cost, performance, power (also size, flexibility, time-to-market).
2. Moore vs Mealy FSM? - Moore output depends only on state; Mealy output depends on state and input.
3. Why is full-custom VLSI used only for high volumes? - Its NRE cost and design effort are very high, but unit cost and performance are best, so volume amortises the NRE.
