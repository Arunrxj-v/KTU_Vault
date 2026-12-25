# URBAN TRANSPORTATION PLANNING (221TCE009) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*
## Module overview
This module covers the middle and final stages of the four-stage model: distributing generated trips between origins and destinations, splitting them among modes, and assigning them to the road network. Each stage uses the output of the previous one, so errors accumulate through the sequence.

## Trip distribution
Trip distribution answers "where do the trips go?" - it converts productions and attractions into an origin-destination (O-D) matrix.

**Growth factor methods.** The existing O-D matrix is multiplied by factors derived from future growth:
- *Uniform factor:* T'ij = f·Tij.
- *Average factor:* f = (Pi/P + Aj/A)/2.
- *Fratar (iterative) method:* factors are applied and re-adjusted iteratively until row and column totals match predicted productions and attractions. It is the most accurate of the simple methods but cannot add trips to cells that are zero today.

**Synthetic methods.**
- **Gravity model:** Tij = Ai·Oi·Bj·Dj·f(Cij), where Oi and Dj are productions and attractions, Cij is the impedance (time or cost), f(C) is a deterrence function (e.g. e^(-βC) or C^(-n)), and Ai, Bj are balancing factors. It is like gravitational attraction: more trips for larger zones and shorter distances.
- **Opportunity model:** trips stop at the first destination whose opportunities satisfy the traveller's needs - destinations are ranked by impedance and cumulative opportunities are used. It reflects behaviour ("satisfice at the first acceptable destination") rather than pure distance decay.

## Modal split
Modal split divides person trips among modes (walk, two-wheeler, car, bus, rail).
**Factors influencing modal split:** trip purpose and length, travel time and cost, relative comfort and reliability, income and car ownership, land-use density, parking, safety, and transit accessibility.
**Types of mode-split models:**
- **Trip-end:** splits trips before distribution, at the production end - suitable only where modes are not interchangeable (e.g. captive transit users).
- **Trip-interchange:** splits after distribution, on each O-D pair, so it can respond to the relative service offered between zones.
- **Logit model:** a disaggregate choice model where P(i) = e^(Vi) / Σ e^(Vj), with utility Vi often a linear function of time, cost and comfort. It is behavioural, handles many alternatives, and is the standard modern approach.
A **diversion curve** plots the share taken by transit against the ratio of transit time/cost to car time/cost.

## Traffic assignment
**Purpose:** to load the O-D vehicle trips onto the network, giving link flows used for capacity design, level of service, and air/noise impact.
**Elements of transportation networks:** nodes (junctions/centroids) and links (road segments), each with length, speed, capacity and a travel-time function.
**Methods:**
- *All-or-nothing:* all vehicles take the minimum-time path; simple but produces unrealistic overloads.
- *Incremental assignment:* total demand is loaded in portions, with travel times updated after each load.
- *Capacity restraint:* travel time rises with volume/capacity (BPR function t = t0[1 + α(V/C)^β]), so congested links attract fewer users.
- *User equilibrium:* iteratively finds the state in which no user can reduce travel time by changing route (Wardrop's first principle). Algorithms include the Frank-Wolfe method.

**Exam tip:** Be ready to state the gravity model formula and to explain the difference between all-or-nothing and equilibrium assignment in words.

## Quick self-check
1. **What does the Fratar method improve over a uniform growth factor?** It iterates so that both row and column totals match the predicted productions and attractions.
2. **Why is trip-interchange mode split more policy-sensitive?** It considers the relative service (time/cost) of modes between each O-D pair, so improvements to transit on a corridor change its share.
3. **State Wardrop's first principle.** At equilibrium no traveller can reduce their travel time by unilaterally changing route.
