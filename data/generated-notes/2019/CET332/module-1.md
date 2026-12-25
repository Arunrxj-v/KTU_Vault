# Traffic Engineering and Management (CET332) - Module 1

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module defines the basic traffic stream parameters and their relationships, presents the fundamental diagram and the classical single- and multi-regime models, and then covers the need for and scope of traffic regulations under the Motor Vehicle Act.

## Traffic stream parameters
- **Speed (u):** distance per unit time (km/h); **volume or flow (q):** vehicles per unit time (veh/h); **density (k):** vehicles per unit length (veh/km); **travel time:** time to cover a section.
- **Headway (h):** time gap between successive vehicles (s); **spacing:** distance gap between them (m).
- Relations: q = k·u, h = 3600/q and spacing = 1000/k, with consistent units.
- A **time–space diagram** plots vehicle trajectories with time on the x-axis and distance on the y-axis; its slope gives speed and its horizontal intercepts give headways.
- **Time mean speed** (spot-speed average): ū_t = (1/n)Σu_i. **Space mean speed** is the harmonic mean ū_s = n/Σ(1/u_i), which is the speed consistent with flow over a section: q = k·ū_s.
- Relation: ū_t ≈ ū_s + σ²/ū_s, where σ² is the variance of the space speeds.

**Exam tip:** Space mean speed is the harmonic mean; a common trap is to average spot speeds and call it space mean.

## Fundamental diagrams
- The q–k diagram rises from the origin to a maximum (capacity) and falls to zero at jam density k_j.
- The u–k diagram is often linear (Greenshields); the u–q diagram is the corresponding parabola.
- At capacity, the operating speed and density are about half their free-flow and jam values in the linear model.

## Single-regime models
- **Greenshields:** u = u_f(1 − k/k_j), hence q = u_f·k − (u_f/k_j)·k². Capacity q_max = u_f·k_j/4 at k = k_j/2 and u = u_f/2.
- **Greenberg (logarithmic):** u = u_m·ln(k_j/k), hence q = u_m·k·ln(k_j/k). Capacity occurs at k = k_j/e, with q_max = u_m·k_j/e, where u_m is the speed at capacity.

## Multi-regime models
- **Two-regime:** a congested region with one linear u–k relation and a free-flow region with another, joined at capacity.
- **Three-regime:** adds an intermediate transitional regime; each regime is a linear u–k relation fitted to data.
- Multi-regime models fit real data better than a single linear relation across the whole range.

## Traffic regulations: need and scope
- **Need:** safety, smooth flow, equity among users, environmental control and revenue.
- The **Motor Vehicle Act** is the legal framework for registration, licensing, vehicle standards and penalties.
- **Regulation of speed:** limits for different roads and zones, minimum speeds on expressways, speed checks and enforcement.
- **Regulation of vehicles:** registration, fitness certification, emission tests and load limits.
- **Regulations concerning the driver:** licensing, age, medical fitness, alcohol limits and hours of work.
- **General rules:** keep left, overtaking rules, signals, right of way, use of horns and lights.
- **Parking regulations:** prohibition zones, paid parking, time limits and tow-away.
- **Enforcement:** police, cameras, automated challans, courts and public awareness.

## Quick self-check
1. Relate flow, density and space mean speed. — q = k·ū_s.
2. Give the capacity values for Greenshields. — q_max = u_f·k_j/4 at u = u_f/2 and k = k_j/2.
3. Why is space mean speed preferred for flow computations? — It is the harmonic mean consistent with q = k·u over a section.
