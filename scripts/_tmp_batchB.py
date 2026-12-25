import json
from pathlib import Path

unit = "s438-u3"
out = Path("/home/arun/projects/KTU_Supply_Assist/KTU-SupplyPrep/data/generated-answers/orchestration/out/s438-u3")

A = []
def add(qid, md, sc):
    A.append({"question_id": qid, "answer_md": md.strip(), "self_check": sc, "references": []})

add(56151, r'''## First-Order High-Pass Filter - Circuit and Frequency Response

### Circuit

A first-order (RC) high-pass filter passes high frequencies and attenuates low frequencies.

```
   Vin o----||----+----o Vout
             C    |
                  R
                  |
                 GND
```

(Alternatively, R and C swapped for low-pass; here series C, shunt R.)

### Transfer function

$$H(j\omega) = \frac{V_{out}}{V_{in}} = \frac{j\omega RC}{1 + j\omega RC}$$

Magnitude:
$$|H| = \frac{\omega RC}{\sqrt{1 + (\omega RC)^2}} = \frac{1}{\sqrt{1 + (1/(\omega RC))^2}}$$

Phase: $\phi = 90^\circ - \tan^{-1}(\omega RC)$.

### Cutoff frequency

$$f_c = \frac{1}{2\pi RC}$$

At $f_c$, gain is $-3$ dB (0.707 of passband).

### Frequency response (Bode)

```
Gain (dB)
  20 |        ___________
     |       /
  0  |      /
     |     /
 -20 |    /
     +---+----+----+-----> f (log)
        fc
```

- For $f \ll f_c$: gain rises at +20 dB/decade.
- For $f \gg f_c$: gain ≈ 0 dB (passband).
- Phase shifts from +90° to 0°.

### Applications

Coupling capacitors, removing DC offset, audio high-frequency emphasis, differentiator approximations.
''', "Circuit, transfer function, cutoff, Bode sketch and applications.")

add(56152, r'''## Voltage-Controlled Oscillator (VCO) - Working

A VCO is an oscillator whose frequency is controlled by an input (control) voltage.

### Block/working (op-amp/555 or dedicated IC like 8038/566)

```
   V_control -> [Integrator/Capacitor charging] -> [Comparator/Schmitt] -> [Output]
                       ^                                                |
                       |_____________ feedback (discharge) _____________|
```

### Working principle (capacitor charging type)

1. Control voltage sets a charging current into a capacitor.
2. Capacitor voltage ramps up linearly.
3. When it reaches a threshold, a comparator triggers a discharge (or flips a switch).
4. Capacitor discharges and the cycle repeats.
5. Output frequency $f \propto V_{control}$ (linear tuning range).

For a 555-based VCO or dedicated IC (e.g., NE566), control voltage at pin 5 (555) modulates threshold, changing frequency.

### Key parameters

- Tuning range (min/max frequency), linearity (MHz/V), phase noise, settling time.
- Applications: PLL, FM/FSK modulation, function generators, clock recovery.

### Sketch

```
   Vctrl --> [I source] --> C --> [Comp] --> square wave out
                           |        |
                           +-- discharge switch
```
''', "Explained VCO working with diagram and parameters.")

add(56153, r'''## Half Subtractor - Design Using Logic Gates

### Function

Subtracts two single bits: $A - B$, producing Difference $D$ and Borrow $B_{out}$.

### Truth table

| A | B | Difference D | Borrow Bout |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

### Boolean expressions

$$D = A \oplus B = A\bar B + \bar A B$$
$$B_{out} = \bar A \cdot B$$

### Circuit

- XOR gate for Difference.
- AND gate with NOT on A for Borrow.

```
   A ----+----[XOR]---- D
         |      |
   B ----+------+
         |
   A --[NOT]--[AND]---- Bout
         |      |
   B ----+------+
```

### Limitation

No borrow-in input; full subtractor adds borrow-in for multi-bit subtraction.
''', "Truth table, expressions and gate-level circuit for half subtractor.")

