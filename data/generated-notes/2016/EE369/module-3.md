# High Voltage Engineering (EE369) - Module 3

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with overvoltages and insulation coordination: the classification of voltages and overvoltages, their origins, the coordination procedure with deterministic and statistical approaches, selection of standard withstand voltages, and surge arrester selection and durability.

## Classification of voltages and overvoltages
Power-system voltages are classified by amplitude and duration:
- Continuous power-frequency voltage: normal operating voltage.
- Temporary overvoltages: power-frequency or near-power-frequency, lasting many cycles to seconds (e.g., after load rejection, earth faults, resonance).
- Slow-front overvoltages: switching surges, typically hundreds of microseconds to milliseconds.
- Fast-front overvoltages: lightning impulses, 1.2/50 µs class.
- Very fast-front overvoltages: steep fronts from GIS disconnectors or nearby lightning.
Origin: lightning, switching operations, faults, resonances and electrostatic induction.

## Insulation coordination procedure
Insulation coordination selects insulation strengths consistent with the expected stresses and the accepted risk.
1. Determine representative voltages and overvoltages for the location.
2. Determine the coordination withstand voltage U_cw from the risk of failure.
3. Derive the required withstand voltage U_rw with altitude correction and safety factors.
4. Select the standard withstand voltage U_w from the standard series.
5. Choose protective devices (surge arresters) and verify insulation margins.

Performance criterion: the insulation must withstand the representative stress with an accepted probability of failure; withstand voltage is the voltage the insulation can sustain without flashover.

## Deterministic and statistical approaches
- Deterministic approach: uses specified maximum stresses and fixed safety margins; simple but does not quantify risk.
- Statistical approach: treats both stress and strength as statistical distributions (e.g., Gaussian or Weibull) and computes the risk of failure as an overlap integral of the two distributions. For distributions f(U) of stress and F(U) of strength, risk R = ∫ f(U)·F(U) dU.
- Risk of failure is set to an accepted value (e.g., very low for substations), and U_cw follows from it.

**Exam tip:** Sketch the stress and strength distributions and shade the overlap - the examiner looks for the concept, not the integral evaluation.

## Determination of required withstand voltage
- U_rw = U_cw · K_a · K_s, where K_a is the altitude correction factor (air density falls with altitude, lowering insulation strength) and K_s is the safety factor.
- Altitude correction: K_a > 1 for altitudes above the reference level; typically based on the atmospheric correction factor.
- Safety factor K_s accounts for ageing, manufacturing spread, and uncertainties in the stress determination.
- Standard withstand voltage U_w is the next value from the standard list (e.g., IEC 71 series) at or above U_rw.

## Surge arresters
Metal-oxide (ZnO) arresters protect equipment by conducting surge currents and limiting residual voltage.
- Rated voltage: the maximum power-frequency voltage the arrester can withstand while still clearing follow current; selected from temporary overvoltage requirements.
- Discharge current: the nominal/class current used for the arrester's rating (e.g., 10 kA line discharge).
- Impulse current tests: long-duration and steep-current tests reproduce lightning and switching duties.
- Residual voltage: the voltage across the arrester at a given discharge current, which sets the protective level.
- Durability: the arrester must survive repeated energy inputs (energy capability in kJ/kV) and the thermal stresses of real surges.

**Exam tip:** The protective margin = (equipment withstand - arrester residual voltage)/arrester residual voltage × 100 %; state the accepted margin (typically 20 %).

## Quick self-check
1. Which overvoltage class has a 1.2/50 µs shape? - Fast-front (lightning) overvoltage.
2. What does the altitude correction factor account for? - Reduced air density and hence reduced insulation strength at high altitude.
3. Define arrester residual voltage. - The voltage remaining across the arrester while it discharges a specified current.
