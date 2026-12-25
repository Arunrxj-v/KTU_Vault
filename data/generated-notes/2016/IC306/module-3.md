# Industrial Instrumentation II (IC306) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers the variable-area meter, the special flow meters based on electrical, acoustic, thermal and open-channel principles, and the gas analysers used to determine composition.

## Variable area flow meter (rotameter)
A rotameter is a tapered vertical tube containing a float. The float rises until the upward drag balances its weight, so the annular area increases with height. At equilibrium A_f ΔP = V_f (ρ_f - ρ) g, which keeps ΔP nearly constant, and Q ∝ A_annulus sqrt(ΔP/ρ) - the reading is therefore approximately linear in height.

Components are the tapered tube (glass or metal), the float and the scale. Meters are classified by tube material, float shape and whether indication is local or transmitted magnetically. Installation is vertical, with straight runs, and calibration depends on fluid density and pressure.

## Miscellaneous flow meters
- **Electromagnetic** - Faraday's law E = BLv. Works only for conductive liquids, obstructs nothing and is accurate; needs a full pipe and adequate conductivity.
- **Ultrasonic** - transit-time (Δt ≈ 2Lv cos θ/c²), Doppler (using particles), clamp-on or in-line; no obstruction, but a clean acoustic path is needed.
- **Vortex shedding** - a bluff body sheds vortices at frequency f = St v/d, with Strouhal number about 0.2, so frequency is proportional to velocity.
- **Thermal** - mass flow from heat transfer, either a hot-wire anemometer or a thermal mass meter that measures the temperature rise of a heated fluid.
- **Open channel** - a weir, Q = C L H^(3/2), or a Parshall flume, Q = K H^a, measures level upstream of a known hydraulic shape.

## Gas analysers
- **Thermal conductivity** - composition from the gas's heat conduction (e.g. CO2 in N2 or H2 in air).
- **Heat of reaction** - catalytic combustion of a flammable gas, measured as a temperature rise.
- **Paramagnetic** - oxygen is strongly paramagnetic, measured with a dumbbell or magnetic-wind instrument.
- **Zirconia oxygen** - a heated ZrO2 cell produces an EMF from the Nernst equation, proportional to the logarithm of the oxygen ratio; widely used in flue gas.
- **Electrochemical** - the gas reacts at an electrode and produces a current proportional to concentration.
- **Infrared absorption (NDIR)** - molecules absorb at characteristic wavelengths; the Lambert-Beer law I = I0 exp(-kCl) gives concentration from the absorption.

## Quick self-check
1. **Why does a rotameter float stay at nearly constant ΔP?** The annulus widens until drag balances the float's weight.
2. **Which meter suits a conductive liquid with no obstruction?** The electromagnetic flow meter.
3. **What principle does a zirconia sensor use?** A high-temperature oxygen concentration cell described by the Nernst equation.