add(56154, r'''## 1-to-8 Demultiplexer and 4-Bit Binary-to-Gray Code Converter

### Part A - 1-to-8 Demultiplexer

A demux routes one input to one of $2^n$ outputs selected by $n$ select lines.

- Inputs: data $D$, select lines $S_2,S_1,S_0$.
- Outputs: $Y_0 \dots Y_7$.
- $Y_i = D \cdot \overline{S_2}\dots$ (minterm of select lines).

Implementation: 3-to-8 decoder with data input ANDed; or logic gates. E.g., $Y_0 = D \cdot \bar S_2 \bar S_1 \bar S_0$.

### Part B - 4-bit Binary to Gray code converter

Gray code differs in one bit between adjacent values, reducing switching noise.

Conversion: $G_3 = B_3$; $G_i = B_i \oplus B_{i+1}$ for $i=2,1,0$.

| Binary B3 B2 B1 B0 | Gray G3 G2 G1 G0 |
|---|---|
| 0000 | 0000 |
| 0001 | 0001 |
| 0010 | 0011 |
| 0011 | 0010 |
| ... | ... |

Circuit: three XOR gates:
- $G_3 = B_3$
- $G_2 = B_3 \oplus B_2$
- $G_1 = B_2 \oplus B_1$
- $G_0 = B_1 \oplus B_0$

Applications: rotary encoders, K-map ordering, error reduction in digital systems.
''', "Designed 1-to-8 demux and binary-to-Gray converter with equations.")

add(56155, r'''## 3-Bit Synchronous Up Counter Using D Flip-Flops

### Design

A synchronous counter updates all flip-flops on the same clock edge, avoiding ripple delay.

State sequence: 000 → 001 → 010 → ... → 111 → 000.

### D flip-flop input equations

For D FF, $D_i = Q_i^+$ (next state). Using present states $Q_2 Q_1 Q_0$:

- $D_0 = \bar Q_0$ (toggles every clock)
- $D_1 = Q_1 \oplus Q_0$
- $D_2 = Q_2 \oplus (Q_1 \cdot Q_0)$

### Circuit

- Three D flip-flops clocked by common CLK.
- Combinational logic (XOR/AND) generates D inputs from present Q outputs.
- Optional asynchronous reset to 000.

### State table (abbreviated)

| Present Q2Q1Q0 | Next Q2Q1Q0 | D2D1D0 |
|---|---|---|
| 000 | 001 | 001 |
| 001 | 010 | 010 |
| 011 | 100 | 100 |
| 111 | 000 | 000 |

### Advantages over ripple counter

Faster, no cumulative propagation delay, glitch-free state transitions.
''', "D FF input equations and synchronous 3-bit up counter design.")

add(56156, r'''## Mod-5 Asynchronous Counter and Sequence Detector (101)

### Part A - Mod-5 asynchronous (ripple) counter

Counts 0 to 4 then resets. Use 3 T (or JK) flip-flops in ripple configuration with a reset when count reaches 5 (101).

- Flip-flops toggle; output of one clocks the next.
- Decoding 101 (Q2=1, Q1=0, Q0=1) triggers asynchronous clear to reset all FFs to 000.
- Count sequence: 000,001,010,011,100, then reset to 000.

Circuit: 3 FFs + NAND gate decoding 101 connected to CLEAR (active low) with gating to avoid spikes.

### Part B - Sequence detector: output 1 when 101 is detected

Design a Mealy/Moore FSM.

States:
- S0: no relevant prefix.
- S1: received "1".
- S2: received "10".
- S3: received "101" (output 1).

Transitions on input x:
- S0 --0--> S0; --1--> S1
- S1 --0--> S2; --1--> S1
- S2 --0--> S0; --1--> S3 (output 1)
- S3 --0--> S2; --1--> S1

### State encoding and logic

Use D flip-flops for state bits. Derive transition table, then K-maps for D inputs and output Z. Implement with combinational logic (AND/OR/NOT) and flip-flops.

### Mealy output

$Z = 1$ when in S2 and input x=1 (detects 101, including overlapping sequences).

### Applications

Pattern detection in serial data, communication protocols, control sequences.
''', "Designed mod-5 ripple counter and 101 sequence detector FSM with states/transitions.")

batch_name = f"{unit}-0002"
payload = {
    "batch": batch_name,
    "generated_by": "SubQ Savant 1.4 (OpenCode)",
    "subject": "MRT203",
    "answers": A
}
path = out / f"batch-{unit}-0002.json"
path.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
print("wrote", path, "entries", len(A))
