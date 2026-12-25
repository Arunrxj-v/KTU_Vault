# Transportation Systems Management (CET395) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Transportation planning predicts how travel demand will develop and evaluates options before money is committed. This module explains the classic four-step demand model, its inputs, and the link between land use and travel.

## The planning process
1. Define goals and study area.
2. Collect data - land use, population, employment, network inventory, travel surveys.
3. Forecast demand under alternatives.
4. Evaluate options (costs, benefits, equity, environment).
5. Implement and monitor, updating the plan as conditions change.

## The four-step model
**Trip generation** estimates the number of trips produced by and attracted to each zone from household and employment data. Typical factors: car ownership, income, household size.

**Trip distribution** matches origins to destinations, often with a gravity model:

**Tij = Pi × Aj × F(dij) / Σ(Aj × F(dij))**

where Tij is trips from zone i to j, Pi productions, Aj attractions and F(dij) a distance-decay function.

**Modal split** allocates person-trips among road, rail, bus, cycling and walking, based on relative travel time, cost, comfort and car ownership. Utility or logit models are common.

**Trip assignment** loads vehicle trips onto the network, balancing travel times across routes (all-or-nothing or equilibrium assignment). Outputs include link volumes and delays.

## Land use and transport interaction
Land use generates travel, and transport shapes land use by changing accessibility. A new metro line can raise land values and redevelopment near stations. Planning should therefore treat land use and transport together, not sequentially.

## Data sources and modern methods
Traditional data includes censuses, household travel surveys and cordon counts. Modern sources include mobile phone records, GPS traces, smart card data and automatic number-plate recognition. Activity-based models simulate individual day plans rather than aggregate flows.

## Evaluation
Options are compared using cost-benefit analysis (travel time savings, operating cost savings, accident reductions against capital and maintenance cost), plus environmental impact assessment and distributional analysis. Optimism bias and uncertainty should be tested with sensitivity analysis.

## Quick self-check
1. List the four steps of the classic demand model. - Trip generation, trip distribution, modal split and trip assignment.
2. In the gravity model, what does F(dij) represent? - The distance-decay factor describing how attraction falls with distance or time.
3. Give two modern data sources for travel surveys. - Mobile phone records and GPS traces (also smart card data, ANPR).
