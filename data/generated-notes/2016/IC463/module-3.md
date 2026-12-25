# Aerospace Engineering And Navigation Instrumentation (IC463) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Radio and satellite navigation provide absolute references that bound inertial drift. This module describes the ground-based aids used in aviation and the satellite systems that have become the primary global positioning source, together with their error and integrity concepts.

## Ground-based radio navigation
- VOR (VHF omnidirectional range): a ground station radiates a rotating pattern; the receiver compares phases to determine the magnetic bearing from the station. Range ~200 km, VHF line-of-sight.
- DME (distance measuring equipment): the aircraft interrogates a ground transponder and times the round trip; distance = c Δt / 2. Paired with VOR as VOR/DME.
- NDB/ADF: non-directional beacon and automatic direction finder at LF/MF; simple but sensitive to static interference.
- ILS (instrument landing system): localiser gives lateral guidance, glide slope gives vertical guidance, and marker beacons give range cues for precision approach.
- Radar altimeter: measures height above ground using a frequency-modulated continuous wave (FMCW) radar.
- Secondary surveillance radar and transponders provide identity, altitude and (with Mode S/ADS-B) position.

**Exam tip:** Distinguish localiser (lateral, runway centreline) from glide slope (vertical, typically 3°).

## Satellite navigation fundamentals
GNSS receivers determine position by trilateration.

- The GPS constellation has nominally 24+ satellites in six orbital planes at about 20 200 km altitude.
- Segments: space, control and user.
- The receiver measures pseudo-range ρ = c(t_r − t_s), which includes clock offsets: ρ = d + c(δt_r − δt_s) + ionospheric + tropospheric.
- Four unknowns (x, y, z, clock) require at least four satellites.
- Signals: L1 (1575.42 MHz) and L2/L5 for civil and dual-frequency use.

Example: an error of 1 μs in timing corresponds to about 300 m of range error.

**Exam tip:** Why four satellites? Three for position, one to solve the receiver clock bias.

## Errors, accuracy and integrity
- Ionospheric and tropospheric delay (largely corrected by models or dual frequency).
- Ephemeris and satellite clock errors.
- Multipath and receiver noise.
- Geometric dilution of precision (GDOP) amplifies range errors: error ∝ HDOP × σ.
- Augmentation: SBAS (WAAS, EGNOS) for aviation, GBAS, and differential GPS improve accuracy and integrity.

**Exam tip:** GDOP depends only on satellite geometry; a low HDOP means a good spread of satellites.

## Integration with other systems
GNSS is commonly fused with INS in a Kalman filter, providing long-term accuracy for the inertial solution while GNSS receives short-term smoothing and continuity during outages. ADS-B broadcasts aircraft position derived from these combined sources.

## Quick self-check
1. What does DME measure? - Slant range from aircraft to ground station by round-trip timing.
2. Why do GPS receivers need four satellites? - To solve three position coordinates plus receiver clock offset.
3. What is GDOP? - Geometric dilution of precision, the amplification of ranging errors due to satellite geometry.
