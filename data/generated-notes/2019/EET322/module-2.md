# Renewable Energy Systems (EET322) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Solar energy is the origin of most renewable flows. This module covers solar geometry and radiation, how radiation is measured, thermal collectors and power plants, and photovoltaic conversion of sunlight to electricity.

## Solar fundamentals and radiation
The solar constant is about 1361 W/m² at the top of the atmosphere. On its way down, radiation is absorbed and scattered into a direct beam (DNI), a diffuse sky component and a ground-reflected component. Air mass is AM = 1/cos θz, and AM1.5 is the standard reference spectrum.

Solar geometry uses latitude φ, declination δ, hour angle ω and zenith angle θz:
- δ = 23.45 sin[360(284 + n)/365]
- cos θz = sin φ sin δ + cos φ cos δ cos ω
- Sunrise hour angle ωs = arccos(-tan φ tan δ), so day length = 2ωs/15 hours.

For a surface tilted by β, the radiation is **G_t = G_b R_b + G_d (1 + cos β)/2 + G ρ (1 - cos β)/2**, where R_b is the ratio of beam radiation on the tilt to that on the horizontal and ρ is ground reflectance.

## Solar radiation measurement
- **Pyrheliometer** - measures direct normal irradiance through a narrow aperture tube, mounted on a solar tracker.
- **Pyranometer** - measures global horizontal (or diffuse, with a shading ring) irradiance using a thermopile under a glass dome.
- **Sunshine recorder** - records the duration of bright sunshine, for example with a Campbell-Stokes burning card.

## Solar thermal systems
Non-concentrating collectors include the flat plate collector (absorber plate with selective coating, glazing, insulation, risers and header), the evacuated tube collector and the solar water heater. Concentrating systems include parabolic troughs, parabolic dishes, central receiver towers and concentrating PV. In a **solar tower power plant**, a field of heliostats focuses sunlight onto a receiver at the top of a tower; molten salt stores the heat and drives a steam turbine. Collector efficiency falls as the difference between absorber and ambient temperature rises relative to the incident radiation.

## Photovoltaic systems
**Classification:** standalone/off-grid, grid-connected and hybrid; crystalline silicon versus thin-film technologies.

**Principle of the solar cell:** photons with energy above the band gap create electron-hole pairs in a p-n junction; the built-in field separates them and drives current through an external load. The I-V characteristic has a short-circuit current Isc, open-circuit voltage Voc and a maximum power point. The fill factor is FF = Pmax/(Isc Voc), and efficiency is η = Pmax/(G × A).

**Advantages:** no moving parts, modular, silent, low maintenance and clean. **Disadvantages:** intermittent and diurnal output, large area requirement, storage cost, initial cost and temperature derating. **Applications:** rooftop systems, solar pumps, off-grid homes, street lights, satellites and building-integrated PV.

## Quick self-check
1. **Declination formula?** δ = 23.45 sin[360(284 + n)/365].
2. **Pyranometer vs pyrheliometer?** A pyranometer measures global or diffuse horizontal radiation; a pyrheliometer measures direct normal radiation.
3. **Fill factor?** FF = Pmax/(Isc × Voc).
