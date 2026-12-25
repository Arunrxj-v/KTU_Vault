import json
from pathlib import Path

unit = "s438-u3"
out = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/data/generated-answers/orchestration/out/s438-u3")
out.mkdir(parents=True, exist_ok=True)

A = []
def add(qid, md, sc):
    A.append({"question_id": qid, "answer_md": md.strip(), "self_check": sc, "references": []})

add(56140, r'''## Sustained Oscillations and Isolation Amplifier

### Criteria for sustained oscillations (Barkhausen)

For a feedback amplifier to produce sustained sinusoidal oscillations:

1. **Loop gain magnitude:** $|A\beta| \ge 1$ at the oscillation frequency (start-up needs $>1$; steady state settles to $=1$ by nonlinearity).
2. **Phase condition:** total phase shift around the loop must be $0^\circ$ (or $360^\circ$).
3. Supporting requirements: an amplifier (gain), a frequency-selective feedback network (RC/LC), and a nonlinear amplitude-stabilising mechanism (lamp/AGC/limiting).

Example: RC phase-shift oscillator uses 3 RC sections giving $180^\circ$ plus an inverting amplifier $180^\circ$ = $360^\circ$.

### Isolation amplifier (brief)

An isolation amplifier transfers an analog signal across a galvanic isolation barrier (transformer, optical or capacitive) so that input and output grounds are separated; used in medical instrumentation, industrial sensing and power monitoring.

```
   Input side (sensor)  ||  barrier  ||  Output side (ADC)
   +------------------+ || (transformer/ || +------------------+
   | pre-amp + mod.   | || opto/cap)  || | demod + filter   |
   +------------------+ ||           || +------------------+
         local ground                      system ground
```

Key specs: high CMRR, high isolation voltage, low leakage, defined bandwidth; often powered by isolated DC-DC converters.
''', "Covered Barkhausen criteria and isolation amplifier concept with sketch.")

add(56141, r'''## Ideal Op-Amp Characteristics

| Parameter | Ideal value | Practical note |
|---|---|---|
| Open-loop gain $A_{OL}$ | $\infty$ | Very high (10^5-10^6) |
| Input impedance $Z_{in}$ | $\infty$ | Very high (MΩ-GΩ) |
| Output impedance $Z_{out}$ | $0$ | Low (tens of Ω) |
| CMRR | $\infty$ | High (80-120 dB) |
| Bandwidth | $\infty$ | GBW product finite |
| Offset voltage | $0$ | Small (mV/μV) |
| Input bias current | $0$ | Small (pA-nA) |
| Slew rate | $\infty$ | Finite (V/μs) |
| Noise | $0$ | Finite |
| PSRR | $\infty$ | High |

### Consequences of ideal assumptions

- Virtual short: $V_+ = V_-$ in negative feedback.
- No input current: $I_+ = I_- = 0$.
- Output can supply any current (zero output impedance).
These simplify analysis of inverting/non-inverting amplifiers, integrators, etc.
''', "Listed ideal op-amp parameters with table and consequences.")

add(56142, r'''## Application of PLL - Frequency Synthesizer

A Phase-Locked Loop (PLL) locks a VCO's frequency/phase to a reference. A common application is a **frequency synthesizer**.

### Block diagram

```
   f_ref -> [Phase Detector] -> [Loop Filter] -> [VCO] -> f_out
                ^                                      |
                |                                      v
                +---- [Divide by N] <------------------+
```

### Working

1. Phase detector compares reference $f_{ref}$ with divided VCO output $f_{out}/N$.
2. Error voltage tunes the VCO via the loop filter.
3. In lock: $f_{out}/N = f_{ref}$ → $f_{out} = N f_{ref}$.
4. Changing $N$ (programmable divider) changes output frequency in steps of $f_{ref}$.

### Advantages

- Stable, precise frequencies derived from a single crystal reference.
- Fast switching, low phase noise (with good design).
- Used in radios, mobile phones, signal generators, clock recovery.

### Other PLL applications (for context)

FM demodulation, clock/data recovery, motor speed control, frequency modulation/demodulation.
''', "Explained PLL frequency synthesizer with block diagram and locking equation.")

