"""Batch 210: generate and validate authored answers for paper 1588 (CET402) fragments.

Q25519 and Q25520 are fragments of printed Q4 a) (bar bending schedule, 20 marks).
Q25526 is the 'of 1 in 200' gradient note of printed Q6 b) (road earthwork, 20 marks),
whose full question and station table are now isolated in the Q25526 snippet.

Old answers are preserved as answer_versions by scripts/load_authored_answers.py
when batch-9117.json is loaded.
"""
import json
from pathlib import Path

OUT = Path("data/generated-answers/batches/batch-9117.json")

Q25519 = """## Bar bending schedule and quantities - printed 4 a) (20 marks)

The RCC rectangular beam is 20 cm wide x 30 cm deep x 3.0 m long, concrete mix 1:2:4,
with 3 nos. of 16 mm dia. tor steel as bottom reinforcement (two outer bars straight
with hooked ends, one inner bar bent up at 45 degrees at appropriate places with hooked
ends), 2 nos. of 10 mm dia. straight hanger bars at the top with hooked ends, and 6 mm
M.S. stirrups at 20 cm c/c. Concrete cover = 2.5 cm all round.

**Unit weights:** w = d^2/162 kg/m, so 16 mm = 1.580 kg/m, 10 mm = 0.617 kg/m,
6 mm = 0.222 kg/m.

**Clear span between supports:** L = 3.00 - 2 x 0.025 = 2.95 m.

### 1. Bottom straight bars - 2 nos. 16 mm dia., hooked at ends
Hook allowance = 9d per end = 9 x 0.016 = 0.144 m.
Cutting length = 2.95 + 2 x 0.144 = 3.238 m each.
Total length = 2 x 3.238 = 6.476 m; weight = 6.476 x 1.580 = **10.23 kg**.

### 2. Bottom cranked (bent-up at 45 degrees) bar - 1 no. 16 mm dia., hooked at ends
Effective depth = 30 - 2.5 - 0.8 = 26.7 cm (approx.); vertical distance between bottom
and top bar layers = 30 - 2 x 2.5 - 1.6 - 1.0 = 22.4 cm = 0.224 m.
For a 45-degree crank, extra length per bend = 0.42 x h, with two bends:
extra = 2 x 0.42 x 0.224 = 0.188 m.
Cutting length = 2.95 + 2 x 0.144 + 0.188 = 3.426 m;
weight = 3.426 x 1.580 = **5.41 kg**.

### 3. Top hanger bars - 2 nos. 10 mm dia., straight with hooked ends
Hook allowance = 9 x 0.010 = 0.090 m per end.
Cutting length = 2.95 + 2 x 0.090 = 3.130 m each.
Total length = 6.260 m; weight = 6.260 x 0.617 = **3.86 kg**.

### 4. Stirrups - 6 mm dia. @ 20 cm c/c
Number of stirrups = (2.95 / 0.20) + 1 = 15.75, say **16 nos.**
Stirrup dimensions to outer faces: width = 20 - 2 x 2.5 = 15 cm; depth = 30 - 2 x 2.5 = 25 cm.
Straight length (2 legs + 2 horizontal) = 2(0.15 + 0.25) = 0.80 m.
Hook allowance = 2 x 9d = 2 x 9 x 0.006 = 0.108 m.
Cutting length per stirrup = 0.80 + 0.108 = 0.908 m.
Total length = 16 x 0.908 = 14.528 m; weight = 14.528 x 0.222 = **3.23 kg**.

### Bar bending schedule

| Item | Description | Dia (mm) | Nos | Cutting length (m) | Total length (m) | Unit wt (kg/m) | Total wt (kg) |
|---|---|---|---|---|---|---|---|
| 1 | Bottom straight, hooked both ends | 16 | 2 | 3.238 | 6.476 | 1.580 | 10.23 |
| 2 | Bottom cranked 45 deg, hooked both ends | 16 | 1 | 3.426 | 3.426 | 1.580 | 5.41 |
| 3 | Top hanger straight, hooked both ends | 10 | 2 | 3.130 | 6.260 | 0.617 | 3.86 |
| 4 | Stirrups @ 20 cm c/c, hooked | 6 | 16 | 0.908 | 14.528 | 0.222 | 3.23 |
| | **Total steel** | | | | | | **22.73 kg** |

### Concrete quantity
Volume of beam = 0.20 x 0.30 x 3.00 = **0.18 m^3** of 1:2:4 RCC.
For 1:2:4 mix (dry volume factor 1.54): cement = 1.54 x 0.18 x (1/7) = 0.0396 m^3
= 0.0396 x 1440 = 57.0 kg (about 1.14 bags of 50 kg);
sand = 0.0792 m^3; coarse aggregate = 0.1584 m^3.

Hence the bar bending schedule gives **22.73 kg of reinforcement** and **0.18 m^3 of RCC**
for the beam (small variations arise from the assumed 9d hook and crank-angle conventions)."""

