# CHEMICAL ENGINEERING DESIGN II (CH405) - Module 2

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module covers two design problems: process design of direct-heat rotary dryers, and mechanical design of tall pressure vessels including shell thickness under wind and seismic loads and skirt support.

## Direct Heat Rotary Dryers
A rotary dryer is a slightly inclined rotating cylinder. Solids are lifted by internal flights and fall through a stream of hot gas; in direct heating the gas contacts the solids directly.

**Design steps:**
- **Air quantity:** from a water balance on the solids (moisture removed) and the required drying gas humidity; use the psychrometric chart to get humid volume and thus volumetric air flow.
- **Drying temperature:** choose the inlet and outlet gas temperatures so the solids leave at a safe temperature; the adiabatic saturation line gives the outlet condition for an ideal dryer.
- **Number of transfer units (NTU):** from the heat-transfer approach between gas and solids: NTU = ln((Tg,in - Ts)/(Tg,out - Ts)), where Tg is gas temperature and Ts the solids temperature.
- **Diameter:** from the allowable gas velocity for the solids' terminal velocity, so that solids are not entrained excessively.
- **Length:** from the required residence time and heat transfer - L = (hold-up × residence time) / (area of cylinder × density of solids) or from an empirical volumetric heat-transfer coefficient: Q = Ua·V·ΔTlm.
- **Hold-up time:** τ = (solids hold-up mass) / (solids feed rate); the hold-up depends on flights, rotation speed and slope.

## Mechanical Design of Tall Pressure Vessels
**Thin-walled multi-course vessels (IS 2825):** the shell is made of welded courses. Thickness is first sized for internal pressure:
t = pD/(2SE - p) + corrosion allowance (circumferential stress, with joint efficiency E and allowable stress S). Courses are thicker at the bottom where stresses are higher.

**Thickness under external loads:** tall columns act as cantilevers under wind and seismic loading, causing axial compressive/tensile stress and bending:
- Axial stress from bending: σb = M/(πR²t).
- Combined stress must satisfy: (pD/4t + W/(πDt) ± M/(πR²t)) within allowable limits.
- Wind load: q = C·p_z·D·H using the design wind pressure; seismic load from seismic coefficient times weight.
- Check the shell for longitudinal stress (tension side and compression side) and for buckling under compression.

**Skirt support:** the skirt carries the weight of the vessel and resists overturning moments. Design the skirt thickness for compressive load plus bending:
- σ = W/(πD_sk t) + 4M/(πD_sk² t), checked against the allowable compressive stress (with an appropriate factor for buckling).
- The skirt is anchored to the foundation with a base ring and anchor bolts sized for the overturning moment; openings in the skirt (for access) reduce its effective section and must be accounted for.

**Exam tip:** KTU numericals usually give D, p, H, wind pressure and material stress - write the formulas with units, then compute the required thickness and check it against the allowable.

## Quick self-check
1. What is the basis of the air quantity in a rotary dryer design? - A water balance on the solids, giving the air flow needed to carry away the evaporated moisture.
2. Why is the bottom course of a tall column thicker? - Bending and compressive stresses from wind/seismic loads are greatest at the base.
3. What does the skirt support carry? - The vessel weight and overturning moment to the foundation.
