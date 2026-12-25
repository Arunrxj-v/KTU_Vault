# Traffic Engineering and Management (CE366) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module defines the fundamental traffic-stream variables and their relationships, presents the classic flow models, and surveys the regulations that govern road users under the Motor Vehicles Act.

## Fundamental Parameters of Traffic Flow
- **Speed (v):** distance per unit time, in km/h.
- **Volume/flow (q):** vehicles passing a point per unit time, in veh/h.
- **Density (k):** vehicles per unit length, in veh/km.
- **Travel time:** time to traverse a section; the reciprocal relation with speed.
- **Headway (h):** time gap between successive vehicles; **spacing (s):** distance gap.
The basic relation is q = k v. Headway and spacing convert to flow and density: h = 3600/q seconds and s = 1000/k metres.

**Exam tip:** Remember q = k v and the headway/spacing conversions; most numericals start there.

## Time Mean Speed, Space Mean Speed and the Time-Space Diagram
- **Time mean speed (v_t):** the arithmetic average of speeds of vehicles passing a point: v_t = (1/n) Σ v_i.
- **Space mean speed (v_s):** the harmonic mean, based on average travel time over a stretch: v_s = n / Σ(1/v_i).
- Space mean speed is the speed that appears in the density relation q = k v_s.
- Approximate relation: v_t ≈ v_s + σ²/v_s, where σ² is the variance of speeds, so v_t is normally larger.
- A time-space diagram plots distance against time; the slope of a vehicle trajectory is speed, and horizontal or vertical gaps give headway and spacing.

**Exam tip:** v_s ≤ v_t always, and only v_s is used in q = k v.

## Fundamental Diagrams of Traffic Flow
- The speed-density diagram decreases from free-flow speed v_f to zero at jam density k_j.
- The flow-density diagram is an inverted parabola-like curve rising to capacity q_max and falling to zero at k_j.
- The flow-speed diagram rises and then falls, with capacity at an intermediate speed.
- Capacity is the maximum flow, and at that point the speed is roughly half the free-flow speed in the Greenshields model.
- These diagrams describe equilibrium traffic states and are used for design and analysis.

**Exam tip:** Be able to sketch all three diagrams and mark v_f, k_j and q_max.

## Single-Regime Models – Greenshields and Greenberg
- **Greenshields linear model:** v = v_f (1 - k/k_j). Then q = v_f k - (v_f/k_j) k², and q_max = v_f k_j / 4 at k = k_j/2 and v = v_f/2. It is simple but assumes a linear speed-density relation.
- **Greenberg logarithmic model:** v = v_m ln(k_j/k), so q = v_m k ln(k_j/k), with q_max = v_m k_j / e at k = k_j/e. It fits congested conditions better but fails at low density, where speed goes to infinity; k must be less than k_j and greater than zero.

**Exam tip:** Derive q_max from q = k v by differentiation for each model.

## Multi-Regime Models – Two and Three Regime Linear Models
- Traffic behaviour differs between free-flow and congested conditions, so one equation may not fit the whole range.
- A two-regime model uses one relation for free flow and another for congested flow, joined at a transition point.
- A three-regime model adds a separate transition or capacity regime between them.
- The models are calibrated from field speed-density data, and the fit is checked by how well the capacity region is represented.
- Their advantage is better accuracy over the full range; the disadvantage is more parameters.

**Exam tip:** Explain why the regimes are needed: the single model fails at one end of the range.

## Traffic Regulations and the Motor Vehicles Act
- The Motor Vehicles Act provides the legal framework for vehicle registration, licensing, insurance, traffic offences and penalties in India.
- **Regulation of speed:** speed limits by road type and condition, and enforcement by police and electronic devices.
- **Regulation of vehicles:** registration, fitness certification, pollution control, lighting and safety equipment.
- **Driver regulations:** licensing, medical fitness, alcohol limits, and rules on documents.
- **General traffic rules:** keep left, overtaking rules, right of way, use of signals and horns, and pedestrian priority.
- **Parking regulations:** restricted and paid parking, no-parking zones and enforcement.
- Enforcement includes fines, detention, licence suspension and court action.

**Exam tip:** Link each regulation to its purpose: safety, order and capacity.

## Quick self-check
1. Which speed enters q = k v? — Space mean speed.
2. What is the capacity of the Greenshields model? — q_max = v_f k_j / 4.
3. Why does Greenberg's model fail at low density? — Speed tends to infinity as k approaches zero.
