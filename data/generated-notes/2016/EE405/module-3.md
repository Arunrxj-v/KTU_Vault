# Electrical System Design (EE405) - Module 3
*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
Industrial and substation design covers the high-voltage interface, transformer and switchgear selection, motor control and power-factor correction, and the low-voltage distribution network. The module stresses equipment ratings, busbar and cable sizing, and the calculations that justify them.

## Indoor and outdoor substations
- **Indoor substation:** transformers and switchgear inside a building; compact and weather-protected, used in city and high-rise settings; needs ventilation and fire protection.
- **Outdoor substation:** equipment in the open air on foundations; cheaper for large ratings but requires clearances, fencing and lightning protection.

Design includes choosing the **transformer rating** from maximum demand (kVA = kW / power factor) with growth margin, short-circuit impedance and cooling type; **switchgear** rated for voltage, continuous current and short-circuit level; and the **HT connection** procedure: application to the utility, sanctioned load, meter and CT arrangement, HT panel, transformer, LT panel, approvals and inspection before charging.

## Transformer pre-commissioning tests
Before energisation: insulation resistance (winding-to-earth, HV-LV), winding resistance, turns ratio and polarity, oil dielectric strength (for oil-filled units), short-circuit impedance, and functional checks of the Buchholz relay, OTI/WTI and tap changer. Records form part of the charging approval.

## Industrial loads, starters and switchgear
Industrial loads are dominated by motors. Starters limit starting current and provide protection:
- **DOL:** simple, full voltage, small motors.
- **Star-delta:** reduces starting current to one third, medium motors.
- **Soft starter:** electronic voltage ramp.
- **VFD:** variable frequency drive for controlled speed and soft start.

Switchgear (MCCB, contactors, MPCB) is selected for motor rating, duty and short-circuit level; cables are sized for ampacity, voltage drop (motors often at most 5%) and starting current.

## Power factor improvement
Inductive industrial loads lower the power factor and raise kVA demand. Required capacitor rating:
**kVAR = P (tan φ1 − tan φ2)**
where P is active power (kW), φ1 the initial angle and φ2 the target angle. Correction methods: static capacitors, synchronous condensers and active filters. Benefits: lower kVA billing, reduced losses, better voltage regulation.

## MSB, SSB, MCC and busbar selection
The **Motor Control Centre (MCC)** groups motor starters and feeders. **MSB/SSB** distribute power from the transformer to MCCs and sub-boards.

Busbars (copper or aluminium) are selected by continuous current and short-circuit withstand. Copper has better conductivity and corrosion resistance; aluminium is lighter and cheaper. Check temperature rise and the mechanical forces during a fault.

## LT breakers and UG cable selection
LT breaker specifications: rated current, breaking capacity (kA), trip type and settings, poles, utilisation category and panel IP rating; check discrimination with upstream devices.

Underground cable selection:
- **Ampacity:** manufacturer base rating derated for soil temperature, thermal resistivity, depth, grouping and ducting.
- **Voltage drop:** for three-phase, ΔV = √3 × I × (R cos φ + X sin φ) × L.
- **Short-circuit withstand:** the adiabatic equation **S = √(I²t) / k** (or I²t ≤ K²S²) checks that the conductor survives fault energy until protection clears.

**Exam tip:** Always show the three checks - ampacity, voltage drop and short-circuit withstand - when asked to select a cable.

## Quick self-check
1. Formula for capacitor kVAR? - kVAR = P(tan φ1 − tan φ2).
2. Which check is unique to fault conditions in cable sizing? - Short-circuit withstand (adiabatic I²t check).
3. Why test transformer oil before charging? - To confirm dielectric strength and detect moisture or contamination.