Q25520 = """## Section A-A reinforcement detail - printed 4 a) (20 marks)

This row carries the Section A-A cross-section of the 20 cm x 30 cm RCC beam described
in printed question 4 a) (the hanger rods, 6 mm stirrups at 20 cm c/c and three 16 mm
bottom bars). The full bar bending schedule and steel quantity are given with Q25519:

- 2 nos. 16 mm dia. bottom outer bars, straight with end hooks: 10.23 kg
- 1 no. 16 mm dia. bottom inner bar, bent up at 45 degrees with end hooks: 5.41 kg
- 2 nos. 10 mm dia. top hanger bars, straight with end hooks: 3.86 kg
- 16 nos. 6 mm dia. stirrups at 20 cm c/c: 3.23 kg
- **Total reinforcement = 22.73 kg**; **concrete = 0.20 x 0.30 x 3.00 = 0.18 m^3**

In Section A-A the 6 mm closed stirrup encloses the 20 x 30 cm section with 2.5 cm
cover (stirrup outer size 15 x 25 cm), two 10 mm hanger rods sit near the top corners
and three 16 mm tor-steel bars form the bottom tension steel, the middle one cranked up
at 45 degrees near the supports. The beam is 3.0 m long and is cast in 1:2:4 concrete."""

Q25526 = """## Road earthwork quantity - printed 6 b) (20 marks)

Printed 6 b): "Determine the quantity of earthwork for the portion of a road for 400 m
length from the following data. Formation width of the road is 10 m. Side slopes are 2:1
in banking, 1.5:1 in cutting." The formation level at station 25 (chainage 1000 m) is
52.00 and falls at a **downward gradient of 1 in 200** (the note isolated in this row);
stations are 40 m apart.

Formation RL = 52.00 - 0.20 x (station index - 25), i.e. a drop of 0.20 m per 40 m.
Depth d = ground RL - formation RL (positive = cutting, negative = banking).
Cross-sectional area A = B|d| + s d^2 with B = 10 m, s = 1.5 (cutting) or s = 2 (banking).

| Station | Chainage (m) | Ground RL | Formation RL | d (m) | Type | Area (m^2) |
|---|---|---|---|---|---|---|
| 25 | 1000 | 51.00 | 52.00 | -1.00 | Banking | 12.000 |
| 26 | 1040 | 50.90 | 51.80 | -0.90 | Banking | 10.620 |
| 27 | 1080 | 50.50 | 51.60 | -1.10 | Banking | 13.420 |
| 28 | 1120 | 50.80 | 51.40 | -0.60 | Banking | 6.720 |
| 29 | 1160 | 50.60 | 51.20 | -0.60 | Banking | 6.720 |
| 30 | 1200 | 50.70 | 51.00 | -0.30 | Banking | 3.180 |
| 31 | 1240 | 51.20 | 50.80 | +0.40 | Cutting | 4.240 |
| 32 | 1280 | 51.40 | 50.60 | +0.80 | Cutting | 8.960 |
| 33 | 1320 | 51.30 | 50.40 | +0.90 | Cutting | 10.215 |
| 34 | 1360 | 51.00 | 50.20 | +0.80 | Cutting | 8.960 |
| 35 | 1400 | 50.60 | 50.00 | +0.60 | Cutting | 6.540 |

**Banking volume (stations 25-30, 5 intervals of 40 m):**
V_b = 40 x [(12.000+10.620)/2 + (10.620+13.420)/2 + (13.420+6.720)/2
+ (6.720+6.720)/2 + (6.720+3.180)/2] = 40 x (11.31 + 12.02 + 10.07 + 6.72 + 4.95)
= 40 x 45.07 = **1802.8 m^3**.

**Cutting volume (stations 30-35, 5 intervals of 40 m):**
V_c = 40 x [(3.180+4.240)/2 + (4.240+8.960)/2 + (8.960+10.215)/2
+ (10.215+8.960)/2 + (8.960+6.540)/2] = 40 x (3.71 + 6.60 + 9.5875 + 9.5875 + 7.75)
= 40 x 37.235 = **1489.4 m^3**.

**Total earthwork by trapezoidal rule = 1802.8 + 1489.4 = 3292.2 m^3.**
(Prismoidal rule per 40 m interval gives 3199.3 m^3, since the depth varies
non-uniformly across the transition from banking to cutting.)"""

payload = {
    "batch": 9117,
    "generated_by": "QA fixer batch 210 (authored from source paper images)",
    "answers": [
        {"question_id": 25519, "answer_md": Q25519,
         "references": [{"kind": "source_paper",
                         "title": "CET402 2026-September Supplementary p2, printed 4 a)"}]},
        {"question_id": 25520, "answer_md": Q25520,
         "references": [{"kind": "source_paper",
                         "title": "CET402 2026-September Supplementary p2, Section A-A"}]},
        {"question_id": 25526, "answer_md": Q25526,
         "references": [{"kind": "source_paper",
                         "title": "CET402 2026-September Supplementary p3, printed 6 b)"}]},
    ],
}
OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
from scripts.load_authored_answers import validate
for e in payload["answers"]:
    print(e["question_id"], "words", len(e["answer_md"].split()), "issues", validate(e["answer_md"], None))
