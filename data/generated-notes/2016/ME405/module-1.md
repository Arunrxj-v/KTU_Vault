# Refrigeration and Air Conditioning (ME405) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 1 lays the foundation of refrigeration: what it is, how it is measured, and the basic cycles used to achieve it. It develops the reversed Carnot cycle and heat pumps, applies them to air refrigeration for aircraft, and ends with special refrigeration techniques such as thermoelectric and magnetic cooling.

## Introduction to Refrigeration
Refrigeration is the process of removing heat from a space or substance so that its temperature is lowered below the surroundings and maintained there.

- Heat flows naturally from hot to cold; refrigeration absorbs heat at a low temperature and rejects it at a higher temperature, which requires work input.
- The refrigerant carries heat from the cold space to the surroundings.
- Applications: food preservation and cold storage, ice production, air conditioning, industrial process cooling (chemicals, dairy, brewing), and medical or biological storage.
- Importance: it preserves food and medicines and supports many industries.

**Exam tip:** Distinguish refrigeration (cooling below ambient) from air conditioning (simultaneous control of temperature, humidity, cleanliness, and air movement).

## Reversed Carnot Cycle and Heat Pumps
The reversed Carnot cycle is the ideal refrigerator: heat is absorbed isothermally at the low temperature, compressed, rejected isothermally at the high temperature, and expanded back to the start.

- Carnot refrigerator COP: COP_ref = Q2/W = T2/(T1 - T2).
- Heat pump COP: COP_HP = Q1/W = T1/(T1 - T2), and COP_HP = COP_ref + 1.
- Example: for T1 = 300 K and T2 = 270 K, COP_ref = 270/30 = 9 and COP_HP = 10.
- Limitations: isothermal heat transfer with a gas needs very large volume changes; wet-vapour compression can damage the compressor; an expansion turbine is costly and gives little work.

**Exam tip:** The reversed Carnot COP is the upper limit that no real cycle can exceed.

## Units of Refrigeration
The practical unit is the tonne of refrigeration (TR): the heat absorbed to melt one tonne (1000 kg) of ice at 0 °C in 24 hours.

- 1 TR = 1000 × 335 kJ / 86400 s ≈ 3.5 kW = 210 kJ/min.
- Example: a 5 TR plant removes about 17.5 kW; a 2 TR room air conditioner removes about 7 kW.

**Exam tip:** Memorise 1 TR = 3.5 kW = 210 kJ/min; capacity conversions appear in most numericals.

## Air Refrigeration Systems
The reversed Joule (Brayton) cycle uses air as the refrigerant: isentropic compression, constant-pressure heat rejection, isentropic expansion, and constant-pressure heat absorption.

- Ideal COP = 1/[(p2/p1)^((γ-1)/γ) - 1], which depends only on the pressure ratio.
- Simple aircraft system: engine bleed air is cooled in a heat exchanger and expanded through a cooling turbine into the cabin.
- Bootstrap system: a secondary compressor driven by the cooling turbine raises the pressure, giving deeper cooling.
- Regenerative system: part of the cooled air passes through a regenerative heat exchanger to pre-cool the incoming air, improving efficiency.

**Exam tip:** Air cycles have a low COP compared with vapour compression, but they are light and have no refrigerant leakage, which is why aircraft use them.

## Special Refrigeration Systems
- Thermoelectric refrigeration uses the Peltier effect: when a current I flows across a junction of two dissimilar semiconductors, one junction absorbs heat and the other releases it (Q = πI, where π is the Peltier coefficient). There are no moving parts, but the COP is low; it is used for electronic coolers.
- Magnetic refrigeration uses the magnetocaloric effect: a magnetic material warms when magnetised and cools when demagnetised near its Curie temperature, so heat can be pumped without a compressor.

**Exam tip:** Know the effect name (Peltier for thermoelectric, magnetocaloric for magnetic) and one application of each.

## Quick self-check
1. Define the COP of a refrigerator. - Heat absorbed at the low temperature divided by the work input, Q2/W.
2. Convert 10 TR to kW. - 10 × 3.5 = 35 kW.
3. Why is the reversed Carnot cycle not practical? - Isothermal heat transfer with a gas needs huge volume changes, wet compression damages compressors, and an expansion turbine is costly.
