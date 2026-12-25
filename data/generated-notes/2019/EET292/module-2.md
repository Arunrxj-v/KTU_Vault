# Network Analysis And Synthesis (EET292) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Network theorems let you replace a complicated network with a simpler equivalent, or relate one solution to another. They are the main tools for exam problems, from finding a single load current to proving maximum power transfer.

## Superposition
In a linear network with several independent sources, any response is the sum of the responses to each source acting alone. Kill the others: short voltage sources and open current sources. Dependent sources are never killed.

**Exam tip:** Superposition applies only to linear quantities - it fails for power, because power is proportional to the square of current or voltage.

## Thevenin and Norton theorems
- Thevenin: any two-terminal linear network equals Vth in series with Rth.
- Norton: it equals In in parallel with Rn, with Rn = Rth and In = Vth/Rth.
- Vth is the open-circuit voltage; Rth is the resistance seen with sources killed (or Vth/Isc when dependent sources exist).
- They let you replace the network around a load and vary the load easily.

## Maximum power transfer
- DC: RL = Rth gives Pmax = Vth²/(4Rth).
- AC: maximum power needs ZL = Zth* (conjugate match); efficiency is then only 50%, which is why power systems do not run this way.

## Other theorems
- Reciprocity: in a passive bilateral network, the ratio of response to source is unchanged if source and measurement positions are swapped.
- Substitution: any branch can be replaced by an equivalent source with the same voltage or current.
- Compensation: a change in a network can be represented by a voltage source equal to the change.
- Millman: parallel branches with voltage sources reduce to a single node voltage.

A tiny example: a 12 V source with 4 Ω in series feeding a 6 Ω load has a Thevenin equivalent of 12 V and 4 Ω; the load current is 12/(4+6) = 1.2 A, and maximum power would need RL = 4 Ω.

## Quick self-check
1. How do you find Rth when dependent sources exist? - Apply a test source and find V/I (or compute Vth/Isc).
2. Condition for maximum power transfer in AC? - The load impedance equals the conjugate of the Thevenin impedance.
3. Does superposition apply to power? - No, because power is a non-linear quantity.
