# LOGIC CIRCUIT DESIGN (PBECT304) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers finite state machine design (Mealy and Moore models) and the electrical behaviour of logic families, joining state-machine methodology with the speed, noise-margin and power characteristics that decide how gates are built.

## Mealy and Moore models
- Moore: the output depends only on the present state; outputs attach to states.
- Mealy: the output depends on the present state and input; outputs attach to transitions, can change between clock edges, and often need fewer states.

**Exam tip:** A requirement that the output must not depend on the input forces a Moore model.

## State graphs
- States are circles; transitions are arrows labelled input/output.
- Moore labels outputs inside states; Mealy labels them on arrows.

## State assignment
- Assign binary codes to symbolic states (S0=00, S1=01).
- Adjacent codes differing in one bit often simplify next-state logic; one-hot assignment (one flip-flop per state) is common in FPGAs.

## State table
- Rows list present state, input, next state and output - the tabular state graph.
- A Mealy table has one row per (state, input); a Moore table has one row per state.

## State reduction
- Two states are equivalent if, for every input, they give the same output and go to equivalent states.
- Partition method: start with output groups and refine until stable; implication tables mark differing outputs and propagate implied pairs.

## Electrical characteristics of logic gates
- Noise margin: NM_H = V_OH − V_IH, NM_L = V_IL − V_OL; it measures immunity to induced noise.
- Fan-in: inputs per gate; fan-out: gate inputs one output can drive.
- Propagation delay t_pd: average of t_PHL and t_PLH, between 50% points; transition time: rise/fall between 10% and 90%.
- Power-delay product: PDP = P × t_pd, the energy per operation and a figure of merit.

**Exam tip:** Distinguish propagation delay (time) from transition time (edge slope) - commonly confused.

## TTL, ECL and CMOS
- TTL: bipolar, 5 V supply, multi-emitter inputs; moderate speed, high power (74xx family).
- ECL: non-saturating differential pair; very fast but high power.
- CMOS: complementary MOSFETs; very low static power, high noise margin, dominant in VLSI.

**Exam tip:** Compare speed and power: ECL fastest, TTL moderate, CMOS lowest power.

## Circuit description and working of the TTL inverter
- Q1 has multiple emitters; Q2 drives a totem-pole output (Q3 pull-up, Q4 pull-down, diode).
- Input HIGH: Q1 base-emitter is reverse biased, Q2 is ON, output is LOW.
- Input LOW: Q1 conducts and steals Q2's base drive, Q2 is OFF, Q3 is ON, output is HIGH.

**Exam tip:** Explain both states transistor by transistor - "which transistor is ON" is the expected format.

## CMOS inverter
- One nMOS pull-down and one pMOS pull-up; gates tied as input, drains as output.
- Input 0: nMOS OFF, pMOS ON, output = V_DD; input 1: nMOS ON, pMOS OFF, output = 0.
- Static power is near zero; only switching and leakage current flow.

## CMOS NAND
- Two series nMOS in the pull-down and two parallel pMOS in the pull-up.
- Y = (A·B)′; the output is 0 only when both inputs are 1.

## CMOS NOR
- Two parallel nMOS pull-down and two series pMOS pull-up.
- Y = (A+B)′; series pMOS makes NOR slower than NAND, so NAND is preferred.

## Quick self-check
1. In a Mealy machine, what does the output depend on? - Present state and present input.
2. Define noise margin. - The voltage gap between an output level and the input threshold: NM_H = V_OH − V_IH, NM_L = V_IL − V_OL.
3. Which is faster in CMOS, NAND or NOR? - NAND, because its pMOS network is parallel while NOR needs series pMOS.
