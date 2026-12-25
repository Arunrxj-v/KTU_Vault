# PROCESS INSTRUMENTATION (CH403) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with temperature measurement: the temperature scales, the construction and working of the main thermometers and electrical sensors, the ranges they cover, and the errors and precautions that matter in practice.

## Temperature Scales
Temperature is measured on scales defined by fixed points. The Celsius scale uses 0 °C (ice point) and 100 °C (steam point) at standard pressure; the Kelvin scale is absolute with 0 K at absolute zero (K = °C + 273.15). The Fahrenheit scale is related by F = 1.8C + 32. The ideal-gas thermometer provides the fundamental scale, and practical scales are realised by fixed points maintained by standards bodies.

## Liquid-in-Glass Thermometers
A glass bulb and capillary contain mercury or alcohol; the liquid expands with temperature and the column length indicates temperature. They are simple, cheap and accurate, but fragile, slow to respond and unsuitable for automatic control. Ranges: mercury about -35 to 500 °C (under pressure), alcohol about -110 to 80 °C.

## Bimetallic Thermometers
Two dissimilar metals bonded together have different expansion coefficients; the strip bends with temperature and moves a pointer or switch. They are robust, self-powered and used for dial thermometers and thermostats, typically -50 to 500 °C.

## Resistance Temperature Detectors (RTDs)
A metal resistance (usually platinum) increases with temperature, approximately R = R0(1 + αT). Platinum RTDs are stable and accurate over about -200 to 850 °C. A bridge circuit converts resistance to voltage. They require lead-wire compensation (three- or four-wire connection).

## Thermistors
Semiconductor oxides with a large negative temperature coefficient of resistance; very sensitive and small, but non-linear and limited to roughly -100 to 150 °C.

## Thermocouples
Two dissimilar wires joined at a hot junction produce an emf by the Seebeck effect; the cold junction must be compensated. Types (K, J, T, E) cover about -200 to 1300 °C depending on material. They are cheap, fast and rugged but give small, non-linear signals.

## Optical and Radiation Pyrometers
Radiation pyrometers focus total radiation from the hot body on a detector; optical pyrometers match the brightness of a filament against the source at a chosen wavelength. Both are non-contact and suit high temperatures (above about 600 °C) but depend on the emissivity of the surface and on intervening dust, smoke or gas.

## Errors and Precautions
- Immersion depth and conduction error along the stem.
- Radiation error between sensor and surroundings.
- Time lag in changing temperature.
- Cold-junction error in thermocouples; lead resistance in RTDs.
- Calibration drift; use shielded, properly located, fully immersed sensors.

## Quick self-check
1. Which sensor has a negative temperature coefficient? - A thermistor.
2. Why is cold-junction compensation needed? - The thermocouple emf depends on the difference between junctions; the reference junction must be known/compensated.
3. When are radiation pyrometers preferred? - For very high temperatures or where contact is impossible.
