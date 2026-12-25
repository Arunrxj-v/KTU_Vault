# ENERGY MANAGEMENT AND AUDITING (EE474) - Module 4
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 4 covers the economic tools used to decide whether an energy conservation measure is worth implementing, and the role of computer-aided energy management systems.

## Energy economics
**Economic analysis methods:** simple payback, average rate of return, net present value (NPV), internal rate of return (IRR), benefit-cost ratio and life-cycle costing. The choice depends on whether the time value of money and the full life of the asset are considered.

**Cash flow model:** list the initial investment, annual energy savings, operating and maintenance costs, taxes, and salvage value for each year. A cash flow is negative at investment and positive when savings exceed costs.

**Time value of money:** money today is worth more than the same money later, because it could earn interest.

`FV = PV (1 + i)^n` and `PV = FV / (1 + i)^n`

where i is the discount rate and n the number of years.

**Evaluation of proposals:** estimate savings reliably, include all costs, discount future cash flows, compare alternatives, and screen for non-financial benefits.

## Common economic criteria
- **Pay-back period:** `PBP = initial investment / annual net savings`. Simple and intuitive, but ignores cash flows after payback. The discounted payback uses present values.
- **Average rate of return:** `ARR = average annual profit / average investment × 100%`. Easy to compute, ignores timing.
- **Internal rate of return (IRR):** the discount rate at which NPV = 0. It expresses the project's own return; accept if IRR exceeds the required rate. It is found iteratively or by interpolation.
- **Present value (NPV) method:** `NPV = Σ_t CF_t/(1+i)^t − C0`. Positive NPV means the project adds value; it is the preferred criterion for mutually exclusive projects.
- **Life-cycle costing:** `LCC = capital cost + Σ operating, maintenance and disposal costs/(1+i)^t`. It compares alternatives over the whole life, not just the first cost - important for efficient equipment that costs more initially.

*Example:* an investment of ₹1,00,000 saving ₹30,000/year has a simple payback of 3.3 years; at 10% discount rate, NPV over 5 years is positive, so it is attractive.

## Computer-aided Energy Management Systems
An EMS is a computer-based system that collects meter and sensor data, monitors energy use, controls loads and reports performance. Functions:

- Real-time monitoring and trending of energy consumption
- Load management and demand control
- Alarm generation and fault detection
- Sub-metering and benchmarking by area or process
- Automatic report generation and historical analysis
- Integration with BMS/SCADA for closed-loop control

Benefits include fast identification of inefficiencies, accurate baselines for verifying savings, and automated demand reduction, while costs are hardware, software, integration and skilled operation.

## Quick self-check
1. *Which criterion accounts for the time value of money over the full project life?* NPV (or IRR / discounted payback / life-cycle costing), unlike simple payback.
2. *What does an IRR greater than the required rate imply?* The project is economically acceptable; its NPV at the required rate is positive.
3. *Why is life-cycle costing useful for energy-efficient equipment?* It compares total costs over the whole life, showing that higher first cost may be cheaper overall due to lower operating costs.