add(56143, r'''## Band-Pass Filter - Frequency Response

A band-pass filter passes a band of frequencies around a centre frequency $f_0$ and attenuates low and high frequencies.

### Transfer function (second-order)

$$H(s) = \frac{(\omega_0/Q)s}{s^2 + (\omega_0/Q)s + \omega_0^2}$$

or in frequency terms:

$$|H(j\omega)| = \frac{1}{\sqrt{1 + Q^2\left(\frac{\omega}{\omega_0} - \frac{\omega_0}{\omega}\right)^2}}$$

### Key parameters

- Centre frequency: $f_0 = \frac{1}{2\pi\sqrt{LC}}$ (passive) or set by R,C,op-amp.
- Bandwidth: $BW = f_H - f_L = f_0/Q$.
- Quality factor: $Q = f_0/BW$.
- Gain at $f_0$: maximum (0 dB or set gain).

### Frequency response (sketch)

```
Gain (dB)
  |        ____
  |       /    \
  |      /      \
  |     /        \
  |____/          \____
  +-----f_L--f_0--f_H-----> f (log)
```

- Flat-ish top near $f_0$; -20 dB/decade (first-order) or -40 dB/decade (second-order) roll-off on each side.
- Higher Q → narrower band, sharper peak.

### Types

- Passive RLC, active (op-amp) multiple-feedback, Sallen-Key, state-variable (biquad).
- Applications: audio tone control, communications channel selection, instrumentation.
''', "Transfer function, parameters, response sketch and types.")

add(56144, r'''## NAND, XOR and OR Logic Gates

| Gate | Symbol (text) | Boolean expression | Truth-table note |
|---|---|---|---|
| NAND | AND + inverter bubble | $Y = \overline{A \cdot B}$ | Output 0 only when both inputs are 1 |
| XOR | Exclusive-OR | $Y = A \oplus B = A\bar B + \bar A B$ | Output 1 when inputs differ |
| OR | Inclusive-OR | $Y = A + B$ | Output 0 only when both inputs are 0 |

### Quick truth tables

- NAND: 00→1, 01→1, 10→1, 11→0.
- XOR: 00→0, 01→1, 10→1, 11→0.
- OR: 00→0, 01→1, 10→1, 11→1.

NAND is a universal gate (can implement any logic function).
''', "Truth tables and expressions for NAND, XOR, OR.")

add(56145, r'''## Simplification of Boolean Expression

> Note: the extracted text does not preserve overbars, so the exact complemented literals are ambiguous. The method below is general; an illustrative simplification is shown.

### General method

1. Write the expression as sum of products (SOP).
2. Factor common literals: $AB + A\bar B = A(B+\bar B)=A$.
3. Use identities: $X+\bar X=1$, $X\cdot \bar X=0$, $X+1=1$, $X\cdot 1=X$, absorption $X+XY=X$.
4. Verify with a truth table or K-map.

### Illustrative simplification (assuming the intended terms are $\bar A BC + A\bar B C + AB\bar C + \bar A\bar B\bar C$)

This is the even-parity function; its K-map has no adjacent 1s to combine, so it does **not** reduce to a single literal. It is already a minimal SOP (4 minterms) unless implemented with XOR gates:

$$Y = A \oplus B \oplus C \text{ (odd parity? check)}$$

Actually $\bar A\bar B\bar C + \bar A BC + A\bar B C + AB\bar C$ is **even parity** (even number of 1s), equivalently $Y = \overline{A \oplus B \oplus C}$.

### If instead the intended terms pair up (e.g., $\bar A BC + A\bar B C$ etc.), factor common literals to reduce.

Always confirm the final expression against the truth table of the original.
''', "Noted overbar ambiguity, gave general method and illustrative parity result.")

add(56146, r'''## Master-Slave JK Flip-Flop

### Construction

Two JK flip-flops connected in series: the first (master) receives the clock $CLK$; the second (slave) receives $\overline{CLK}$. The master's outputs feed the slave's inputs (J,K).

```
   J,K -> [Master FF (CLK)] -> Qm -> [Slave FF (CLK_bar)] -> Q
```

### Working

- When $CLK=1$: master is active and responds to J,K; slave is disabled, output holds.
- When $CLK=0$: master is disabled (holds state); slave becomes active and copies master's state to output.
- Output changes only on the clock edge (negative edge for this arrangement), preventing race-around.

### Truth table (JK)

| J | K | Next state |
|---|---|---|
| 0 | 0 | Hold |
| 0 | 1 | Reset (0) |
| 1 | 0 | Set (1) |
| 1 | 1 | Toggle |

### Advantages

- Eliminates race-around condition of level-triggered JK.
- Output changes on clock edge (edge-triggered behaviour).

### Limitations

- Propagation delay (two stages).
- More complex than D flip-flop.
''', "Explained construction, working, truth table and advantages.")

