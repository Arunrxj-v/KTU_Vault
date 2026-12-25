"""Batch 211: generate and validate exact authored answers for Q25564, Q25760, Q25762, Q25765.

Q25564 (ECT202 2026-January Supplementary p2, printed Q15, 14 marks) had a short
499-char answer; the three EC363 paper-1599 rows had illustrative answers because
the scanned transportation tables were not extracted. Exact tables were read from
the source paper images and solved; old answers are preserved as answer_versions
by scripts/load_authored_answers.py when batch-9118.json is loaded.
"""
import json
from pathlib import Path

OUT = Path("data/generated-answers/batches/batch-9118.json")

Q25564 = """## Common-Source MOSFET Amplifier (14 marks)

### Circuit diagram and working

A common-source (CS) amplifier uses an n-channel enhancement MOSFET with its source at AC ground
(or tied to a source resistor Rs bypassed by Cs), drain connected to VDD through RD, and an output
taken at the drain. The gate is biased by the voltage-divider R1-R2 (or a gate resistor RG to ground
with a coupling capacitor Cin applied to the gate). A load RL is coupled to the drain through Cout.

At the quiescent point, VGS = V1 - VDD*R2/(R1+R2) > VT, giving ID = Kn(VGS - VT)^2 (with
Kn = (1/2)*mu_n*Cox*(W/L)) and VDS = VDD - ID*RD. A positive small-signal input v_i raises v_GS,
increases i_D = gm*v_gs, and hence lowers the drain voltage: the output is inverted (180 degrees
phase shift). The transistor's high input resistance (gate draws negligible DC current) and useful
voltage gain make the CS stage the basic voltage amplifier.

### Small-signal equivalent and derived expressions

With the source at AC ground and r_o the finite output resistance of the MOSFET,
v_gs = v_i and the drain current source is gm*v_gs from drain to source. Therefore

    v_o = -gm*v_gs * (RD || RL || r_o)

**Voltage gain:**
    A_v = v_o/v_i = -gm*(RD || RL || r_o) ≈ -gm*(RD || RL)   when r_o >> RD
where gm = dID/dVGS = 2*sqrt(Kn*ID) = 2*ID/(VGS - VT) = 2(VGS - VT)/VT for a self-biased
or divider-biased stage. If an unbypassed source resistor Rs is present,
    A_v = -gm*(RD || RL || r_o)/(1 + gm*Rs) ≈ -Rs_eff/Rs for large gm*Rs.

**Input impedance:** the gate draws no current, so the input resistance is set solely by the bias network:
    Z_in = R1 || R2   (or RG for a single gate resistor); at high frequency,
    Z_in = (R1 || R2) || 1/(j*omega*(C_gs + C_gd*(1 - A_v)))  due to Miller multiplication.

**Output impedance:** set v_i = 0 (so v_gs = 0 and the controlled source carries no current);
looking into the drain gives
    Z_out = RD || r_o   (or RD || r_o || r_d of the load transistor in a current-source-loaded CS stage),
and with an unbypassed Rs, r_o is increased to about r_o(1 + gm*Rs), so Z_out ≈ RD || r_o(1 + gm*Rs).

Thus the CS amplifier gives a large, inverted voltage gain -gm(RD || RL || r_o), a very high
input impedance R1 || R2, and an output impedance RD || r_o."""

