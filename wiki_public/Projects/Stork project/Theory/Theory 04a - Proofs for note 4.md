---
type: theory
subject: Stork project theory
---
# Theory 04a - Proofs for note 4

Project: [[White stork GPS project]] · Main note: [[Theory 04 - Smoothing filters]]

**4a · Proofs for note 4 (moving average and Savitzky–Golay)**

Uses 3a (DC gain Section 5, noise variance Section 6, zero phase Section 8). Every proof writes out each step, followed by a numeric check.

---

## 0. Prerequisites (review)

- **Kernels used here** (centred, $m$ = offset from the centre sample):
  - $(2k+1)$-point moving average (MA): $h[m] = \frac{1}{2k+1}$ for $m = -k, \dots, k$. For $k = 2$: $h = (\frac15, \frac15, \frac15, \frac15, \frac15)$.
  - 5-point Savitzky–Golay (SG), quadratic: $h = \frac{1}{35}(-3, 12, 17, 12, -3)$ for $m = -2, -1, 0, 1, 2$ (derived in Section 3).
- **Geometric series:** for $r \ne 1$, $\sum_{i=0}^{M-1}r^i = 1 + r + \dots + r^{M-1} = \frac{1 - r^M}{1 - r}$. *Why:* call the sum $G$; then $rG = r + \dots + r^M$, so $G - rG = 1 - r^M$, and $G = \frac{1 - r^M}{1 - r}$.
- **Euler** (1a Section 0): $e^{jx} - e^{-jx} = 2j\sin x$.
- **Sums of powers** over $m = -2, \dots, 2$: $\sum 1 = 5$, $\sum m = 0$, $\sum m^2 = 4 + 1 + 0 + 1 + 4 = 10$, $\sum m^3 = 0$, $\sum m^4 = 16 + 1 + 0 + 1 + 16 = 34$. Odd powers sum to 0 because the terms for $m$ and $-m$ cancel.
- **Least squares:** to choose $\mathbf c$ so that $A\mathbf c$ is as close as possible to $\mathbf x$, minimise $E(\mathbf c) = \lVert A\mathbf c - \mathbf x\rVert^2$. Its gradient is $\nabla E = 2A^\top(A\mathbf c - \mathbf x)$; setting it to 0 gives the **normal equations** $A^\top A\,\mathbf c = A^\top\mathbf x$, so $\mathbf c = (A^\top A)^{-1}A^\top\mathbf x$ (if the columns of $A$ are linearly independent, $A^\top A$ is invertible).
- **2×2 inverse:** $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ (check by multiplying: the product is the identity).

---

## 1. Moving-average frequency response (Dirichlet kernel)

![[ma_vs_sg_response.png]]

*Figure: Frequency responses of the 5-point moving average (zero at ω = 2π/5, a 25-min period, with side lobes) and the 5-point Savitzky–Golay filter h = (−3, 12, 17, 12, −3)/35, which passes a wider band.*

**Claim.**

$$H(e^{j\omega}) = \frac{1}{2k+1}\sum_{m=-k}^{k}e^{-j\omega m} = \frac{1}{2k+1}\,\frac{\sin\big((2k+1)\omega/2\big)}{\sin(\omega/2)}.$$

**Proof.** Write $M = 2k+1$ (number of points).

1. Shift the index so it starts at 0: put $r = m + k$, so $m = r - k$ and $r$ runs $0, \dots, 2k$:

   $$\sum_{m=-k}^{k}e^{-j\omega m} = \sum_{r=0}^{2k}e^{-j\omega(r-k)} = e^{j\omega k}\sum_{r=0}^{M-1}\big(e^{-j\omega}\big)^r.$$

2. Geometric series with ratio $e^{-j\omega}$ ($\ne 1$ for $\omega \ne 0$):

   $$= e^{j\omega k}\,\frac{1 - e^{-j\omega M}}{1 - e^{-j\omega}}.$$

