# Engineering Hydrology (CE372) - Module 5

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Groundwater is the part of the hydrologic cycle stored in and moving through aquifers, and statistical analysis is how hydrologists handle the variability of rainfall and streamflow. This final module covers aquifer basics, well hydraulics, and the statistical and design tools used in water-resources planning.

## Groundwater basics
**Definition:** water occurring in the saturated zone below the water table.

- **Porosity (n):** fraction of void space; **specific yield (Sy):** drainable fraction; **specific retention** is the rest.
- **Aquifer types:** unconfined, confined (artesian), leaky; aquiclude, aquitard, aquifuge.
- **Darcy's law:** **Q = -K A dh/dl**, where K is hydraulic conductivity, A the cross-sectional area and dh/dl the hydraulic gradient.

Key point: velocity in Darcy's law is the specific discharge (q = Q/A); the seepage velocity is v = q/n.

**Exam tip:** in a gravel/sand aquifer K is high; in clay it is very low - useful when classifying layers.

## Well hydraulics
- **Dupuit assumptions** lead to the equilibrium (Thiem) equation for steady flow:
  **Q = 2π K H (h2 - h1) / ln(r2/r1)** for a confined aquifer,
  and Q = π K (h2² - h1²)/ln(r2/r1) for an unconfined aquifer.
- **Theis (1935)** and the Cooper-Jacob approximation describe transient drawdown from pumping tests.
- Well interference, radius of influence and specific capacity (Q/drawdown) are practical design quantities.

Key points:
- A pumping test gives transmissivity T = Kb and storativity S.
- Drawdown near a well follows a cone of depression.

## Hydrology statistics
- Basic statistics: mean, standard deviation, coefficient of variation, skewness.
- Return period T = 1/(1 - P(X < x)).
- Frequency distributions: normal, lognormal, Gumbel (EV1), log-Pearson III.
- Goodness of fit is checked graphically or with tests such as chi-square.

Key points:
- Hydrologic data are commonly positively skewed, so log transforms help.
- Record length controls the reliability of extreme estimates.

## Hydrologic design and applications
- **Reservoir capacity and yield:** mass curve and sequent-peak methods; live storage from demand and inflow.
- **Drought analysis:** deficit volumes and durations from streamflow records.
- **Hydropower, irrigation and water supply:** design flows come from flow-duration curves.
- **Flood and drainage design:** combine rainfall statistics with runoff models.
- **Remote sensing and GIS** now support land-use, rainfall and water-resource mapping.

**Exam tip:** a flow-duration curve (Q vs percent exceedance) quickly gives dependable flow, e.g. 75% dependability for irrigation.

## Quick self-check
1. Define specific yield and specific retention.
   - Specific yield is the drainable pore volume fraction; specific retention is the water held against gravity.
2. State Darcy's law and its assumptions.
   - Q = -K A dh/dl; laminar, steady flow through a homogeneous porous medium.
3. What return period corresponds to a cumulative probability of 0.9?
   - T = 1/(1 - 0.9) = 10 years.