Q25760 = """## Initial Basic Feasible Solution by Least Cost (LC) Method - printed 4 a) (7 marks)

The transportation table from the paper (costs c_ij, supplies O1..O5 = 8, 7, 9, 3, 5 and
demands D1..D5 = 6, 8, 10, 4, 4; total supply = total demand = 32):

| | D1 | D2 | D3 | D4 | D5 | Supply |
|---|---|---|---|---|---|---|
| O1 | 73 | 40 | 9 | 79 | 20 | 8 |
| O2 | 62 | 93 | 96 | 8 | 13 | 7 |
| O3 | 96 | 65 | 80 | 50 | 65 | 9 |
| O4 | 57 | 58 | 29 | 12 | 87 | 3 |
| O5 | 56 | 23 | 87 | 18 | 12 | 5 |
| Demand | 6 | 8 | 10 | 4 | 4 | 32 |

**LC allocation steps** (always choose the least available cost, allocate min(supply, demand),
cross out the satisfied row/column):

1. Least cost = 8 at (O2, D4): allocate min(7, 4) = **4**; D4 satisfied, O2 left 3.
2. Next least = 9 at (O1, D3): allocate min(8, 10) = **8**; O1 exhausted, D3 left 2.
3. Next least = 12 at (O5, D5): allocate min(5, 4) = **4**; D5 satisfied, O5 left 1.
   (Cell (O4, D4) = 12 is unavailable because D4 is already satisfied.)
4. Next least = 23 at (O5, D2): allocate min(1, 8) = **1**; O5 exhausted, D2 left 7.
5. Next least = 29 at (O4, D3): allocate min(3, 2) = **2**; D3 satisfied, O4 left 1.
6. Next least = 57 at (O4, D1): allocate min(1, 6) = **1**; O4 exhausted, D1 left 5.
7. Next least = 62 at (O2, D1): allocate min(3, 5) = **3**; O2 exhausted, D1 left 2.
8. Remaining row O3 (9) and columns D1 (2), D2 (7): allocate **2** to (O3, D1) and **7** to (O3, D2).

**IBFS allocation table and cost:**

| From / To | D1 | D2 | D3 | D4 | D5 | Supply |
|---|---|---|---|---|---|---|
| O1 | - | - | 8 (9) | - | - | 8 |
| O2 | 3 (62) | - | - | 4 (8) | - | 7 |
| O3 | 2 (96) | 7 (65) | - | - | - | 9 |
| O4 | 1 (57) | - | 2 (29) | - | - | 3 |
| O5 | - | 1 (23) | - | - | 4 (12) | 5 |
| Demand | 6 | 8 | 10 | 4 | 4 | 32 |

Number of positive allocations = 9 = m + n - 1 = 5 + 5 - 1, so the solution is non-degenerate
and is an IBFS. Total transportation cost:
Z = 8*9 + 3*62 + 4*8 + 2*96 + 7*65 + 1*57 + 2*29 + 1*23 + 4*12
= 72 + 186 + 32 + 192 + 455 + 57 + 58 + 23 + 48 = **1123**.

Note: the zero-cost-free tie at (O4, D4) = 12 cannot be used because D4 was already satisfied
by the cheaper (O2, D4) = 8; hence the minimum-cost allocation above has cost 1123."""

Q25762 = """## Optimal Solution by MODI (u-v) Method - printed 4 b) (8 marks)

Transportation table from the paper (supplies O1, O2, O3 = 30, 50, 20; demands
D1, D2, D3, D4 = 20, 40, 30, 10; total = 100):

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| O1 | 1 | 2 | 1 | 4 | 30 |
| O2 | 3 | 3 | 2 | 1 | 50 |
| O3 | 4 | 2 | 5 | 9 | 20 |
| Demand | 20 | 40 | 30 | 10 | 100 |

**Step 1: Initial BFS (least cost / row minima).**
Allocations: (O1,D1)=20, (O1,D2)=10, (O2,D2)=10, (O2,D3)=30, (O2,D4)=10, (O3,D2)=20.
There are 6 = 3 + 4 - 1 positive allocations, so the BFS is non-degenerate.
Initial cost = 20*1 + 10*2 + 10*3 + 30*2 + 10*1 + 20*2 = 180.

**Step 2: Compute duals u_i and v_j for basic cells from u_i + v_j = c_ij.**
Set u1 = 0. Then from (O1,D1): v1 = 1; from (O1,D2): v2 = 2;
from (O2,D2): u2 = 3 - 2 = 1; from (O2,D3): v3 = 2 - 1 = 1;
from (O2,D4): v4 = 1 - 1 = 0; from (O3,D2): u3 = 2 - 2 = 0.
So u = (0, 1, 0), v = (1, 2, 1, 0).

**Step 3: Opportunity costs for non-basic cells, d_ij = u_i + v_j - c_ij.**

| Cell | d_ij | Cell | d_ij |
|---|---|---|---|
| (O1,D3) | 0 + 1 - 1 = 0 | (O2,D1) | 1 + 1 - 3 = -1 |
| (O1,D4) | 0 + 0 - 4 = -4 | (O3,D1) | 0 + 1 - 4 = -3 |
| | | (O3,D3) | 0 + 1 - 5 = -4 |
| | | (O3,D4) | 0 + 0 - 9 = -9 |

All d_ij <= 0, so this BFS is already **optimal** (with an alternate optimum at the zero
opportunity cell (O1,D3); the equivalent allocation (O1,D3)=10, (O2,D2)=20, (O2,D3)=20
also costs 180).

**Optimal allocation:**

| | D1 | D2 | D3 | D4 | Supply |
|---|---|---|---|---|---|
| O1 | 20 (1) | 10 (2) | - | - | 30 |
| O2 | - | 10 (3) | 30 (2) | 10 (1) | 50 |
| O3 | - | 20 (2) | - | - | 20 |
| Demand | 20 | 40 | 30 | 10 | 100 |

**Minimum transportation cost = 20*1 + 10*2 + 10*3 + 30*2 + 10*1 + 20*2 = 180.**"""

