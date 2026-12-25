# Network Theory (PCECT205) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module presents the principal network theorems used to simplify circuit analysis, both for DC and AC networks, including circuits with dependent sources.
## Superposition theorem
In a linear circuit with several independent sources, the response is the sum of responses due to each source acting alone, others killed (voltage source shorted, current source opened).
- Only applies to linear quantities; power is non-linear, so never superpose power.
- Dependent sources remain active during each calculation.
## Reciprocity theorem
In a linear bilateral network, the ratio of response to excitation is unchanged when excitation and response positions are interchanged.
- Example: a source in branch 1 producing current in branch 2 gives the same current in branch 1 when the source is moved to branch 2.
- Does not hold in general for networks with dependent sources.
## Thevenin's theorem
Any linear two-terminal network can be replaced by V_th in series with R_th.
- V_th = open-circuit voltage at the terminals.
- R_th = equivalent resistance looking in with all independent sources killed (or R_th = V_oc/I_sc).
- Useful for finding the response of one variable load.
- Example: a 12 V source with 4 Ω series resistance feeding a 6 Ω branch gives V_th = 7.2 V and R_th = 2.4 Ω at the load terminals.
## Norton's theorem
The dual of Thevenin: any linear two-terminal network is I_N in parallel with R_N, where I_N = short-circuit current and R_N = R_th; also I_N = V_th/R_th.
## Millman's theorem
Parallel branches each with a voltage source and series resistance collapse to a single equivalent source:
- V_eq = Σ(V_i/R_i) / Σ(1/R_i), with R_eq = 1/Σ(1/R_i).
- Useful for circuits with several parallel sources, such as batteries of different voltages feeding one bus.
- Example: 10 V/1 Ω and 5 V/1 Ω in parallel give V_eq = 7.5 V with R_eq = 0.5 Ω.
## Maximum power transfer theorem
- DC/resistive: maximum power in a load when R_L = R_th, with P_max = V_th²/(4R_th).
- AC: maximum power when Z_L = Z_th* (load reactance cancels the source reactance, and R_L = R_th).
- The efficiency at maximum power in DC is only 50%, so this is not always desirable for power networks.
**Exam tip:** for MPT problems, compute V_th and R_th first, then apply R_L = R_th.
## Quick self-check
1. How do you disable a voltage source for superposition? Replace it with a short circuit.
2. Relation between Thevenin and Norton? I_N = V_th/R_th, R_N = R_th.
3. Load resistance for maximum power transfer? R_L = R_th (AC: Z_L = Z_th*).
