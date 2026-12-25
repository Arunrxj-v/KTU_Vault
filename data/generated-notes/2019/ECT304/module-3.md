# VLSI Circuit Design (ECT304) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers static CMOS logic design, from the NMOS inverter through CMOS gates, static and transient behaviour, power and delay, to the layout of CMOS gates with stick diagrams and design rules.

## NMOS inverter (static analysis)
- With a resistive load R_L: V_OH = VDD and V_OL = VDD − I_ds·R_L, which is not zero, so the output low level is poor.
- The VTC is found by solving the load line I_ds = (VDD − Vout)/R_L with the MOSFET square-law equations: saturation I_ds = ½·k_n(V_GS − V_T)²; linear I_ds = k_n[(V_GS − V_T)V_DS − V_DS²/2].
- The switching threshold V_M is where V_in = V_out; noise margins NM_H = V_OH − V_IH and NM_L = V_IL − V_OL.
- Disadvantages: static power when the output is low, an asymmetric VTC and a poor V_OL. The enhancement-load and depletion-load NMOS inverters improve the VTC but still draw static current.

## CMOS logic and basic gates
- A static CMOS gate uses a pull-up network (PUN) of PMOS transistors and a dual pull-down network (PDN) of NMOS transistors.
- The PDN conducts when the output should be 0; the PUN conducts when it should be 1. For a NAND: series NMOS in the PDN and parallel PMOS in the PUN; for a NOR: parallel NMOS and series PMOS.
- CMOS gives a rail-to-rail output, no static power except leakage, and a complementary design. Any Boolean function is realised by building the PDN for the complement F̄ and the PUN for F.

## Static and transient analysis of the CMOS inverter
- **Static:** V_OH = VDD, V_OL = 0; the switching threshold V_M is about VDD/2 for a symmetric inverter (k_n = k_p, with threshold effects shifting it slightly). Noise margins are large.
- **Transient:** the load capacitance C_L is charged through the PMOS and discharged through the NMOS; rise and fall times are measured between 10% and 90% (or 20–80%).
- Delay t_p = (t_pHL + t_pLH)/2. A simple model: t_p ≈ C_L·VDD/(2·I_ds,avg), or t_p ≈ 0.7·R_eq·C_L.
- Delay depends on C_L, VDD, W/L and temperature; increasing the NMOS width speeds up the falling edge.

## Power dissipation and propagation delay
- **Dynamic power:** P_dyn = α·C_L·VDD²·f, where α is the activity factor.
- **Short-circuit power:** both transistors conduct during input transitions, P_sc ≈ (β/12)(VDD − 2V_T)³·(t_r/t_f)·f.
- **Static power:** P_static = I_leak·VDD.
- Total P = P_dyn + P_sc + P_static. Low-power techniques include clock gating, supply scaling, multi-V_T and power gating.
- **Delay–power trade-off:** wider transistors reduce delay but increase capacitance and power.

**Exam tip:** Remember αCVDD²f for dynamic power; explain why reducing VDD is the strongest power lever but degrades delay.

## Layout design and design rules
- **Stick diagram:** a symbolic, colour-coded sketch of the layout showing diffusion, polysilicon, metal and contacts as lines; it captures topology before drawing to scale.
- **Design rules** are geometric limits for mask layers: minimum width, spacing, overlap and extension. **Micron rules** give absolute dimensions; **lambda rules** express everything as multiples of λ (typically L = 2λ), which makes scaling between process generations easy.
- **Layout of the CMOS inverter:** a single poly gate crosses the n- and p-diffusion; the p-diffusion sits in an n-well; contacts connect diffusion to metal; VDD and GND rails run horizontally.
- **Two-input NAND/NOR layouts:** series transistors share adjacent diffusion regions; the Euler path determines the ordering of the poly gates; the layout should minimise diffusion gaps and avoid breaks.
- Lambda-rule checks include diffusion–poly overlap, poly spacing, contact enclosure and metal spacing.

## Quick self-check
1. Write the dynamic-power formula. — P = α·C·VDD²·f.
2. How is a CMOS NAND built in the PDN? — With series NMOS transistors.
3. What is the difference between micron and lambda rules? — Micron rules use absolute dimensions; lambda rules are scaled multiples of λ.
