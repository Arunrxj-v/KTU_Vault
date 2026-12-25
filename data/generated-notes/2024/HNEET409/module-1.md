# Analysis Of Power Converters (HNEET409) - Module 1

*No official KTU syllabus was available for this subject. These notes are a general textbook overview and may not match the current syllabus. Verify against your course materials.*

## Module overview
Power converters are built from semiconductor switches that operate between fully on and fully off states. This module compares the main devices and characterises their static, dynamic and loss behaviour.

## Power Diodes
A power diode conducts in forward bias and blocks in reverse, with a p-i-n structure suited to high voltage and current.
- Forward characteristics show a threshold voltage (about 0.7 to 1 V) and a dynamic resistance.
- Reverse recovery occurs when stored charge is removed before blocking; the recovery current stresses the circuit.
- Schottky diodes block lower voltages but have negligible recovery and a lower forward drop.
- Average current, RMS current and peak inverse voltage are the key ratings.

## Thyristors (SCRs)
The silicon-controlled rectifier latches on when a gate pulse is applied while the anode is forward biased.
- It stays on while anode current exceeds the holding current; turn-off requires natural or forced commutation.
- Turn-on is fast, but turn-off is limited by the reverse recovery of the four-layer structure.
- Phase control with an SCR gives an adjustable average output from an AC supply.
- Ratings include average on-state current, RMS current, and limits on di/dt and dv/dt.

## MOSFETs and IGBTs
The power MOSFET is a voltage-controlled unipolar device; the IGBT is a hybrid with a MOS input and a bipolar output.
- MOSFETs switch very fast but have high on-resistance at high voltage; IGBTs have a lower conduction drop but a slower turn-off with a tail current.
- Gate drive is capacitive charging; gate charge determines the drive power.
- Safe operating area, avalanche ratings and thermal impedance limit operation.
- A comparison across voltage, speed and drive requirements is a standard exam answer.

## Switching and Conduction Losses
Losses decide efficiency and heatsink size.
- Conduction loss is I_rms^2 R_on for MOSFETs or V_CE(sat) times average current for IGBTs.
- Switching loss per transition is about (1/2) V I (t_on + t_off) f_s.
- Total loss equals conduction plus switching plus gate plus blocking loss; junction temperature is ambient plus P times thermal resistance.
- Snubbers (RC, RCD) reshape the switching trajectory, trading extra loss for reduced device stress.

## Quick self-check
1. **Why does reverse recovery matter in a diode?** The stored charge must be removed, producing a current spike and extra loss.
2. **What distinguishes a MOSFET from an IGBT?** The MOSFET is unipolar and fast; the IGBT has a bipolar output with lower conduction drop but slower turn-off.
3. **Write the switching loss estimate.** About half of V I times the switching times times the switching frequency.
