# Introduction to Electrical Engineering (BE101) - Module 6

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
The final module treats three-phase systems: star and delta connections, three-wire and four-wire distribution, analysis of balanced and unbalanced loads, three-phase power, and power measurement with one, two and three wattmeters.

## Star and Delta Connections
- **Star (Y):** three phase windings share a neutral point. Line current equals phase current; line voltage is $\sqrt{3}$ times phase voltage, with line voltages leading by 30°.
- **Delta (Δ):** windings form a closed triangle. Line voltage equals phase voltage; line current is $\sqrt{3}$ times phase current.
- Delta-to-star equivalence: $Z_Y = Z_\Delta/3$.
- In a balanced system, phase quantities in one connection can be converted to the other with these factors.

## Three-Phase Three-Wire and Four-Wire Systems
- **Three-wire:** only three line conductors, no neutral; loads are delta or star with floating neutral.
- **Four-wire:** adds a neutral conductor returned to the source neutral; each phase can feed single-phase loads independently and the neutral carries the unbalanced current.
- Phase sequence (R-Y-B or R-B-Y) determines rotation direction of motors.

## Balanced and Unbalanced Loads
- **Balanced star load:** neutral current is zero (phasors sum to zero), so the neutral may be omitted; each phase sees $V_{phase} = V_L/\sqrt{3}$ and carries equal current with equal phase angle.
- **Balanced delta load:** phase voltage equals line voltage; line current is $\sqrt{3}$ times phase current.
- **Unbalanced star load, four-wire:** each phase is solved independently using the neutral as reference; neutral current $\mathbf{I}_N = \mathbf{I}_R + \mathbf{I}_Y + \mathbf{I}_B$.
- **Unbalanced delta load:** phase currents $\mathbf{I}_{RY} = \mathbf{V}_{RY}/\mathbf{Z}_{RY}$, etc.; line currents are differences of adjacent phase currents (e.g. $\mathbf{I}_R = \mathbf{I}_{RY} - \mathbf{I}_{BR}$).
- With an unbalanced load and no neutral, the star point shifts and must be found by network analysis (Millman's theorem).

## Power in Three-Phase Circuits
- For a balanced load: $P = \sqrt{3}V_LI_L\cos\phi$, $Q = \sqrt{3}V_LI_L\sin\phi$, $S = \sqrt{3}V_LI_L$.
- Total power is the sum of the per-phase powers in any case.
- In a balanced three-phase system, instantaneous power is constant, giving smooth torque in motors - a key advantage over single-phase supply.

## Power Measurement with Wattmeters
- **One-wattmeter method:** only for a balanced load with accessible neutral (measure one phase, multiply by three).
- **Two-wattmeter method:** works for balanced or unbalanced, star or delta, three-wire loads. Readings $W_1$ and $W_2$ give:
  - $P = W_1 + W_2$, $Q = \sqrt{3}(W_1 - W_2)$,
  - power factor angle $\phi = \tan^{-1}\left[\sqrt{3}(W_1 - W_2)/(W_1 + W_2)\right]$.
  - If $W_2$ reads negative, $\phi > 60°$ (power factor below 0.5).
- **Three-wattmeter method:** one per phase in a four-wire system; total $P = W_1 + W_2 + W_3$ - the general method for unbalanced loads.

**Exam tip:** The two-wattmeter method is a guaranteed exam question. Memorise $P = W_1+W_2$ and $\tan\phi = \sqrt{3}(W_1-W_2)/(W_1+W_2)$, and remember the sign of $W_2$ when the power factor is below 0.5.

## Quick self-check
1. In a star-connected balanced load with 400 V line voltage, what is the phase voltage? - $400/\sqrt{3} \approx 231$ V.
2. Two wattmeters read 10 kW and 5 kW. Find the power factor. - $\phi = \tan^{-1}(\sqrt{3}\cdot5/15) \approx 30°$, pf $\approx 0.866$.
3. When is the neutral current of a four-wire star load zero? - When the load is balanced.