add(56148, r'''## Depletion-Type MOSFET - Construction

A depletion MOSFET has a physically implanted channel between source and drain, so it conducts at $V_{GS}=0$; gate voltage can deplete (or for enhancement mode also enhance) the channel.

### Structure (N-channel depletion MOSFET)

- **Substrate (P-type)** body.
- Two heavily doped N+ regions: **source** and **drain**.
- A thin **N-type channel** implanted between them.
- **Gate** electrode over the channel, separated by a thin **SiO$_2$** (oxide) layer.
- Terminals: Gate (G), Source (S), Drain (D), Body (B).

### Sketch (cross-section)

```
        Gate (metal/poly)
   +------+-----+------+
   |      SiO2 (oxide)  |
   +------+-----+------+
   |  N+  |  N  |  N+  |   <- channel (N) implanted
   +------+-----+------+
   |     P substrate     |
   +---------------------+
      S         D
```

### Operation

- $V_{GS}=0$: channel exists → device ON (depletion mode default).
- $V_{GS}<0$: depletes channel → current decreases; at $V_{GS}=V_P$ (pinch-off) channel fully depleted → OFF.
- $V_{GS}>0$: enhances channel → more current (enhancement mode also possible).

### Symbols

Arrow on source indicates channel type; for depletion MOSFET the channel line is solid (indicating built-in channel) unlike enhancement (broken line).

### Applications

Analog switches, current sources, RF amplifiers, load devices in CMOS.
''', "Described depletion MOSFET structure, cross-section sketch, operation and symbols.")

add(56149, r'''## JFET Characteristics, Inverting/Non-Inverting Amplifier Gain, Integrator Output

### Part A - JFET characteristics

JFET is a voltage-controlled device where gate-source voltage $V_{GS}$ controls drain current $I_D$.

- **Transfer characteristic (Shockley equation):**
  $$I_D = I_{DSS}\left(1 - \frac{V_{GS}}{V_P}\right)^2$$
  where $I_{DSS}$ is drain current at $V_{GS}=0$, $V_P$ is pinch-off voltage.
- **Output characteristics:** $I_D$ vs $V_{DS}$ for different $V_{GS}$; regions: ohmic (linear), saturation (active), breakdown.
- High input impedance, low noise; used in front-end amplifiers.

### Part B - Inverting amplifier

```
   Vin --[Rin]--+-- [Op-Amp -] -> Vout
                |      |
               [Rf]----
```

Gain:
$$A_v = \frac{V_{out}}{V_{in}} = -\frac{R_f}{R_{in}}$$

### Part C - Non-inverting amplifier

$$A_v = 1 + \frac{R_f}{R_{in}}$$

Input applied to non-inverting terminal; feedback resistor from output to inverting input.

### Part D - Integrator

For an op-amp integrator:

$$V_{out}(t) = -\frac{1}{RC}\int_0^t V_{in}(\tau)\,d\tau + V_{out}(0)$$

In frequency domain: $H(j\omega) = -\frac{1}{j\omega RC}$; gain decreases with frequency at -20 dB/decade.
''', "Covered JFET Shockley equation, inverting/non-inverting gain and integrator output.")

add(56150, r'''## Voltage-to-Current Converter and 555 Timer Monostable Multivibrator

### Part A - Voltage-to-current (V-I) converter

A V-I converter (transconductance amplifier) produces an output current proportional to input voltage.

**Circuit (op-amp based):** input voltage $V_{in}$ applied to non-inverting input; feedback resistor $R$ from output to inverting input; load $R_L$ in feedback path (or at output). For the basic circuit:

$$I_{out} = \frac{V_{in}}{R}$$

(independent of $R_L$ within compliance range).

**Applications:** LED drive, sensor excitation, current-mode control, 4-20 mA transmitters.

### Part B - 555 timer as monostable multivibrator

**Circuit:** 555 in monostable mode: trigger pulse at pin 2, timing resistor $R$ and capacitor $C$ between Vcc and threshold (pin 6), output at pin 3, reset at pin 4.

**Operation:**
1. Stable state: output LOW, capacitor discharged.
2. Negative trigger pulse (< Vcc/3) sets internal flip-flop → output HIGH, capacitor charges through R.
3. When capacitor voltage reaches 2Vcc/3, comparator resets flip-flop → output LOW, capacitor discharges.
4. Output pulse width: $T = 1.1\, R C$.

**Waveforms:**

```
Trigger:  ____|____|________
Output:   ____|----|________   (pulse width T)
Cap:      ____/----\________   (charges to 2/3 Vcc then discharges)
```

**Applications:** pulse generation, timers, one-shot, touch switches, frequency division.
''', "Covered V-I converter equation and 555 monostable operation with pulse width formula and waveforms.")

batch_name = f"{unit}-0001"
payload = {
    "batch": batch_name,
    "generated_by": "SubQ Savant 1.4 (OpenCode)",
    "subject": "MRT203",
    "answers": A
}
path = out / f"batch-{unit}-0001.json"
path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
print("wrote", path, "entries", len(A))
