# ELECTRICAL SYSTEM DESIGN AND ESTIMATION (EET402) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 3 deals with the distribution hardware of larger installations: substations and transformer selection, industrial loads and starters, power-factor correction, main and sub switchboards with motor control centres, bus bars, LT breakers and underground cables.

## Indoor and outdoor substations
A substation steps down the supply voltage (e.g. 11 kV to 415 V) and distributes it. **Selection of transformer:** calculate the maximum demand with diversity, add a margin for future growth (typically 20-30%), choose kVA rating, voltage ratio, vector group and cooling (ONAN/ONAF). **Switchgear and protective devices:** HT breakers/load break switches, LT breakers, CTs, relays, surge arresters and earthing.

**Procedure for HT connection:** application to the utility, technical feasibility and approval, submission of drawings, execution of the service connection agreement, installation and inspection, metering, and charging of the supply.

**Design and estimation of substation materials:** transformer, HT and LT panels, cables, structures, earthing, fencing and civil work.

**Pre-commissioning tests for transformers:** insulation resistance, winding resistance, turns ratio, oil breakdown voltage and moisture, tan delta, no-load and short-circuit tests, and protection relay tests.

## Industrial loads, starters and power factor
**Industrial loads** are predominantly induction motors, plus furnaces, welding sets and lighting. **Starters:** direct-on-line (small motors), star-delta (reduces starting torque to one-third), auto-transformer, soft starter and variable-frequency drive. Selection depends on starting current limits, load torque and duty cycle. Motor cable and switchgear are sized by full-load current, starting current, voltage drop and short-circuit level.

**Power factor improvement:** `kVAR_c = kW (tan φ1 − tan φ2)`. Methods: fixed and automatic capacitor banks, synchronous condensers and active compensation. Correcting from 0.8 to 0.95 reduces line current and losses and avoids utility penalties.

## MSB, SSB, MCC, bus bars and LT breakers
**Design of MSB and SSB:** incoming breaker, metering, bus bars, outgoing feeders with discrimination between breakers. The **Motor Control Centre (MCC)** groups motor starters (DOL, star-delta, VFD) with protection and control.

**Bus bar selection:** copper or aluminium bars chosen by continuous current, ambient derating, and short-circuit withstand (peak and thermal). Aluminium is lighter and cheaper; copper has better conductivity and contact performance. Cross-section is checked thermally with `I_sc² t`.

**Specifications of LT breakers (basics):** rated current In, ultimate breaking capacity Icu, service breaking capacity Ics, trip curves and settings, number of poles, and utilisation category. LT panel components include bus bars, breakers, contactors, meters, CTs and cable terminations.

## Selection of industrial underground cables
- **Ampacity:** base rating from tables, derated for ground temperature, soil thermal resistivity, grouping and depth.
- **Voltage drop:** `ΔV = √3 · I · (R cos φ + X sin φ) · L`, kept within limits.
- **Short-circuit withstand:** adiabatic check `S = √(I_sc² t) / k`, where k depends on conductor and insulation (e.g. ≈143 for XLPE copper).

## Quick self-check
1. *Why is star-delta starting used?* It reduces the starting current (and torque) to one-third of the direct-on-line value.
2. *What three checks size an industrial cable?* Ampacity, voltage drop and short-circuit withstand.
3. *What does Icu of a breaker mean?* The ultimate short-circuit breaking capacity it can safely interrupt once.

