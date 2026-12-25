# Optical Communication (EC405) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module deals with how fibers are manufactured, cabled and joined, and how their key parameters are measured. It covers three fabrication methods, cable construction, splices, connectors and couplers, and attenuation and dispersion measurement including the OTDR and the Mach-Zehnder interferometer.

## Fiber Fabrication Techniques
High-purity preforms are made first and then drawn into fiber at about 2000 °C.
- **Double crucible method:** core and cladding glasses are melted in two concentric crucibles and drawn together. It is simple and cheap but gives relatively high attenuation, suitable for short-distance multimode fiber.
- **Outside vapour phase oxidation (OVPO):** glass soot is deposited on the outside of a rotating mandrel from flame hydrolysis of SiCl4 and dopants; the porous preform is then consolidated and collapsed.
- **Modified chemical vapour deposition (MCVD):** reactant gases (SiCl4, GeCl4, O2) flow inside a rotating silica tube heated by a moving torch, depositing soot on the inner wall; the tube is collapsed into a solid preform. MCVD gives excellent index control and low loss.

## Optical Fiber Cables
Cables protect bare fiber against tension, bending, moisture and abrasion.
- **Single-fiber cables:** one fiber in a loose tube or tight buffer, with strength members (aramid yarn) and an outer jacket.
- **Multi-fiber cables:** several fibers arranged in loose tubes, ribbons or slotted cores, typically up to dozens of fibers.
Common designs include loose-tube, tight-buffered, ribbon and armored cables. Mechanical requirements include controlled tensile load, bend radius and temperature range.

## Optical Fiber Connections
- **Splices:** permanent joints. Fusion splicing melts the fiber ends with an electric arc (low loss, about 0.05 dB); mechanical splicing aligns and locks the ends with index-matching gel.
- **Connectors:** removable joints such as SC, LC, ST and FC, with typical losses of 0.3-0.75 dB. Key parameters are insertion loss, return loss and repeatability.
- **Couplers:** distribute optical power between fibers - fused biconical taper couplers, star couplers and directional (WDM) couplers. Their performance is described by splitting ratio, excess loss, insertion loss and isolation.

## Optical Fiber Measurements
- **Attenuation measurement:** the cut-back method compares output power for a long and a short (reference) length: α = (10/L)·log10(P1/P2). Insertion-loss measurement uses a source and power meter.
- **Dispersion measurement:** pulse-delay or phase-shift methods, or interferometric techniques, determine chromatic dispersion versus wavelength.
- **Mach-Zehnder (MZ) interferometer:** the input is split into two arms, one containing the fiber under test, and recombined; a tunable source produces interference fringes whose spacing gives group delay and hence dispersion.
- **Optical Time Domain Reflectometer (OTDR):** launches narrow pulses and measures backscattered Rayleigh light versus time. Its trace shows splice/connector losses, fiber attenuation, and fault distance and reflectance. Applications include cable installation verification, fault location, splice-loss measurement and link monitoring. **Exam tip:** the OTDR is the classic long-answer question - explain the trace and its dead zone.

## Quick self-check
1. Which fabrication method deposits soot inside a silica tube? - MCVD.
2. What is the approximate loss of a good fusion splice? - About 0.05 dB.
3. What does an OTDR measure? - Backscattered light versus time, giving attenuation and fault locations along a fiber.