3. Numerator: take out $e^{-j\omega M/2}$: $1 - e^{-j\omega M} = e^{-j\omega M/2}\big(e^{j\omega M/2} - e^{-j\omega M/2}\big) = e^{-j\omega M/2}\cdot 2j\sin(\omega M/2)$.
4. Denominator: take out $e^{-j\omega/2}$: $1 - e^{-j\omega} = e^{-j\omega/2}\big(e^{j\omega/2} - e^{-j\omega/2}\big) = e^{-j\omega/2}\cdot 2j\sin(\omega/2)$.
5. Put Steps 3 and 4 into Step 2; the $2j$ cancels:

   $$e^{j\omega k}\cdot\frac{e^{-j\omega M/2}}{e^{-j\omega/2}}\cdot\frac{\sin(\omega M/2)}{\sin(\omega/2)}.$$

6. Collect the exponents: $j\omega k - j\omega M/2 + j\omega/2 = j\omega\big(k - \frac{2k+1}{2} + \frac12\big) = j\omega\cdot0 = 0$. So all exponentials cancel ($e^0 = 1$) and $\sum_m e^{-j\omega m} = \frac{\sin(M\omega/2)}{\sin(\omega/2)}$. Multiply by $\frac{1}{M}$. ∎

The result is real, as 3a Section 8 predicts for a symmetric kernel.

**Checks.**

- $\omega \to 0$: $\sin(M\omega/2)/\sin(\omega/2) \to (M\omega/2)/(\omega/2) = M$ (small-angle $\sin x \approx x$, 1a Section 0), so $H \to 1$: DC gain 1 ✓.
- **First zero:** the numerator is 0 when $M\omega/2 = \pi$, i.e. $\omega = \frac{2\pi}{M}$: a sinusoid with a period of exactly $M$ samples. For $k = 2$ ($M = 5$) and 5-min samples: a **25-min** cycle is removed completely (a full period sums to 0).
- **Side lobes:** between zeros $\lvert H\rvert$ rises again (and $H$ is negative there: a sign flip), so the MA is not a clean low-pass filter.

---

## 2. Moving-average bias on a parabola

**Claim.** A 5-point MA applied to $x[n] = a n^2$ gives $a n^2 + 2a$: it adds a constant bias $2a$ to a parabola. **Proof.**

1. Output: $y[n] = \frac15\sum_{m=-2}^{2}x[n+m] = \frac15\sum_{m=-2}^{2}a(n+m)^2$.
2. Expand the square: $(n+m)^2 = n^2 + 2nm + m^2$.
3. Split the sum into three sums (constants out):

   $$y[n] = \frac{a}{5}\Big(n^2\sum_m 1 + 2n\sum_m m + \sum_m m^2\Big).$$

4. Use the sums from Section 0: $\sum 1 = 5$, $\sum m = 0$, $\sum m^2 = 10$:

   $$y[n] = \frac{a}{5}\big(5n^2 + 0 + 10\big) = a n^2 + 2a. \qquad\blacksquare$$

**Check:** at $n = 0$ with $a = 0.5$: data $x = [2, 0.5, 0, 0.5, 2]$ for $m = -2..2$. MA $= \frac{2 + 0.5 + 0 + 0.5 + 2}{5} = 1$, true value 0: bias **+1** $= 2a$, as measured on Day 4 ✓. **General $k$:** $\sum_{m=-k}^{k}m^2 = 2\cdot\frac{k(k+1)(2k+1)}{6} = \frac{k(k+1)(2k+1)}{3}$, so the bias is $\frac{a}{2k+1}\cdot\frac{k(k+1)(2k+1)}{3} = a\,\frac{k(k+1)}{3}$ (grows with the window).

---

## 3. Savitzky–Golay coefficients for $k = 2$, $p = 2$

**Idea.** Around each sample, fit a parabola $c_0 + c_1m + c_2m^2$ to the 5 values $x_m = x[n+m]$, $m = -2..2$, by least squares, and output the fitted value at the centre, $m = 0$, which is $c_0$.

