# Transportation Systems Management (CET395) - Module 2

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Traffic flow theory describes how vehicles interact on a road, and capacity analysis translates that theory into practical answers about how many vehicles a facility can serve. This module covers the fundamental parameters, the speed-flow-density relationship, level of service and simple queuing ideas.

## Fundamental traffic parameters
- **Volume (q)** - vehicles passing a point per hour.
- **Speed (v)** - average travel speed, in km/h.
- **Density (k)** - vehicles per kilometre, the best indicator of congestion on uninterrupted flow.

The three are linked by the fundamental relation:

**q = k × v**

## Speed-density-flow relationships
- At **free flow**, density is low and speed is near its maximum; flow rises as density increases.
- At **capacity**, flow is maximum and speed is roughly half the free-flow value in the classic parabolic model.
- At **jam density**, speed and flow fall to zero as vehicles stop bumper to bumper.
- A flow value below capacity can describe two states - uncongested or congested - which is why flow alone cannot measure congestion.

## Headways and capacity
Time headway h (seconds between vehicles) gives flow q = 3600/h. Capacity is the maximum flow a facility can carry under prevailing conditions. Practical capacity is set lower than theoretical capacity to preserve reasonable operation.

## Level of service (LOS)
LOS grades operating quality from A (free flow) to F (breakdown). It is defined by measures such as density or delay depending on the facility type - for example density on freeways and control delay at signals. LOS is used to decide whether a road needs improvements.

## Capacity factors
Capacity depends on lane width, number of lanes, shoulder conditions, terrain, heavy vehicles (a truck occupies several passenger-car equivalents), driver behaviour and, at intersections, signal timing and turning movements.

## Queuing basics
A simple queue has an arrival rate λ and a service rate μ. Utilisation is ρ = λ/μ; as ρ approaches 1, queues grow sharply. Average delay rises non-linearly with utilisation, which explains why small traffic increases near capacity cause large delays.

## Quick self-check
1. State the fundamental relation between flow, density and speed. - q = k × v.
2. Why can the same flow value represent both free-flow and congested conditions? - Because the speed-density relationship is two-sided; high speed with low density and low speed with high density can give equal flow.
3. What does LOS grade? - The quality of traffic operation, from A (free flow) to F (breakdown).
