# ENERGY STORAGE DEVICES (MNMUT409) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces the energy storage devices used in electric (EV) and hybrid electric (HEV) vehicles and the requirements that drive their selection. It treats battery, supercapacitor and ultracapacitor storage, flywheel systems and accumulators, superconducting magnetic energy storage, hydraulic accumulators and pumps/motors, and pneumatic hybrid engine systems.

## Energy storage in EV and HEV
An energy storage device holds energy in a reversible form and returns it to the vehicle drivetrain on demand.
- Forms: chemical (battery), electrostatic (supercapacitor), kinetic (flywheel), magnetic (SMES), hydraulic and pneumatic.
- The device must deliver average traction energy and short high-power bursts for acceleration.
- It should accept regenerative braking energy over many cycles.
- Energy density (Wh/kg) mainly sets range; power density (W/kg) sets acceleration.

**Exam tip:** Distinguish energy density from power density, and match each device to its role (energy source vs power buffer).

## Requirements in hybrid and electric vehicles
- High specific energy and specific power over a wide temperature range.
- Long cycle and calendar life, low self-discharge and safe operation.
- Low cost per kWh, easy maintenance and recyclability.
- Pack-level needs: thermal management, state monitoring (SOC/SOH) and a protective battery management system.

**Exam tip:** Present requirements as a list with one explanatory line each; this suits 3-9 mark questions.

## Battery-based energy storage
Batteries store energy electrochemically and dominate EV storage.
- Terminal voltage `V = E - I*R_int`, where `E` is the open-circuit voltage and `R_int` the internal resistance.
- Capacity is in Ah; a rough energy estimate is `E ≈ V_nominal × Ah`.
- Simple model: ideal voltage source plus series resistance (Rint), or a Thevenin RC branch.
- Higher C-rate or lower temperature raises `R_int` and reduces usable capacity.

**Exam tip:** Show the equivalent circuit whenever "analysis" is asked.

## Supercapacitors and ultracapacitors
Supercapacitors store charge at an electrode-electrolyte interface; "ultracapacitor" commonly means the same electric double-layer family.
- Capacitance `C = εA/d`; energy `E = ½CV²`; maximum power `P = V²/(4R)`.
- Very high power density, fast charge/discharge and long cycle life, but low energy density.
- Because `E ∝ V²`, the voltage window strongly affects stored energy.

**Exam tip:** The `½CV²` formula and the power advantage over batteries are frequent questions.

## Flywheel energy storage and flywheel accumulators
A flywheel stores kinetic energy in a spinning rotor.
- Energy `E = ½Iω²`; for a solid disc `I = ½mr²`.
- Main parts: rotor, bearings, motor/generator and containment; vacuum reduces windage and magnetic bearings reduce friction.
- Advantages: high power, long life, fast response. Limits: gyroscopic forces, safety containment and self-discharge.
- A flywheel accumulator is a short-term power buffer during acceleration and braking.

**Exam tip:** Note that stored energy grows with the square of rotational speed.

## Superconducting magnetic energy storage (SMES)
- Energy is stored in the magnetic field of a superconducting coil: `E = ½LI²`.
- A cryogenic system keeps the coil superconducting (zero resistance).
- Very high power, high efficiency and almost instant response, but high cost and a cryogenic burden.

## Hydraulic accumulators and pneumatic hybrid systems
- A hydraulic accumulator stores energy in pressurised fluid/gas; stored energy is roughly `∫p dV`.
- Hydraulic pumps/motors convert fluid power to and from shaft power for launch or regeneration.
- A pneumatic hybrid engine system uses compressed air for boost or to recover braking energy.

**Exam tip:** Gas precharge provides stiffness in an accumulator; sketch a bladder accumulator and label gas, bladder and oil ports.

## Quick self-check
1. Which quantity decides range and which decides acceleration? - Energy density decides range; power density decides acceleration.
2. Write the energy stored in a flywheel. - `E = ½Iω²`.
3. What is the main drawback of SMES? - High cost together with the cryogenic cooling burden.