**Step 1: the design matrix.** One row $(1, m, m^2)$ per sample:

$$
A = \begin{pmatrix}1&-2&4\\ 1&-1&1\\ 1&0&0\\ 1&1&1\\ 1&2&4\end{pmatrix},\qquad
\mathbf c = \begin{pmatrix}c_0\\c_1\\c_2\end{pmatrix},\qquad
\mathbf x = \begin{pmatrix}x_{-2}\\x_{-1}\\x_0\\x_1\\x_2\end{pmatrix}.
$$

**Step 2: $A^\top A$.** Entry $(i, j)$ = sum over rows of (column $i$) × (column $j$):

$$
A^\top A = \begin{pmatrix}\sum1 & \sum m & \sum m^2\\ \sum m & \sum m^2 & \sum m^3\\ \sum m^2 & \sum m^3 & \sum m^4\end{pmatrix}
= \begin{pmatrix}5 & 0 & 10\\ 0 & 10 & 0\\ 10 & 0 & 34\end{pmatrix}.
$$

**Step 3: $A^\top\mathbf x$.**

$$
A^\top\mathbf x = \begin{pmatrix}\sum_m x_m\\ \sum_m m\,x_m\\ \sum_m m^2x_m\end{pmatrix}.
$$

**Step 4: normal equations**, row by row:

- row 1: $5c_0 + 0\cdot c_1 + 10c_2 = \sum x_m$,
- row 2: $0\cdot c_0 + 10c_1 + 0\cdot c_2 = \sum m\,x_m$,
- row 3: $10c_0 + 0\cdot c_1 + 34c_2 = \sum m^2x_m$.

Row 2 involves only $c_1$; rows 1 and 3 involve only $c_0, c_2$:

$$
\begin{pmatrix}5&10\\10&34\end{pmatrix}\begin{pmatrix}c_0\\c_2\end{pmatrix} = \begin{pmatrix}\sum x_m\\ \sum m^2x_m\end{pmatrix}.
$$

**Step 5: invert the 2×2 matrix.** Determinant $= 5\cdot34 - 10\cdot10 = 170 - 100 = 70$:

$$
\begin{pmatrix}5&10\\10&34\end{pmatrix}^{-1} = \frac{1}{70}\begin{pmatrix}34&-10\\-10&5\end{pmatrix}.
$$

**Step 6: $c_0$** = first row of the inverse times the right-hand side:

$$
c_0 = \frac{1}{70}\Big(34\sum_m x_m - 10\sum_m m^2x_m\Big) = \sum_m\frac{34 - 10m^2}{70}\,x_m .
$$

**Step 7: the weights**, one per $m$:

- $m = 0$: $\frac{34 - 0}{70} = \frac{34}{70} = \frac{17}{35}$;
- $m = \pm1$: $\frac{34 - 10}{70} = \frac{24}{70} = \frac{12}{35}$;
- $m = \pm2$: $\frac{34 - 40}{70} = \frac{-6}{70} = -\frac{3}{35}$.

So $c_0 = \frac{1}{35}(-3x_{-2} + 12x_{-1} + 17x_0 + 12x_1 - 3x_2)$, i.e. $h = \frac{1}{35}(-3, 12, 17, 12, -3)$. ∎ Check: weights sum to $\frac{-3+12+17+12-3}{35} = 1$ (DC gain 1, 3a Section 5) ✓.

**Bonus (used in the 1 Hz plan): the SG derivative.** From row 2, $c_1 = \frac{\sum m\,x_m}{10}$: weights $\frac{1}{10}(-2, -1, 0, 1, 2)$. $c_1$ is the slope of the fitted parabola at the centre (derivative of $c_0 + c_1m + c_2m^2$ at $m = 0$), per sample. Check on a straight line $x_m = 3m$: $c_1 = \frac{-2(-6) - 1(-3) + 0 + 1(3) + 2(6)}{10} = \frac{12 + 3 + 3 + 12}{10} = 3$ ✓.

---

## 4. SG is exact for polynomials of degree ≤ p

