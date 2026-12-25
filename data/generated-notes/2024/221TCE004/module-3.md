# Traffic Engineering (221TCE004) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers traffic flow theory and capacity analysis: flow–density–speed relationships, queuing concepts, level of service and the capacity of roads, intersections and pedestrian facilities.

## Traffic flow theory recap and shockwaves

Building on \(q = kv\), flow theory describes how disturbances propagate.

Key points:
- Speed–flow diagram: two regimes – uncongested (speed falls with flow) and congested (flow and speed fall together).
- Capacity \(q_{max}\) is the peak of the flow–density curve.
- **Shockwave speed** (speed of a backward-moving queue boundary):
\[
v_w = \frac{q_1 - q_2}{k_1 - k_2}
\]
Tiny example: free flow \(q_1=1800\), \(k_1=30\); queue \(q_2=600\), \(k_2=120\) → \(v_w = (1800-600)/(30-120) = -13.3\) km/h (backward).

**Exam tip:** Draw all three diagrams (speed–density, flow–density, speed–flow) and label free-flow speed, jam density and capacity.

## Queuing theory basics

Useful for delays, toll booths, signals and ramp meters.

Notation Kendall: M/M/1 (Poisson arrivals, exponential service, one server).

For M/M/1 with arrival rate \(\lambda\) and service rate \(\mu\):
\[
\rho = \lambda/\mu, \qquad W = \frac{1}{\mu-\lambda} \text{ (average time in system)}
\]
\[
L = \frac{\rho}{1-\rho} \text{ (average number in system)}
\]

Key points:
- Delay grows rapidly as \(\rho \to 1\).
- Arrival randomness matters; deterministic arrivals give much less delay.
- M/M/1 is a simplification – real arrivals are often better modelled as time-dependent.

Tiny example: \(\lambda=0.8\) veh/min, \(\mu=1\) veh/min → average waiting in system 5 min.

## Level of service (LOS)

LOS grades the quality of traffic operation from A (free flow) to F (forced/breakdown).

Key points:
- Factors: speed, delay, freedom to manoeuvre, comfort, safety.
- Urban streets use average control delay per vehicle; freeways use density (pc/km/ln) and speed.
- LOS C/D is often a design target; E is at capacity; F is over capacity.

## Capacity of roads and intersections

**Basic capacity concepts:**
- Capacity is the maximum hourly rate at which vehicles can reasonably traverse a point under prevailing conditions.
- Service flow rate adjusts capacity by LOS.

**Highway capacity (HCM-style):**
\[
\text{Capacity} \approx \text{ideal capacity} \times \text{adjustment factors (lane width, heavy vehicles, grade)}
\]

**Unsignalised intersections** – gap acceptance: capacity of a minor stream depends on critical gap \(t_c\) and follow-up time \(t_f\):
\[
c = \frac{3600}{t_f} \, e^{-q t_c / 3600}
\]
where \(q\) is conflicting major-stream flow (veh/h). This is the exponential-gap form; textbooks vary slightly.

**Signalised intersections** – saturation flow \(s\) (~1800–1900 pcu/h/lane ideal) and effective green \(g\):
\[
c_i = s_i \, \frac{g_i}{C}, \qquad \text{degree of saturation } x_i = \frac{q_i}{c_i} = \frac{q_i C}{s_i g_i}
\]

Webster's optimal cycle (for isolated signals):
\[
C_o = \frac{1.5 L + 5}{1 - Y}
\]
where \(L\) = total lost time and \(Y = \sum y_i\), \(y_i = q_i/s_i\).

Tiny example: \(Y = 0.6\), \(L = 12\) s → \(C_o = (18+5)/0.4 = 57.5\) s ≈ 58 s.

**Pedestrian capacity** – walkway flow = density × speed; LOS based on space per pedestrian (m²/p), e.g. A > 3.2, F < 0.2 in commonly cited HCM-style scales.

**Exam tip:** Webster's cycle-length and saturation-flow numericals are high-yield – practise with given \(q\), \(s\), \(L\).

## Quick self-check
1. What does LOS F mean? — Forced/breakdown flow, typically over capacity with high delay.
2. Write the shockwave equation. — \(v_w = (q_1-q_2)/(k_1-k_2)\).
3. Compute Webster's cycle for \(Y=0.7\), \(L=10\) s. — \(C_o = (15+5)/0.3 \approx 67\) s.