Q25765 = """## IBFS of the Transportation Problem by NWC and LC - printed 6 a) (7 marks)

Transportation table from the paper (supplies O1, O2, O3 = 7, 12, 11; demands
D1, D2, D3 = 10, 10, 10; total supply = total demand = 30):

| | D1 | D2 | D3 | Supply |
|---|---|---|---|---|
| O1 | 1 | 2 | 6 | 7 |
| O2 | 0 | 4 | 2 | 12 |
| O3 | 3 | 1 | 5 | 11 |
| Demand | 10 | 10 | 10 | 30 |

### (i) North-West Corner (NWC) method

Start at the north-west corner (O1, D1) and move right/down as supplies and demands are met:

1. (O1,D1): min(7, 10) = **7**; O1 exhausted, D1 left 3.
2. (O2,D1): min(12, 3) = **3**; D1 satisfied, O2 left 9.
3. (O2,D2): min(9, 10) = **9**; O2 exhausted, D2 left 1.
4. (O3,D2): min(11, 1) = **1**; D2 satisfied, O3 left 10.
5. (O3,D3): min(10, 10) = **10**; both satisfied.

| | D1 | D2 | D3 | Supply |
|---|---|---|---|---|
| O1 | 7 (1) | - | - | 7 |
| O2 | 3 (0) | 9 (4) | - | 12 |
| O3 | - | 1 (1) | 10 (5) | 11 |
| Demand | 10 | 10 | 10 | 30 |

Allocations = 5 = m + n - 1. **NWC cost = 7*1 + 3*0 + 9*4 + 1*1 + 10*5 = 7 + 0 + 36 + 1 + 50 = 94.**

### (ii) Least Cost (LC) method

Pick the least cost cell in the active submatrix repeatedly:

1. Least cost = 0 at (O2,D1): min(12, 10) = **10**; D1 satisfied, O2 left 2.
2. Next least = 1 at (O1,D1) crossed out; 1 at (O3,D2): min(11, 10) = **10**; D2 satisfied, O3 left 1.
3. Next least = 2 at (O2,D3): min(2, 10) = **2**; O2 exhausted, D3 left 8.
4. Next least = 5 at (O3,D3): min(1, 8) = **1**; O3 exhausted, D3 left 7.
5. Only O1 remains for D3: allocate **7** at (O1,D3).

| | D1 | D2 | D3 | Supply |
|---|---|---|---|---|
| O1 | - | - | 7 (6) | 7 |
| O2 | 10 (0) | - | 2 (2) | 12 |
| O3 | - | 10 (1) | 1 (5) | 11 |
| Demand | 10 | 10 | 10 | 30 |

Allocations = 5 = m + n - 1. **LC cost = 7*6 + 10*0 + 2*2 + 10*1 + 1*5 = 42 + 0 + 4 + 10 + 5 = 61.**

Hence LC gives the better initial basic feasible solution (cost 61 vs NWC cost 94)."""

payload = {
    "batch": 9118,
    "generated_by": "QA fixer batch 211 (authored from source paper images)",
    "answers": [
        {"question_id": 25564, "answer_md": Q25564,
         "references": [{"kind": "source_paper",
                         "title": "ECT202 2026-January Supplementary p2, printed Q15"}]},
        {"question_id": 25760, "answer_md": Q25760,
         "references": [{"kind": "source_paper",
                         "title": "EC363 2024-June Supplementary p2, printed Q4 a)"}]},
        {"question_id": 25762, "answer_md": Q25762,
         "references": [{"kind": "source_paper",
                         "title": "EC363 2024-June Supplementary p2, printed Q4 b)"}]},
        {"question_id": 25765, "answer_md": Q25765,
         "references": [{"kind": "source_paper",
                         "title": "EC363 2024-June Supplementary p3, printed Q6 a)"}]},
    ],
}
OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
import sys
sys.path.insert(0, '.')
from scripts.load_authored_answers import validate
for e in payload["answers"]:
    print(e["question_id"], "words", len(e["answer_md"].split()), "issues", validate(e["answer_md"], None))