**Claim.** If the 5 values lie exactly on a polynomial of degree ≤ 2, SG returns the true centre value. **Proof.**

1. Suppose $x_m = q_0 + q_1m + q_2m^2$ exactly. Then $\mathbf x = A\mathbf q$ with $\mathbf q = (q_0, q_1, q_2)$.
2. The least-squares error $E(\mathbf c) = \lVert A\mathbf c - \mathbf x\rVert^2 \ge 0$ for every $\mathbf c$, and $E(\mathbf q) = \lVert A\mathbf q - A\mathbf q\rVert^2 = 0$. So $\mathbf q$ is a minimiser.
3. The minimiser is unique, because $A^\top A$ is invertible (its determinant is $5(10\cdot34 - 0) - 0 + 10(0 - 10\cdot10) = 1700 - 1000 = 700 \ne 0$). So $\mathbf c = \mathbf q$.
4. The output $c_0 = q_0$ = the true value at $m = 0$. ∎

**Check** on the parabola of Section 2 ($x = [2, 0.5, 0, 0.5, 2]$, true centre value 0): $\frac{-3(2) + 12(0.5) + 17(0) + 12(0.5) - 3(2)}{35} = \frac{-6 + 6 + 0 + 6 - 6}{35} = 0$ ✓, while the MA gave 1. Constants and straight lines also pass unchanged.

---

## 5. Noise reduction: $\sum h^2$

By 3a Section 6, white noise of variance $\sigma^2$ comes out with variance $\sigma^2\sum_m h[m]^2$.

- MA, $2k+1$ points: $\sum h^2 = (2k+1)\cdot\frac{1}{(2k+1)^2} = \frac{1}{2k+1}$; for 5 points **0.2**.
- SG: $\sum h^2 = \frac{(-3)^2 + 12^2 + 17^2 + 12^2 + (-3)^2}{35^2} = \frac{9 + 144 + 289 + 144 + 9}{1225} = \frac{595}{1225} = 0.486$.

**Neat identity:** for SG, $\sum_m h[m]^2 = h[0]$ ($\frac{17}{35} = 0.486$ ✓). *Proof.*

1. All 5 fitted values are $\hat{\mathbf x} = A\mathbf c = A(A^\top A)^{-1}A^\top\mathbf x = P\mathbf x$, with the **hat matrix** $P = A(A^\top A)^{-1}A^\top$ (5×5). The SG output is the centre fitted value, so $h$ is the centre row of $P$: $h[m] = P_{0m}$ (rows and columns indexed by $m = -2..2$).
2. $P$ is symmetric: $P^\top = A\big((A^\top A)^{-1}\big)^\top A^\top = A(A^\top A)^{-1}A^\top = P$ (the inverse of a symmetric matrix is symmetric).
3. $P$ is idempotent ("projecting twice = projecting once"): $P^2 = A(A^\top A)^{-1}\underbrace{A^\top A(A^\top A)^{-1}}_{= I}A^\top = A(A^\top A)^{-1}A^\top = P$.
4. Compare the centre diagonal entries of $P$ and $P^2$: $h[0] = P_{00} = (P^2)_{00} = \sum_m P_{0m}P_{m0} = \sum_m P_{0m}P_{0m} = \sum_m h[m]^2$ (Step 2 used for $P_{m0} = P_{0m}$). ∎

**Trade-off proved.** The MA removes more noise (variance × 0.2 vs × 0.49) but biases curves (Section 2); SG removes less noise but has no curvature bias (Section 4). Neither removes noise without also damping real fast changes (note 4 Section 4).

---

## Exercises

1. Compute $H(e^{j\omega})$ for the SG kernel using 3a Section 8, $H = \frac{17}{35} + 2\big(\frac{12}{35}\cos\omega - \frac{3}{35}\cos2\omega\big)$, and plot it against the MA's.
2. Derive SG coefficients for $k = 3$, $p = 2$ (7 points): $\sum m^2 = 28$, $\sum m^4 = 196$.
