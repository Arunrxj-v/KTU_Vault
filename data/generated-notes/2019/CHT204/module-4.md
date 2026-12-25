# HEAT TRANSFER OPERATIONS (CHT204) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies the heat transfer principles to heat exchangers: classification by construction and flow, fouling, overall heat transfer coefficient, the LMTD method with correction factors, and the NTU-effectiveness method for design and rating.

## Classification of heat exchangers
Heat exchangers transfer heat between two fluids without mixing them.
- **By construction:** tubular (double pipe, shell and tube), plate-type (plate and frame, spiral), extended-surface (finned tube), and regenerators.
- **By flow arrangement:** parallel flow, counter flow, cross flow, and multi-pass (e.g., one shell pass, two tube passes).
- **By transfer process:** direct-contact and indirect-contact; recuperative vs. regenerative.
- **Shell and tube:** a tube bundle inside a shell with baffles; the industrial workhorse.
- **Double pipe:** one pipe inside another, simple and cheap; true parallel or counter flow.
**Exam tip:** Draw a counter-flow and a parallel-flow temperature profile - the counter-flow advantage is a standard question.

## Fouling in heat exchangers
Fouling is the accumulation of deposits on heat transfer surfaces, adding resistance and reducing performance.
- **Types:** crystallisation/precipitation, particulate deposition, chemical reaction, biological growth, corrosion products.
- **Fouling factor (R_f):** additional thermal resistance per unit area, m2 K/W; the overall coefficient becomes 1/U_dirty = 1/U_clean + R_f,inner + R_f,outer.
- **Effect:** lower U, higher pressure drop, increased cleaning cost; oversized area (fouling allowance) is built in.
- **Mitigation:** velocity control, filtration, anti-fouling coatings, periodic cleaning, and appropriate material selection.
**Exam tip:** Write the resistance-in-series expression with both fouling terms - forgetting one is a common error.

## LMTD method
For a heat exchanger with constant U and no phase change:
**Q = U A (delta T_lm)**
- Parallel flow: **dT_lm = [(Th,in - Tc,in) - (Th,out - Tc,out)] / ln[(Th,in - Tc,in)/(Th,out - Tc,out)]**.
- Counter flow: **dT_lm = [(Th,in - Tc,out) - (Th,out - Tc,in)] / ln[(Th,in - Tc,out)/(Th,out - Tc,in)]**.
- Derivation: dQ = U dA (Th - Tc) combined with dQ = -mh cph dTh = mc cpc dTc, integrated between the ends.
- For multi-pass and cross-flow exchangers: **Q = U A F dT_lm** with the correction factor F (< 1) read from charts using P = (Tc,out - Tc,in)/(Th,in - Tc,in) and R = (Th,in - Th,out)/(Tc,out - Tc,in).
- If the terminal differences are equal, dT_lm equals that difference.

## NTU-effectiveness method
Used when outlet temperatures are unknown:
- **Effectiveness: epsilon = Q_actual / Q_max**, where Q_max = C_min (Th,in - Tc,in).
- **NTU = U A / C_min**, and **Cr = C_min / C_max**.
- For counter flow: epsilon = [1 - exp(-NTU(1 - Cr))] / [1 - Cr exp(-NTU(1 - Cr))]; for Cr = 1, epsilon = NTU/(1 + NTU).
- For parallel flow: epsilon = [1 - exp(-NTU(1 + Cr))]/(1 + Cr).
- For a condenser/evaporator (Cr -> 0): epsilon = 1 - exp(-NTU).
- Relationships: Q = epsilon C_min (Th,in - Tc,in); NTU = ln(1/(1 - epsilon)) for Cr = 0.
**Exam tip:** Choose LMTD when all four terminal temperatures are known; choose NTU when sizing (area) is the unknown.

## Worked example
Hot oil (m cp = 2000 W/K, 150 to 110 C) heats water (m cp = 3000 W/K) from 30 C in a counter-flow exchanger with U = 500 W/m2K. Q = 2000 x 40 = 80 kW; Tc,out = 30 + 80000/3000 = 56.7 C. dT1 = 150 - 56.7 = 93.3 K, dT2 = 110 - 30 = 80 K, dT_lm = (93.3 - 80)/ln(93.3/80) = 86.5 K. A = 80000/(500 x 86.5) = 1.85 m2.
**Exam tip:** Always compute Q, then dT_lm, then A - a clear sequence protects your marks.

## Quick self-check
1. Why is counter flow thermodynamically better than parallel flow? - It maintains a more uniform temperature difference along the exchanger, giving a higher LMTD and no temperature cross.
2. What is the fouling factor? - An added thermal resistance due to deposits on heat transfer surfaces.
3. When should you use the NTU method? - When outlet temperatures are unknown and area or performance is to be determined.
