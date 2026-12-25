# Digital Electronics (RAT205) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces finite state machines and the practical characteristics of logic families. It compares Mealy and Moore machines and explains the electrical behaviour of TTL, including its output configurations and tristate logic.

## Mealy and Moore machines
- A **finite state machine (FSM)** has states, inputs, outputs and transition functions.
- **Moore machine:** output depends only on the present state. Outputs are associated with states.
- **Mealy machine:** output depends on the present state and the input. Outputs are associated with transitions.
- Comparison: Moore needs more states but is easier to design and glitch-free at the output; Mealy reacts faster with fewer states but can produce output glitches. A Mealy machine can be converted to an equivalent Moore machine by adding states.

**Exam tip:** For a sequence detector, Moore output is valid for the whole state; Mealy output appears immediately on the final input.

## Logic families: characteristics
- **Threshold voltage (V_th):** input voltage at which the gate switches.
- **Propagation delay:** average time from input change to output change; lower is faster.
- **Power dissipation:** static and dynamic; power-delay product measures efficiency.
- **Noise margin:** the voltage margin separating valid logic levels: NM_H = V_OH - V_IH, NM_L = V_IL - V_OL.
- **Logic voltage levels:** V_OH, V_OL, V_IH, V_IL define valid high and low ranges.
- **Fan-in:** number of inputs of a gate; **fan-out:** number of gate inputs one output can drive.
- **Speed and operating temperature:** affect delay and reliability.

## TTL: NAND gate, totem-pole and open-collector outputs
- **TTL NAND gate:** a multi-emitter input transistor performs the AND, followed by a phase splitter and a totem-pole output stage that pulls high or low.
- **Totem-pole output:** active pull-up (transistor) and pull-down - fast and low impedance in both states, but outputs cannot be wired together.
- **Open-collector output:** the collector is left open, requiring an external pull-up resistor; outputs can be wired-AND together and drive higher voltages.
- TTL logic levels are approximately V_IH = 2 V, V_IL = 0.8 V, V_OH = 2.4 V, V_OL = 0.4 V, with a 5 V supply.

## Tristate logic
- A tristate gate has three output states: high, low and **high impedance (Hi-Z)**.
- An enable input controls whether the output is active or floating.
- Tristate outputs allow many devices to share a common bus - only one is enabled at a time, others are Hi-Z.
- Applications: data buses, bidirectional ports and multiplexed memory systems.

## Quick self-check
1. How does a Moore machine differ from a Mealy machine? - Moore output depends only on state; Mealy depends on state and input.
2. Define fan-out. - The number of gate inputs a single output can drive.
3. What is the third state in tristate logic? - High impedance (floating).
