# URBAN TRANSPORTATION PLANNING (221TCE009) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module connects transport with land use, presents the Lowry land-use model, and turns to sustainable mobility: transit-oriented development, demand management, mobility plans and GIS. It closes the loop from forecasting to policy.

## Transportation and land use
Land use generates trips, and transport shapes land use: a new metro line raises land values and attracts dense development near stations, while a highway encourages dispersal. This two-way interaction means that transport and land-use plans must be prepared together. **Urban activity analysis** locates where people live, work, shop and learn, and therefore where trips begin and end. **Transportation impacts on the activity system** include changes in accessibility, property values, business location, and social equity, as well as negative impacts such as noise and severance.

## Land use models
Land-use models predict the future distribution of households, employment and activities. **Selection of a model** depends on data availability, the planning question, transparency required, and cost. Common families are spatial-interaction (Lowry-type), econometric, and optimisation models.

**Lowry model - structure and features.** It was developed for the Pittsburgh region and is a gravity-based model of urban activity. It starts with *basic employment* (export-driven, located exogenously), then allocates *population* (residents) near it, then *service employment* to serve the population, and iterates until convergence. Its main features: it treats the city as a system of interacting sectors, uses accessibility to explain location, and is transparent and easy to compute; weaknesses are its static nature, simple behavioural assumptions and dependence on exogenous basic employment.

**Model equation system (schematic):**
- Population in zone i: Pi = Σj Aj · Ej · f(cij)
- Service employment: Ej = a·Pi (a = service employment per capita)
- Activity totals: A = basic + service employment
- Accessibility term: f(cij) is a distance-decay function on travel cost cij, with balancing factors so that totals are conserved.

## Sustainable transportation
**Features:** low emissions, safety, affordability, equity, efficient use of energy and land, and health benefits. **Facilities:** pedestrian paths, cycle tracks, bus priority lanes, metro/rail, park-and-ride, and accessible interchange.

**Transit Oriented Development (TOD):** compact, mixed-use development within walking distance (about 400-800 m) of a transit station, designed so that people can live, work and shop without a car.

**Non-transport solutions to transport problems:** land-use planning that shortens trips, telecommuting, online delivery of services, staggered working hours, and pricing.

**Transportation demand management (TDM):** policies that shift or reduce demand - congestion pricing, parking charges, fuel taxes, HOV lanes, employer trip-reduction plans, and incentives for transit and cycling.

**Quick response techniques for demand estimation:** small-sample, fast, low-cost methods (short cordon counts, screen-line surveys, rapid O-D estimation from registration and occupancy data) used when a full study is too slow or costly.

**Comprehensive Mobility Plan (CMP):** a long-term plan for a city's mobility. **Objectives:** safe, efficient, inclusive and sustainable movement, with a clear vision and measurable targets. **Activities involved:** data collection and review, travel demand analysis, identification of problems and corridors, multi-modal proposals (walk, cycle, bus, rail, IPT, freight), prioritisation, phasing, costing and monitoring.

**Application of GIS in transport planning:** digital maps of networks and zones; overlay analysis of land use and accessibility; shortest-path and network analysis; spatial databases for surveys; visualisation of flows and scenarios; and maintenance of asset inventories.

**Exam tip:** A common 9-mark question is "Explain Lowry's model with its equations and limitations" - draw the flow diagram (basic employment → population → service employment, iterated) and state the conservation constraints.

## Quick self-check
1. **What drives the Lowry model?** Exogenous basic employment, which attracts population and then service employment through gravity-type accessibility, iterated to convergence.
2. **Define TOD.** Compact, mixed-use, pedestrian-friendly development within walking distance of high-quality transit.
3. **Give two TDM measures.** Congestion pricing and parking charges (also transit incentives, HOV lanes, flexible hours).
