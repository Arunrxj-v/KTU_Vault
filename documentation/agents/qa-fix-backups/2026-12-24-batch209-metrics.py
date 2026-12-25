"""Compute exact answers for MAT202 paper 1569 questions 25132, 25134, 25140."""
from fractions import Fraction as F
import numpy as np

# Q25132: f(x)=c x^2, |x|<=1
c = F(3, 2)
EX = c * (F(1, 4) - F(-1, 4))
EX2 = c * (F(1, 5) - F(-1, 5))
VAR = EX2 - EX**2
P_ge_half = c * (F(1, 3) - F(1, 24))
print("25132: c=", c, "E(X)=", EX, "E(X^2)=", EX2, "V(X)=", VAR, "P(X>=1/2)=", P_ge_half)

# Q25134 b: f(x)=0.09375(4-x^2)=3/32(4-x^2), -2<=x<=2
k = F(3, 32)
P_gt0 = k * (F(8) - F(8, 3))
P_m1_1 = k * (2 * (F(4) - F(1, 3)))
P_tail = 1 - k * 2 * (F(4) - F(1, 24))
print("25134b: norm=", k * (F(16) - F(16, 3)), "P(X>0)=", P_gt0, "P(-1<X<1)=", P_m1_1, "P(tail)=", P_tail, float(P_tail))

# Q25140: x 20..45 step 5, y 354 332 291 260 231 204 -> Newton forward at x=22
x = [20, 25, 30, 35, 40, 45]
y = [354, 332, 291, 260, 231, 204]
rows = [y[:]]
while len(rows[-1]) > 1:
    prev = rows[-1]
    rows.append([prev[i+1] - prev[i] for i in range(len(prev)-1)])
u = (22 - 20) / 5
val = y[0]
term_factors = [1.0]
for i in range(1, len(rows)):
    f = 1.0
    for j in range(i):
        f *= (u - j)
    f /= np.math.factorial(i) if hasattr(np, 'math') else __import__('math').factorial(i)
    term_factors.append(f)
    val += f * rows[i][0]
print("25140: forward diffs table:")
for i, r in enumerate(rows):
    print("  D^%d" % i, r)
print("  u=", u, "terms=", [t * rows[i][0] for i, t in enumerate(term_factors)], "y(22)=", val)

# verify with Lagrange interpolation
from math import prod
lag = sum(y[j] * prod((22 - x[k])/(x[j]-x[k]) for k in range(len(x)) if k != j) for j in range(len(x)))
print("  Lagrange check y(22)=", lag)
