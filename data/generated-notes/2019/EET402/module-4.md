# ELECTRICAL SYSTEM DESIGN AND ESTIMATION (EET402) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 covers standby and backup systems (DG with AMF panel, UPS), lifts, earthing and lightning protection, and solar photovoltaic design - the elements that make an installation safe, resilient and self-generating.

## Standby DG systems with AMF panel
A diesel generator provides standby power. The **Automatic Mains Failure (AMF)** panel senses loss of mains, starts the generator, waits for it to stabilise, transfers the load, and retransfers when mains returns, with a cool-down run.

**Essential protections:** over/under speed, low lube-oil pressure, high coolant temperature, overcurrent, earth fault, over/under voltage and frequency, reverse power, and emergency stop. Sizing covers the motor starting kVA, continuous load and step load acceptance.

## UPS systems
A UPS supplies clean, continuous power from batteries during outages. Types: offline (standby), line-interactive (AVR), and online double-conversion (best protection). **Design for a residential application:** total load W × backup hours = Wh; battery Ah = Wh / (battery voltage × inverter efficiency × depth of discharge). For example, 500 W for 2 h needs 1000 Wh; with a 24 V battery, 0.9 efficiency and 0.8 DoD, Ah ≈ 1000/(24×0.9×0.8) ≈ 58 Ah.

## Elevators and lifts
Types include traction (geared or gearless, machine room or machine-room-less) and hydraulic lifts. Selection depends on building height, traffic, capacity, speed and duty. Installation requires a dedicated shaft, pit, machine space, illumination, alarm/intercom, emergency power, and safety devices (overspeed governor, buffers, door interlocks, ARD). Maintenance and statutory inspection are essential.

## Earthing and soil resistivity
Earthing provides a low-resistance path for fault current and protects people. **Soil resistivity** is measured by the Wenner four-pole method: `ρ = 2π a R` (a in metres, R in ohms).

**Earth electrodes:** plate, pipe and rod. Resistance approximations: rod `R ≈ ρ/(2πL) [ln(4L/d) − 1]`, plate `R ≈ ρ/(4) · √(π/A)`.

**Methods of earthing:** plate earthing, pipe earthing and rod earthing.

**Improving earth resistance:** use multiple rods in parallel, longer/deeper electrodes, larger diameter, treatment with bentonite or salt-and-charcoal backfill, and ring earthing.

**Earth continuity conductor size:** sized to carry fault current thermally; for a phase conductor S, the protective conductor is often S when S ≤ 16 mm², 16 mm² for 16 < S ≤ 35 mm², and S/2 for S > 35 mm².

**Substation earthing design and lightning protection (theory only):** a grid of conductors limits step and touch voltages; lightning protection uses air termination rods or mesh, down conductors and earth terminations (rolling sphere or angle method).

## Solar PV power generation
**Design and installation, standalone and grid-interactive:**

1. Estimate daily energy demand (Wh).
2. Size the array: `P_array = daily energy / (peak sun hours × system efficiency)`.
3. Select inverter/MPPT and battery (standalone).
4. Design cable sizes for voltage drop, fuses/isolators, earthing, surge protection and mounting.

Grid-interactive systems use a **net meter** to export surplus and import deficit; a **smart meter** records and communicates consumption data. Standalone systems need battery storage; grid-tied systems with net metering pay back through reduced bills.

## Quick self-check
1. *What does an AMF panel do?* It detects mains failure, starts the DG, transfers the load and retransfers on mains return.
2. *Give the formula for soil resistivity in the Wenner method.* ρ = 2πaR.
3. *How is a standalone PV array sized?* Array power = daily energy demand / (peak sun hours × system efficiency).
