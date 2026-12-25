# ENERGY MANAGEMENT AND AUDITING (EE474) - Module 2
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Module 2 applies energy management to electrical utilities: transmission and distribution losses, lighting, motors, demand-side management, power factor improvement and ancillary services.

## Transmission and distribution
Power is lost in conductors (`I²R`), transformers (core and copper losses), and through corona and poor connections; some losses are commercial (theft, metering). **Cascade efficiency** is the product of the efficiencies of each stage:

`η_cascade = η_gen × η_trans × η_dist × η_sub × η_util`

so a chain of 95% stages loses about 22% of the input over five stages. Improvement: higher voltage, reactive compensation, reconductoring, loss-reducing transformers, load balancing.

## Lighting
Key metrics: luminous flux (lumens), illuminance (lux = lm/m²), efficacy (lm/W), lifetime, colour rendering. Modern sources - LED, CFL, metal halide, induction - greatly exceed incandescent lamps in efficacy and life. **Energy conservation:** use daylight, occupancy and daylight sensors, efficient luminaires and electronic ballasts, task lighting, and maintenance (cleaning, lamp replacement).

## Motors
Energy-efficient motors use better magnetic steel, thinner laminations, larger conductors, optimised air gaps and improved cooling. Efficiency classes (IE1-IE4) show the present status; IE3 is common. **Techniques for improvement:** quality design and materials, correct sizing, and power-electronics drives.

**Load matching:** motors are most efficient near 70-90% of rated load; oversized motors run at poor part-load efficiency. For **constant-torque loads** (conveyors), a VFD saves energy mainly at reduced speed; for **variable-torque loads** (fans, pumps), power varies as the cube of speed, so VFDs give large savings (`P ∝ n³`).

## Demand-side management (DSM)
**Introduction:** utility- or consumer-side actions that modify the amount or timing of electricity demand.

**Benefits:** reduced peak demand, deferred generation and network investment, lower customer bills, better grid stability and emissions reduction.

**Techniques:** energy-efficiency programmes, load management (shifting, shedding), time-of-use tariffs and incentives, demand response, distributed generation and storage, and power-factor programmes.

## Power factor improvement
Low power factor increases current for the same real power, raising `I²R` losses, voltage drops and utility penalties. Correction reduces current and frees capacity.

Required capacitor rating:

`kVAR_c = P (tan φ1 − tan φ2)`

where P is kW, φ1 the existing angle and φ2 the target angle (cos φ2 ≈ 0.95-0.99).

*Numerical example:* a 100 kW load at cos φ1 = 0.7 (φ1 = 45.6°) is corrected to 0.95 (φ2 = 18.2°): `kVAR = 100(1.02 − 0.33) ≈ 69 kVAR`.

**Correction methods:** capacitor banks (fixed or automatic), synchronous condensers, and active filters. Capacitors must be switched in steps to avoid leading power factor at light load.

## Ancillary services
Services required by the grid to maintain reliable operation alongside energy delivery:

- **Frequency control** (regulation, load following)
- **Voltage/reactive power support**
- **Operating reserves** (spinning and non-spinning)
- **Black-start capability**
- **Energy imbalance and ramping services**

## Quick self-check
1. *Why does a VFD save so much energy on a fan?* Fan power varies as the cube of speed, so a modest speed reduction gives a large power reduction.
2. *Calculate the capacitor kVAR to correct 50 kW from 0.8 to 0.95.* 50(tan36.9° − tan18.2°) = 50(0.75 − 0.33) ≈ 21 kVAR.
3. *Name three ancillary services.* Frequency regulation, voltage support and spinning reserve.
