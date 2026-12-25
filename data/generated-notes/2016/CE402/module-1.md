# Environmental Engineering II (CE402) - Module 1
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module introduces wastewater engineering: sewage and sewerage systems, the need for wastewater management, sources and flow rates, and the physical, chemical and biological characteristics of sewage. It then covers estimation of wastewater quantity, dry-weather and storm flows, relative stability and population equivalent.

## Sewage, sewerage and systems of sewerage
- **Sewage** is the liquid waste from domestic, commercial and industrial premises, together with groundwater infiltration and storm inflow where permitted.
- **Sewerage** is the entire system of pipes, manholes, pumps and appurtenances that conveys sewage.
- **Systems of sewerage:**
  - **Separate system:** one sewer for sewage, another for storm water; best treatment performance, higher cost.
  - **Combined system:** a single sewer carries both; economical but during storms a large volume reaches the treatment plant or overflows.
  - **Partially separate system:** sewage plus part of the storm water (e.g., from roofs).
- **Need for wastewater management:** protect public health from pathogens, protect water bodies from oxygen depletion and eutrophication, prevent soil and groundwater contamination, and enable resource recovery (water, sludge, biogas).

## Sources, flow rates and domestic wastewater
- Sources: domestic (toilets, sinks, baths), industrial, commercial/institutional, and infiltration/inflow.
- **Domestic wastewater** contains human excreta, soap, food residues and paper; per-capita flow in Indian practice is typically 135-150 lpcd for water supply, with about 70-80% returning as sewage.
- Flow rates vary diurnally, seasonally and with infiltration; design must use peak factors, not averages.

## Sewage characteristics
- **Physical:** colour, odour, turbidity, temperature, total solids (suspended, dissolved, settleable), and specific gravity.
- **Chemical:** pH, alkalinity, chlorides, nitrogen (organic, ammonia, nitrite, nitrate), phosphorus, sulphates, oils and grease, metals; plus aggregate organic measures BOD, COD and TOC.
- **Biological:** bacteria, viruses, protozoa, helminths; faecal coliforms (MPN method) are the standard indicator.
- **BOD (Biochemical Oxygen Demand):** oxygen consumed by microbes while oxidising organic matter. **First-stage BOD** is carbonaceous oxidation (nitrogenous oxidation typically begins later). At 20°C, the first-stage BOD is `BOD_t = L0(1 - e^(-k t))`, with `L0` the ultimate carbonaceous demand and `k ≈ 0.23 /day` often used for sewage; `BOD5` is measured over 5 days.
- **COD (Chemical Oxygen Demand):** oxygen equivalent of all chemically oxidisable matter, measured with dichromate in acid; COD > BOD, and the ratio indicates biodegradability (BOD5/COD < 0.3 means poorly biodegradable).

**Exam tip:** Explain why BOD5 is less than ultimate BOD, and why COD is always greater than BOD.

## Estimation of wastewater quantity
- **Dry weather flow (DWF):** average sewage flow excluding storm water, roughly `DWF = (water supply × ~0.8) + infiltration`; design peak = DWF × peak factor (often 2-3).
- **Storm water flow:** computed from rainfall intensity and area using the rational method `Q = C·i·A` (C = runoff coefficient, i = intensity, A = area), or from standards such as the intensity-duration-frequency curves of Indian practice.
- **Time of concentration:** time for runoff from the most distant point of the catchment to reach the point considered; it sets the storm duration used in design.
- **Relative stability:** an indicator of how stable (biologically oxidised) sewage is; `S = 100(1 - 0.794^t)` where `t` is the time in days at 20°C for methylene blue to be decolourised, and `S` approaches 100 for well-treated effluent.
- **Population equivalent (PE):** converts industrial organic load to equivalent persons, using 54 g BOD per capita per day: `PE = BOD of industrial waste (g/day) / 54`.

**Exam tip:** PE and DWF are standard numerical questions - remember the 54 g BOD/capita/day convention.

## Quick self-check
1. Which sewerage system is most economical in a combined city? — The combined system (one sewer for both sewage and storm water).
2. Why is COD greater than BOD? — COD oxidises all chemically oxidisable matter, including non-biodegradable substances.
3. Define population equivalent. — Industrial BOD load expressed as the number of persons producing the same BOD (54 g/day each).
