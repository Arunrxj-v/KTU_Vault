"""Build batch-9116 answers for QA batch 209 (questions 25132, 25134, 25140, 25288)."""
import json
from pathlib import Path

answers = [
  {
    "question_id": 25132,
    "answer_md": r"""## Density $f(x)=cx^2$ for $|x|\le 1$

Printed as 13 b) parts 1–2 (MAT202, paper 1569 p2); the full density is read from the question snippet. (Part 3 of 13 b), $P(X\ge 1/2)$, is stored in a separate row.)

### 1. Find the constant $c$

A probability density must integrate to 1:

$$\int_{-1}^{1} c x^2\,dx = c\left[\frac{x^3}{3}\right]_{-1}^{1}=c\left(\frac13+\frac13\right)=\frac{2c}{3}=1 \quad\Longrightarrow\quad \boxed{c=\tfrac32}$$

### 2. Find $E(X)$ and $V(X)$

$$E(X)=\int_{-1}^{1} x\cdot \tfrac32 x^2\,dx=\tfrac32\left[\frac{x^4}{4}\right]_{-1}^{1}=0$$

(the integrand $\tfrac32 x^3$ is odd over the symmetric interval $[-1,1]$).

$$E(X^2)=\int_{-1}^{1} x^2\cdot \tfrac32 x^2\,dx=\tfrac32\left[\frac{x^5}{5}\right]_{-1}^{1}=\tfrac32\cdot\frac25=\frac35$$

$$V(X)=E(X^2)-[E(X)]^2=\frac35-0=\boxed{\tfrac{3}{80}=0.0375}$$

(For reference, part 3 of the printed question asks $P(X\ge 1/2)=\tfrac32\int_{1/2}^{1}x^2dx=\tfrac32\left(\tfrac13-\tfrac1{24}\right)=\tfrac7{16}=0.4375$.)""",
    "self_check": "Normalisation 2c/3=1 -> c=3/2; odd integrand gives E(X)=0; E(X^2)=3/5; V(X)=3/80."
  },
  {
    "question_id": 25134,
    "answer_md": r"""## Question 14: buses and measurement error (MAT202, paper 1569 p3)

Printed 14 a) and 14 b) carry 7 marks each (14 marks total for Q14). This stored row covers both subparts; 14 a) is reproduced here for completeness and 14 b) is solved from the density shown in the snippet.

### 14 a) Buses every 15 minutes from 8 a.m.

A passenger arrives uniformly in the 30-minute window 8:00–8:30. Buses arrive at 8:00, 8:15, 8:30 (and 8:45, which cannot be waited for). If the arrival time is $T\sim U(0,30)$ minutes after 8:00, the waiting time is

$$W=\begin{cases}15-T, & 0\le T<15\\ 30-T, & 15\le T\le 30\end{cases}$$

so $W$ is uniform on $(0,15)$ with $P(W\le w)=w/15$.

- **(i) $P(W<6)=6/15=0.4$.**
- **(ii) $P(W\ge 12)=(15-12)/15=3/15=0.2$.**

### 14 b) Measurement-error density

$$f(x)=\begin{cases}0.09375\,(4-x^2)=\dfrac{3}{32}(4-x^2), & -2\le x\le 2\\ 0, & \text{otherwise}\end{cases}$$

Check: $\dfrac{3}{32}\left[4x-\dfrac{x^3}{3}\right]_{-2}^{2}=\dfrac{3}{32}\cdot\dfrac{32}{3}=1$.

Since $f$ is even, $P(X>0)=\tfrac12$.

$$P(-1<X<1)=2\cdot\frac{3}{32}\int_0^1(4-x^2)dx=\frac{3}{16}\left(4-\frac13\right)=\frac{11}{16}=0.6875$$

$$P(-0.5\le X\le 0.5)=2\cdot\frac{3}{32}\int_0^{1/2}(4-x^2)dx=\frac{3}{16}\left(2-\frac1{24}\right)=\frac{95}{128}$$

$$P(X<-0.5\ \text{or}\ X>0.5)=1-\frac{95}{128}=\boxed{\frac{33}{128}=0.2578125}$$

**Answers:** (1) $P(X>0)=0.5$; (2) $P(-1<X<1)=11/16=0.6875$; (3) $P(X<-0.5\text{ or }X>0.5)=33/128\approx0.2578$. """,
    "self_check": "Density normalises to 1; even symmetry gives 1/2; P(-1<X<1)=11/16; tail=33/128."
  },
  {
    "question_id": 25140,
    "answer_md": r"""## 18 a) Compute $y(22)$ by Newton's forward difference formula (MAT202, paper 1569 p3, 7 marks)

From the printed table, $h=5$ and $x_0=20$, so

$$u=\frac{x-x_0}{h}=\frac{22-20}{5}=0.4$$

### Forward-difference table

| $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ | $\Delta^4 y$ | $\Delta^5 y$ |
|---|---|---|---|---|---|---|
| 20 | 354 | -22 | -19 | 29 | -37 | 45 |
| 25 | 332 | -41 | 10 | -8 | 8 | |
| 30 | 291 | -31 | 2 | 0 | | |
| 35 | 260 | -29 | 2 | | | |
| 40 | 231 | -27 | | | | |
| 45 | 204 | | | | | |

The leading forward differences are $\Delta y_0=-22$, $\Delta^2 y_0=-19$, $\Delta^3 y_0=29$, $\Delta^4 y_0=-37$, $\Delta^5 y_0=45$.

### Substitute in Newton's forward formula

$$y(x)=y_0+u\Delta y_0+\frac{u(u-1)}{2!}\Delta^2y_0+\frac{u(u-1)(u-2)}{3!}\Delta^3y_0+\frac{u(u-1)(u-2)(u-3)}{4!}\Delta^4y_0+\frac{u(u-1)\cdots(u-4)}{5!}\Delta^5y_0$$

With $u=0.4$:

- $y_0=354$
- $0.4(-22)=-8.8$
- $\dfrac{0.4(-0.6)}{2}(-19)=+2.28$
- $\dfrac{0.4(-0.6)(-1.6)}{6}(29)=+1.856$
- $\dfrac{0.4(-0.6)(-1.6)(-2.6)}{24}(-37)=+1.5392$
- $\dfrac{0.4(-0.6)(-1.6)(-2.6)(-3.6)}{120}(45)=+1.34784$

$$y(22)=354-8.8+2.28+1.856+1.5392+1.34784=\boxed{352.22304}$$

A Lagrange interpolation check on the same six points gives the identical value $352.22304$. """,
    "self_check": "Forward differences verified against table; u=0.4; Newton forward and Lagrange both give 352.22304."
  },
  {
    "question_id": 25288,
    "answer_md": r"""## 20 a) R program for linear regression on the given data (AIT362, paper 1576 p3, 7 marks)

Printed data:

| $x$ | 12 | 19 | 23 | 30 | 38 | 45 | 50 | 60 | 72 |
|---|---|---|---|---|---|---|---|---|---|
| $y$ | 280 | 340 | 400 | 420 | 380 | 460 | 500 | 530 | 600 |

### R program

```r
x <- c(12, 19, 23, 30, 38, 45, 50, 60, 72)
y <- c(280, 340, 400, 420, 380, 460, 500, 530, 600)

fit <- lm(y ~ x)                 # fit y = a + b*x by least squares
print(fit)
summary(fit)                     # coefficients, R-squared, t-tests, residual error

coef(fit)                        # intercept and slope
cor(x, y)                        # correlation coefficient

plot(x, y, pch = 19, col = "blue", main = "Linear Regression",
     xlab = "x", ylab = "y")
abline(fit, col = "red", lwd = 2) # regression line
grid()

pred <- predict(fit, newdata = data.frame(x = c(25, 55)))
print(pred)
```

### Expected numerical output and interpretation

The least-squares normal equations give

$$b=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}=\frac{15138.889}{3153.556}\approx 4.8006,\qquad a=\bar y-b\bar x\approx 248.2887$$

so the fitted line is $\hat y = 248.2887 + 4.8006\,x$.

- Correlation $r = 0.9614$ and $R^2 = 0.9244$: about 92.4% of the variation in $y$ is explained by $x$ (strong positive linear relationship).
- Residual standard error on $9-2=7$ d.f. is about 25.1; $SE(b)=0.519$, $t=9.25$, so the slope is highly significant ($p<0.001$).
- Fitted values: $\hat y(12)\approx 305.9$, $\hat y(72)\approx 593.9$.

`summary(fit)` also reports the ANOVA F-test, residuals and significance codes, and `abline(fit)` overlays the fitted line on the scatter plot. """,
    "self_check": "Exact data taken from printed p3 table; slope 4.8006, intercept 248.2887, r=0.9614, R2=0.9244; balanced single code fence."
  }
]

out = Path("data/generated-answers/batches/batch-9116.json")
out.write_text(json.dumps({"batch": 9116, "generated_by": "SubQ Savant 1.4 (OpenCode)", "answers": answers}, indent=2, ensure_ascii=False))
print("wrote", out, len(answers))
