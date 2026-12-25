# SENSORS AND TRANSDUCERS (RAT312) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module treats sensors that respond to heat, magnetism and radiation. It compares expansion, resistance and thermo-emf thermometers, explains magnetically coupled sensors such as the Hall element, and ends with photodetectors, nuclear detectors and an introduction to smart sensors.

## Thermal sensors
**Thermocouple.** Two dissimilar metals joined at a measuring junction produce an emf proportional to the temperature difference with respect to a reference junction (Seebeck effect). Standard types: J, K, T, E (base metals) and S, R (noble metals). Advantages: wide range, fast response, rugged, no excitation. Disadvantages: low output (µV/°C), needs cold-junction compensation and linearisation.

**Material-expansion types.** Bimetallic strips (solid), liquid-in-glass thermometers (liquid), gas thermometers (gas), and vapour-pressure thermometers (vapour) all convert temperature into a mechanical displacement. They are simple and cheap but slow and low in accuracy.

**Resistance-change types.** An **RTD** (e.g. Pt100) uses the nearly linear increase of metal resistance with temperature: R = R0(1 + αT). It is accurate and stable but has a slow response and needs lead compensation. A **thermistor** is a semiconductor oxide whose resistance falls sharply with temperature (NTC) or rises (PTC); it is very sensitive and cheap but strongly non-linear and limited in range. Material, shape (bead, disc, probe), range and accuracy specifications decide the choice.

**Thermo-emf sensors.** These cover thermocouples and thermopiles; *thermoelectric power* is the Seebeck coefficient dE/dT. Junction semiconductor types exploit the temperature dependence of a forward-biased p-n junction (about -2 mV/K), and the **PTAT** (proportional-to-absolute-temperature) circuit uses matched transistors to give a voltage strictly proportional to T. These are linear, cheap and suitable for on-chip sensing.

## Magnetic sensors
**Villari effect.** A change in the magnetic state of a ferromagnetic material when it is mechanically stressed (the inverse of magnetostriction). It is used to assess **force**, **torque** and **proximity**: a magneto-elastic ring or core changes its permeability under load, and a coil senses the change.

**Thomson effect.** When a current flows in a conductor having a temperature gradient, reversible heat is absorbed or released (Thomson coefficient τ). In sensors it appears as a thermal offset in thermocouples and magneto-thermal devices, so leads are kept isothermal; the same effect is used in thermoelectric coolers.

**Hall effect.** A current-carrying semiconductor strip in a transverse magnetic field develops a transverse voltage VH = (B·I)/(n·e·t) = RH·B·I/t. Materials: InSb, GaAs. Performance characteristics include sensitivity proportional to B and to 1/thickness, good linearity, no contact with the target, and a limited temperature range. Applications: position, speed, current and proximity sensing, and brushless motor commutation.

## Radiation sensors
- **LDR (photoconductive cell):** a CdS or CdSe film whose resistance falls with illumination; slow response (ms to s) but large sensitivity.
- **Photovoltaic cell:** a semiconductor junction that generates an emf under light (solar cell).
- **Photodiode:** reverse-biased p-n junction whose photocurrent is proportional to irradiance; fast, linear, small.
- **Photo-emissive cell:** a photocathode emits electrons when illuminated; used with an anode or a photomultiplier.
Materials are chosen for the spectral band: CdS (visible), Si (visible/near IR), InGaAs (IR).

**Geiger counter.** A gas-filled tube with a high electric field; ionising radiation produces an avalanche of ion pairs giving a pulse. It counts particles but gives no energy information.

**Scintillation detector.** A crystal (NaI(Tl) or similar) emits light when struck by radiation; a photomultiplier converts the light to an electrical pulse whose height indicates energy. It has high efficiency and energy resolution but is more expensive than a Geiger tube.

## Introduction to smart sensors
A smart sensor combines a sensing element with signal conditioning, a microprocessor, and a digital interface in one package. It can self-calibrate, compensate for temperature and nonlinearity, store identification data, and communicate over buses (I2C, CAN). The result is improved accuracy and reliability with less burden on the system designer.

## Quick self-check
1. **Why does a thermocouple need cold-junction compensation?** Its output depends on the difference between measuring and reference junctions, so the reference must be held or corrected to a known temperature.
2. **State the Hall voltage expression.** VH = RH·B·I/t, where RH is the Hall coefficient, B the flux density, I the current and t the thickness.
3. **Which detector gives energy information - Geiger or scintillation?** Scintillation, since the pulse height is proportional to the deposited energy; a Geiger tube merely counts events.

