# Nanoelectronics (ECT292) - Module 4

*Generated from the official KTU syllabus. Verify against your textbook before relying on it.*

## Module overview
This module applies quantum mechanics to devices: tunnelling solutions of the Schrödinger equation, heterojunctions and MODFETs, resonant tunnelling devices, single-electron devices with Coulomb blockade and staircase, and spintronics (GMR, TMR, spin transistor).

## Tunnelling and applications
Solve the time-independent Schrödinger equation for three cases:

- Free space (V = 0): plane waves e^{±jkx}, continuous spectrum.
- Potential well (finite or infinite): bound states with quantised energies.
- Potential barrier (height V0 > E, width a): the wavefunction decays exponentially inside, and the transmission probability is

T ≈ e^{−2κa},  κ = √(2m(V0 − E))/ħ

for a thick barrier. Thin barriers therefore show appreciable tunnelling current.

Applications: tunnel diodes, STM, flash memory (tunnel oxide), gate leakage in nanoscale MOSFETs, and resonant tunnelling devices.

**Exam tip:** T falls exponentially with barrier width and with √(mass × barrier height), which is why tunnel oxides must stay ultrathin.

## Heterojunctions and MODFET
A heterojunction is an interface between two semiconductors of different band gap (e.g., AlGaAs/GaAs or SiGe/Si). The band offsets create a potential well.

- Modulation-doped heterojunction: dopants are placed in the wide-gap material, and electrons transfer into the well of the undoped narrow-gap material, separating carriers from impurities and raising mobility.
- SiGe strained heterostructures: strain shifts the band edges, used for high-mobility channels.
- MODFET (HFET/HEMT): a two-dimensional electron gas (2DEG) at the heterointerface forms the channel; the gate controls its density.

## Resonant tunnelling
A double-barrier structure forms a quantum well with quasi-bound states. When an incident electron energy matches a well level, transmission is high (resonance peak); otherwise it is low. This gives negative differential resistance in the I–V curve.

- Resonant tunnelling diode (RTD): peak-to-valley ratio in I–V; used for high-frequency oscillators and memory.
- Resonant tunnelling transistor (RTT): adds a third terminal to control the resonance, giving a peak current controlled by gate voltage.

**Exam tip:** Resonance condition: E_incident = E_n of the well.

## Single-electron devices
- Coulomb blockade in a nano capacitor: adding one electron costs E_C = e²/2C; if kT < E_C and R_T > h/2e², electron flow is blocked until the bias provides enough energy.
- Tunnel junction: a thin insulator between conductors, modelled as a capacitance plus a tunnel resistance.
- Double tunnel junction and Coulomb staircase: the I–V curve rises in steps as each electron charge is added.
- Single-electron transistor (SET): a central island between two junctions with a gate; the current oscillates with gate charge, enabling electrometer sensitivity.

## Spintronics
Spintronics uses the electron spin as well as its charge.

- Transport of spin: spin-polarised current from ferromagnetic electrodes; spin relaxation over a spin diffusion length.
- GMR (giant magnetoresistance): resistance depends on the relative magnetisation of two ferromagnetic layers (parallel low, antiparallel high); used in hard-disk read heads.
- TMR (tunnelling magnetoresistance): magnetisation-dependent tunnelling through a thin barrier, higher ratio, used in MRAM.
- Spin transistor: injects spin from a ferromagnet, passes it through a semiconductor channel, and detects it with a second ferromagnet; the signal depends on spin precession (controlled by gate or field).

## Quick self-check
1. Dependence of tunnelling probability on barrier width? Exponential: T ∝ e^{−2κa}.
2. What causes negative differential resistance in an RTD? Resonant tunnelling aligned with the well level, which drops out of alignment as bias changes.
3. What does GMR depend on? The relative magnetisation of adjacent ferromagnetic layers.
