# Illumination Technology (EET463) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies lighting design outdoors: streets, floodlit surfaces and sports areas, tunnels, aesthetic installations and hazardous locations. It closes with energy-efficient controls and an introduction to DIALux and Relux, which are self-study tools. Answers should combine qualitative requirements with the relevant calculation.

## Street lighting
**Definition:** Pole-mounted lighting that gives visibility to drivers and pedestrians.
- **Terms:** mounting height, overhang, spacing (S), tilt, average road luminance, uniformity (`Uo = Lmin/Lavg`), threshold increment, S/H ratio.
- **Levels:** arterial roads highest (~20-30 lux or 1.5-2 cd/m^2), residential ~5-10 lux, footpaths ~5 lux; IS 1944 gives classes A1-E.
- **Fixtures:** post-top and cobra-head lanterns, asymmetric street optics, LED modules, bollards.
- **Arrangements:** single-side, opposite, staggered, central twin, suspended.
- **Requirements:** adequate luminance, uniformity, glare control, good CRI, efficiency, durability.
- **Calculation:** `Eavg = (Phi x CU x MF)/(W x S)`, with `N = length/S`.

**Exam tip:** state whether you are designing by luminance (wet road) or illuminance.

## Flood lighting
**Definition:** Broad-beam projectors illuminate large surfaces - facades, monuments, grounds, yards.
- **Terms:** beam angle, throw distance, aiming point, beam spread, efficiency, maintenance factor, uniformity.
- **Fixtures:** symmetric/asymmetric projectors, narrow to wide beam, metal halide or LED, wall-washers.
- **Selection:** beam width from throw and target size; high CRI for facades; efficacy and life for cost.
- **Aiming:** aim at the far edge and about two-thirds to three-quarters of the height, not the top; cross-aim adjacent units.
- **Calculation:** `N = (E x A)/(Phi x CU x MF)`, checking each beam's coverage.

**Exam tip:** the aim point and light-pollution argument are often asked together.

## Tunnel lighting
**Definition:** Lighting that manages the sharp change from daylight to the dark tunnel interior.
- **Zones:** access, threshold, transition, interior, exit.
- Threshold luminance depends on the outside adaptation luminance (L20), then tapers through the transition.
- **Schemes:** symmetric, counter-beam (contrast for small objects, glare risk), pro-beam (large objects, less glare).
- Night lighting is much lower, based on the interior level; the exit gets a boost for re-adaptation.
- Wall luminance, uniformity and glare control matter alongside road illuminance.

**Exam tip:** a labelled sketch of the five zones with a luminance gradient earns most of the marks.

## Aesthetic lighting, safety, sports and hazardous areas
**Definition:** Lighting for appearance, safety or specialised activity.
- **Monuments/parks:** uplighting, grazing, silhouette with hidden fixtures; consistent colour temperature; control spill.
- **Public safety:** earthing, IP-rated enclosures, cut-off optics, glare control, emergency backup.
- **Sports lighting:** high horizontal and vertical illuminance with uniformity; flicker-free for broadcast and slow motion.
- **Hazardous areas:** Ex-rated flameproof luminaires, suitable IP, protected circuits - light must never ignite.

## Energy-efficient lighting and controls
**Definition:** Controls deliver light only when and where it is needed.
- **Dimmers** match output to need, especially with LED and electronic gear.
- **Motion/occupancy sensors** suit corridors, toilets and parking.
- **Photo sensors** implement daylight harvesting.
- **Timers and astronomical clocks** schedule outdoor lighting by sunrise and sunset.
- Further savings: LED retrofits, high-efficacy luminaires, zoning, realistic maintenance factors, BMS integration.
- A corridor with 50% dimming plus occupancy control can save roughly half its lighting energy.

**Exam tip:** present each strategy with its sensor, application and typical saving in a table.

## Lighting design software (self study)
**Definition:** DIALux and Relux are free programs that calculate and visualise lighting.
- **DIALux evo:** interiors, exteriors, streets, emergency; uses manufacturer luminaire catalogues and photometric files.
- **ReluxDesktop:** similar workflow with its own catalogue and rendering.
- Inputs: IES/LDT photometric data, room geometry, reflectances, maintenance factor.
- Outputs: false-colour illuminance/luminance plots, point tables, UGR, energy report and documentation.
- Results are only as good as the input data, so check them against hand calculations.

**Exam tip:** name the inputs and outputs explicitly - that is usually all the marks require.

## Quick self-check
1. **Why limit the S/H ratio in street lighting?** It keeps illuminance uniform between poles.
2. **Name the five tunnel zones.** Access, threshold, transition, interior, exit.
3. **List three energy-saving controls.** Dimmers, occupancy sensors, daylight photo sensors (timers also valid).
