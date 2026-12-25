# Energy Engineering And Management (MR364) - Module 4

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers the economics used to decide between energy-conservation and supply projects: costs and tariffs, simple payback, net present value, internal rate of return, life-cycle costing, and the effects of depreciation, tax and uncertainty.

## Costs and tariffs
Project economics compares **initial (capital) cost** with **annual savings**. Energy cost = energy used × tariff, where industrial tariffs include energy charges, demand charges (per kVA or kW of maximum demand), power-factor penalties and taxes. Time-of-day tariffs make load shifting valuable. Annual savings = energy saved × tariff (plus reduced demand charges).

## Simple payback
Payback period (years) = initial investment / annual net savings.

It is easy to compute and understand, and it screens projects quickly, but it ignores the time value of money and everything after payback. A 2-year payback is usually attractive; 8 years needs justification.

## Time value of money
Money today is worth more than money later. With discount rate i over n years:
- Present worth factor: P = F / (1 + i)^n
- Uniform series present worth: P = A [(1 + i)^n - 1] / [i (1 + i)^n]

where F is a future amount and A an annual amount.

## Net present value (NPV)
NPV = -Initial cost + Σ_{t=1..n} (Annual net savings) / (1 + i)^t (+ salvage / (1 + i)^n)

A positive NPV means the project earns more than the discount rate and should be accepted; among alternatives, the highest NPV wins. NPV accounts for the project's whole life and is the most reliable criterion.

## Internal rate of return (IRR)
The IRR is the discount rate that makes NPV = 0. If IRR > required return (cost of capital), the project is acceptable. IRR is intuitive as a percentage but can be ambiguous with non-conventional cash flows.

## Life-cycle costing (LCC)
LCC sums all costs over the life of an option:

LCC = Capital + Present worth of energy + Present worth of operation/maintenance - Present worth of residual value

The cheapest first cost is often not the cheapest option: a more efficient motor or LED lamp has a higher price but a lower total cost. This is the standard justification for efficiency investments.

## Depreciation, tax and subsidies
Depreciation spreads the capital cost over its life (straight-line or declining balance) and reduces taxable income. Investment tax credits, accelerated depreciation and subsidies can shorten payback. Cash-flow after tax should be used for the final decision.

## Risk and sensitivity
Future energy prices, savings estimates and uptime are uncertain. Sensitivity analysis varies one parameter at a time, scenario analysis combines them, and a break-even calculation asks how high prices must be for NPV = 0. Risk is managed with conservative estimates, energy price escalation clauses, maintenance contracts and measurement and verification.

## Quick self-check
1. **A project costs Rs 10 lakh and saves Rs 2.5 lakh/year. Payback?** 4 years.
2. **Which criterion accounts for the full project life and time value?** NPV.
3. **What does IRR greater than the cost of capital indicate?** A financially acceptable project.

**Exam tip:** For numerical questions, list cash flows by year, discount each one, then sum - show the table, not just the answer.
