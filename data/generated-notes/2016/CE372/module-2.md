# Engineering Hydrology (CE372) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Not all rainfall becomes runoff; much of it is abstracted by interception, evaporation, transpiration and infiltration. This module covers the estimation of those losses and the conversion of gross rainfall into effective rainfall, the input to runoff and flood calculations.

## Interception and depression storage
- **Interception** is rainfall caught by vegetation, litter and buildings and evaporated before reaching the ground.
- **Depression storage** is water trapped in surface hollows that later infiltrates or evaporates.

Key points:
- Interception depends on canopy type, storm size and intensity; it is significant for small storms.
- Depression storage is a few millimetres on most surfaces but can be much larger in paddy fields.
- Both reduce the volume of water available for runoff and are treated as initial abstractions.

**Exam tip:** in small catchments the initial abstraction is often grouped as Ia in the SCS curve-number method.

## Evaporation
**Definition:** the change of water from liquid to vapour at a free surface.

- Dalton's law describes the mass-transfer approach: **E = k (es - ea)**, where es is saturated vapour pressure at the water temperature and ea is the actual vapour pressure.
- Pan evaporation is measured with a US Class A pan; the pan coefficient (typically 0.7-0.8) converts it to lake evaporation.
- Empirical estimates include the Blaney-Criddle, Penman and Priestley-Taylor formulas.
- Evaporation increases with temperature, wind, sunshine and dryness of the air, and decreases with humidity.

**Exam tip:** state that a pan reads higher than a lake, so it is multiplied by a coefficient less than one.

## Evapotranspiration
- **Potential evapotranspiration (PET)** is the water loss from a well-watered vegetated surface.
- **Actual ET** is limited by available soil moisture; it falls below PET in dry periods.
- The FAO-56 Penman-Monteith equation gives reference ET (ET0); crop ET is **ETc = Kc × ET0**, with Kc the crop coefficient.

Key point: PET is high in summer, but actual ET is governed by soil-water availability - a distinction often forgotten in exams.

## Infiltration
**Definition:** the entry of water into the soil surface.

- Horton's equation: **fp = fc + (fo - fc) e^(-kt)**, where fo = initial rate, fc = final rate and k = decay constant.
- Philip's equation: **fp = 0.5 S t^(-0.5) + A**, with S the sorptivity and A the steady rate.
- Measured with a double-ring infiltrometer.
- Depends on soil texture and structure, initial moisture, vegetation, rainfall intensity and compaction.

**Exam tip:** infiltration capacity falls exponentially towards fc; cumulative infiltration is the area under the fp-t curve.

## φ-index and effective rainfall
The **φ-index** is the uniform loss rate that gives the observed direct runoff:
**φ = (P - R) / te**
where P = total rainfall, R = direct runoff depth and te = duration of rainfall excess.

Example: a 6-hour storm of 60 mm produces 18 mm runoff, so φ = (60 - 18)/6 = 7 mm/h.

- Effective rainfall (rainfall excess) equals the direct runoff depth and is obtained by subtracting losses from the hyetograph.
- The W-index refines the φ-index by subtracting initial abstraction.

## Quick self-check
1. Distinguish evaporation, transpiration and evapotranspiration.
   - Evaporation is loss from free water and soil; transpiration is loss through plants; evapotranspiration is their combined loss from a vegetated surface.
2. Write Horton's infiltration equation and define each symbol.
   - fp = fc + (fo - fc)e^(-kt); fo initial capacity, fc final capacity, k decay constant, t time.
3. Compute the φ-index for 80 mm rain in 5 h producing 30 mm runoff.
   - φ = (80 - 30)/5 = 10 mm/h.
