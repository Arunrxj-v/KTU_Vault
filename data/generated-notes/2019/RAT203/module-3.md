# Electronic Devices And Circuits (RAT203) - Module 3

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
This module covers field-effect transistors and large-signal (power) amplifiers. FETs are voltage-controlled devices with very high input impedance; power amplifiers are judged mainly by efficiency and distortion.

## JFET construction and characteristics
A junction FET consists of a channel (n or p) with two gate junctions on opposite sides.

- In an N-channel JFET the gate is p-type; increasing the reverse gate-source voltage widens the depletion region and narrows the channel.
- Pinch-off occurs when the depletion regions meet and the channel is closed: at V_GS(off) = -V_P.
- Drain characteristics: ohmic region (low V_DS), saturation region (I_D nearly constant), and breakdown region.
- Transfer characteristic: I_D = I_DSS (1 - V_GS/V_P)², valid for V_GS between V_P and 0.
- Transconductance g_m = ∂I_D/∂V_GS = (2 I_DSS / |V_P|)(1 - V_GS/V_P) = g_m0 (1 - V_GS/V_P).

**Past KTU question:** How is an N-channel JFET constructed? Explain pinch-off and sketch its characteristics; explain the constructional details and characteristics of a JFET.

**Exam tip:** I_DSS is the drain current at V_GS = 0, and V_P is the pinch-off voltage - do not confuse the two.

## JFET relations and comparison with MOSFET
- Amplification factor µ = g_m r_d, and the relation g_m = 2 I_DSS/|V_P| at V_GS = 0 links the small-signal parameters: µ = g_m r_d.
- Derivation: I_D = I_DSS(1 - V_GS/V_P)²; differentiating gives g_m = (2 I_DSS/|V_P|)(1 - V_GS/V_P), and the same expansion gives µ = g_m r_d.
- JFET: gate is a reverse-biased PN junction, normally on, depletion-mode only, robust and cheap.
- MOSFET: insulated gate (oxide), very high input resistance, can be enhancement or depletion type, and is more susceptible to static damage.

**Past KTU question:** Derive the relationship between amplification factor, AC drain resistance, and transconductance of a JFET; compare JFET and MOSFET.

**Exam tip:** Both devices have high input impedance, but only the MOSFET gate is truly isolated at DC.

MOSFET amplifier biasing: an enhancement MOSFET needs V_GS greater than its threshold V_th, so common schemes are the voltage-divider bias with a source resistor, the drain-to-gate (feedback) bias, and two-supply bias. With the gate insulated, the gate current is essentially zero, so the gate voltage is set entirely by the bias network; the operating point is chosen with I_D = k(V_GS - V_th)² and V_DS = V_DD - I_D(R_D + R_S).

## FET as a voltage-controlled resistor and switch
- VCR mode: for small V_DS in the ohmic region, the channel behaves as a resistance controlled by V_GS: r_DS = V_DS/I_D, adjustable from near zero to r_DS(on,max).
- Switch: with V_GS = 0 the FET is on (low resistance, JFET); with V_GS below pinch-off it is off (high resistance). MOSFETs switch with a gate voltage above threshold.
- Analogue switch applications: automatic gain control, tunable filters, choppers.
- The gate draws almost no current, so control power is tiny.

**Past KTU question:** Analyse the working of an FET as a voltage-controlled resistor and as a switch; how can an FET be used as a switch?

**Exam tip:** In switching, the FET spends time in the active region during transitions; minimise that time to reduce switching loss.

## Power amplifiers: classes
- Class A: conduction 360°, low efficiency (max 25% with resistive load, 50% with transformer coupling), low distortion.
- Class B: conduction 180°, two devices in push-pull, max efficiency 78.5%.
- Class AB: slight forward bias, conduction slightly more than 180°, avoids crossover distortion with good efficiency.
- Class C: conduction < 180°, used in RF with tuned load, high efficiency but heavy distortion.

**Past KTU question:** Show that the efficiency of a class B power amplifier is higher than that of a class A amplifier; explain the working of a class B power amplifier and derive the maximum efficiency.

**Exam tip:** For class B, P_DC = 2 V_CC I_max/π and P_out(max) = V_CC I_max/2, so η_max = π/4 = 78.5%.

## Crossover distortion and class AB operation
Crossover distortion occurs at the zero crossing because each transistor needs about 0.7 V of base-emitter voltage before it conducts.

- Class AB reduces it by forward biasing the bases slightly (diodes or V_BE multiplier).
- A small quiescent current flows in both devices, at the cost of some efficiency.
- Negative feedback also reduces the distortion.
- Complementary push-pull is the usual topology.

**Past KTU question:** How can crossover distortion be avoided using a class AB amplifier?

**Exam tip:** The dead zone is about 2 × 0.7 V wide without compensation - the diode bias supplies exactly that.

## Quick self-check
1. Write the JFET transfer equation. - I_D = I_DSS(1 - V_GS/V_P)².
2. What is the maximum efficiency of class B push-pull? - 78.5%.
3. Why does crossover distortion occur? - Because of the dead zone around zero crossing where neither transistor conducts.
