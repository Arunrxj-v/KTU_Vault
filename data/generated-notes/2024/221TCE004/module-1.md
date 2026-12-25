# Traffic Engineering (221TCE004) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module introduces traffic engineering: its scope, the road user and vehicle characteristics that shape traffic flow, and the fundamental traffic parameters – volume, speed, density and headway.

## Definition and scope

Traffic engineering is the branch of transportation engineering dealing with the safe and efficient movement of people and goods on roads.

Scope:
- Traffic characteristics and flow theory.
- Traffic studies and data collection.
- Geometric design and intersections.
- Traffic control (signals, signs, markings).
- Safety, management and planning.

Key points:
- Objectives: safety, efficiency, comfort, economy, environmental quality.
- It is multidisciplinary: civil engineering, psychology of road users, economics, control.
- Traffic engineering connects road design with operations.

**Exam tip:** Define it and state its objectives – a common 2–3 mark question.

## Road user characteristics

Driver behaviour includes perception, reaction time, visual acuity, judgement, and emotions.

Key points:
- **Perception–reaction time** (PIEV: perception, intellection, emotion, volition) is typically 1.5–2.5 s for design.
- Design values are often taken as 2.5 s for stopping sight distance in Indian practice.
- Pedestrians vary widely: walking speed ~1.2 m/s design value; children and elderly are slower.
- User behaviour is affected by age, fatigue, alcohol, weather and road geometry.

Tiny example: at 60 km/h (16.7 m/s), a 2.5 s reaction distance is ≈ 42 m before braking even starts.

## Vehicle characteristics

Key points:
- Dimensions (width, length, height), weight, turning radius affect design.
- Acceleration/deceleration performance affects capacity and signal design.
- Standard design vehicles: cars, trucks, buses, two-wheelers (dominant in India).
- **Passenger car unit (PCU):** expresses the effect of a vehicle type relative to a car, e.g. car = 1.0, bus/truck ~3, two-wheeler ~0.5–0.75 (values vary by context).

\[
\text{PCU-equivalent volume} = \sum (\text{count of type} \times \text{PCU factor})
\]

**Exam tip:** Explain why a heterogeneous traffic stream is converted to PCU – to make volumes comparable.

## Fundamental traffic parameters

- **Flow (volume) \(q\)** – vehicles per unit time (veh/h).
- **Speed \(v\)** – km/h; spot speed, running speed, journey speed, time-mean vs space-mean speed.
- **Density (concentration) \(k\)** – vehicles per km.
- **Headway \(h\)** – time between successive vehicles; spacing \(s\) – distance.

The fundamental relation:
\[
q = k \, v
\]
and
\[
h = \frac{3600}{q} \text{ (s)}, \qquad k = \frac{1000}{s} \text{ (veh/km if } s \text{ in m)}
\]

Tiny example: if headway = 2 s, capacity flow \(q = 3600/2 = 1800\) veh/h. If speed = 60 km/h, density \(k = q/v = 30\) veh/km.

Key points:
- Speed–density, flow–density and speed–flow diagrams describe traffic states.
- Jam density occurs at zero speed; free-flow speed at zero density.
- Maximum flow (capacity) occurs at critical density/speed.

## Traffic stream models (introduction)

- Greenshields linear model: \(v = v_f (1 - k/k_j)\).
- Then \(q = k v_f (1 - k/k_j)\), a parabola; capacity at \(k = k_j/2\), \(v = v_f/2\).

Key points:
- Greenshields is simple but tends to overestimate capacity.
- Other models: Greenberg (logarithmic), Underwood (exponential), Pipes car-following.
- These models are conceptual aids; field data determine actual values.

**Exam tip:** Derive capacity from the Greenshields model: \(q_{max} = v_f k_j / 4\).

## Quick self-check
1. State the fundamental traffic equation. — \(q = k v\).
2. Why is PCU used? — To convert a mixed vehicle stream into an equivalent car-only volume.
3. What is jam density? — The density at which speed becomes zero and vehicles are bumper to bumper.
