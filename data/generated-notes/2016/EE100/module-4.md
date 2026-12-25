# Ee 100 Basics Of Electrical Engineering (EE100) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module moves from circuit analysis to power engineering: how electric power is generated in hydroelectric, thermal and nuclear plants, renewable sources (solar, wind, tidal, geothermal), and how power is transmitted and distributed. It gives the system-level picture of where the voltages analysed in earlier modules come from and how they reach consumers.

## Generation of power
Electricity is produced by converting other energy into electrical energy.

- Hydroelectric plants: potential energy of stored water → turbine → generator. Block diagram: dam/reservoir → penstock → water turbine → alternator. Clean, cheap running cost, but location-dependent.
- Thermal (coal/gas) plants: chemical energy → heat → steam → turbine → generator. Block diagram: fuel → boiler → steam turbine → alternator; cooling/condenser circuit. Fast to site, but polluting.
- Nuclear plants: controlled fission of fuel (uranium) releases heat → steam → turbine → generator. Reactor, moderator, control rods, heat exchanger. High energy density but waste handling issues.
- All share: prime mover (turbine) → alternator → step-up transformer.

**Exam tip:** Draw one labeled block diagram for each plant type - the diagrams carry most of the marks.

## Renewable energy sources
Renewables replenish naturally; no fuel cost.

- Solar: photovoltaic panels convert light to electricity; also solar thermal. Block diagram: solar panel → charge controller → battery → inverter → load.
- Wind: kinetic energy of air rotates a turbine; `P ∝ A·v³` (area and cube of wind speed). Wind turbine → generator → grid.
- Tidal: periodic water movement due to tides → turbine → generator; predictable but limited sites.
- Geothermal: heat from the earth → steam → turbine → generator.
- Advantages: clean, inexhaustible; disadvantages: intermittent, location-dependent, higher initial cost.

**Exam tip:** Explain the working with a block diagram only - the syllabus explicitly says no problems for this section.

## Power transmission
Bulk power moves from generators to load centres at high voltage.

- Typical scheme: generation (11-25 kV) → step-up transformer → transmission grid (220/400 kV) → step-down at substations → distribution (11 kV/415 V).
- Why high voltage: for a given power `P = VI cos φ`, higher V means lower I, so `I²R` losses in lines fall and thinner (cheaper) conductors suffice.
- AC transmission is standard for easy voltage transformation; HVDC is used for very long distances.
- Overhead lines: conductors, towers, insulators; underground cables where space demands.

**Exam tip:** Explain the `P = VI` and line-loss argument with a small numerical example - the derivation itself is not required.

## Power distribution
Distribution delivers power to consumers.

- Substation equipment: transformers, circuit breakers, isolators, busbars, protective relays, meters.
- Primary distribution (e.g. 11 kV) → distribution substation → secondary distribution (415 V three-phase, 230 V single-phase) → consumer.
- Feeder: a line carrying power from substation to distribution areas; service mains: the line connecting the consumer.
- Radial vs ring distribution systems.

**Exam tip:** Keep the definitions of feeder vs service mains precise - they are easy definition questions.

## Quick self-check
1. Why is power transmitted at high voltage? - To reduce current, hence line losses (I²R) and conductor size for the same power.
2. Name the energy conversion in a thermal plant. - Chemical → heat → mechanical → electrical.
3. What is a service main? - The conductor connecting the distribution line to an individual consumer's premises.
