# LOGIC CIRCUIT DESIGN (ECT203) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The first half treats finite state machines as a structured way to design sequential systems. The second half compares logic families using electrical characteristics and examines TTL and CMOS gates.

## Finite state machines: Mealy and Moore models
- Mealy model: the output depends on the state and the input (outputs on transitions).
- Moore model: the output depends only on the state (outputs in states).
- Design flow: state graph → state table → state assignment (binary encoding) → next-state equations → flip-flop inputs → circuit.
- State reduction: merge equivalent states with the same output and the same next states, using an implication table or the partition method.
- Example: a "10" sequence detector has states S0 (none seen), S1 ("1" seen), with the output given in Moore or Mealy form.

## Electrical characteristics of logic gates
- Noise margin: NM_H = V_OH − V_IH and NM_L = V_IL − V_OL.
- Fan-in: number of inputs; fan-out: number of gate inputs an output can drive.
- Propagation delay t_pd = (t_PHL + t_PLH)/2; transition times t_r and t_f.
- Power–delay product PDP = P × t_pd (energy per operation), a standard figure of merit.
- Static versus dynamic power: P = C V² f (dynamic) + leakage.

## Logic families: TTL, ECL, CMOS
- TTL: bipolar, 5 V supply, moderate speed, high power; totem-pole output.
- ECL: bipolar differential pairs operating without saturation → fastest family, highest power, negative supply.
- CMOS: complementary NMOS/PMOS, low static power (only leakage), rail-to-rail swing, high input impedance; dynamic power dominates at high frequency.

## TTL and CMOS inverters; CMOS NAND/NOR
- TTL inverter: multi-emitter input transistor, phase splitter and totem-pole output; a logic-low input saturates the input transistor and the output goes high.
- CMOS inverter: NMOS pull-down and PMOS pull-up; V_TC ≈ V_DD/2 when the transistors are matched; a current spike flows at switching.
- CMOS NAND: two series NMOS (pull-down) and two parallel PMOS (pull-up): Y = (AB)̄.
- CMOS NOR: two parallel NMOS and two series PMOS: Y = (A + B)̄.
- Sizing: series-connected transistors are made wider to keep equal drive.
**Exam tip:** be able to draw the transistor-level CMOS NAND/NOR and to compute noise margins from given V_OH, V_OL, V_IH and V_IL.

## Quick self-check
1. Contrast Mealy and Moore machines. - Mealy output depends on state and input; Moore output depends only on state.
2. Define noise margin. - NM_H = V_OH − V_IH and NM_L = V_IL − V_OL: the voltage a signal may deviate without causing a wrong logic level.
3. Why does CMOS have low static power? - In steady state one of the NMOS/PMOS networks is off, so only leakage current flows.
