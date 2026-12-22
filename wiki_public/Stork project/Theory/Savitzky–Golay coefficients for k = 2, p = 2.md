---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
part_of: "[[Theory 04a - Proofs for note 4]]"
tags: [stork-project/theory, level/3-advanced]
---
# Savitzky–Golay coefficients for k = 2, p = 2

From [[Theory 04a - Proofs for note 4]] (section: 3. Savitzky–Golay coefficients for $k = 2$, $p = 2$)

**Idea.** Around each sample, fit a parabola $c_0 + c_1m + c_2m^2$ to the 5 values
$x_m = x[n+m]$, $m = -2..2$, by least squares, and output the fitted value at the
centre, $m = 0$, which is $c_0$.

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

So $c_0 = \frac{1}{35}(-3x_{-2} + 12x_{-1} + 17x_0 + 12x_1 - 3x_2)$, i.e. $h = \frac{1}{35}(-3, 12, 17, 12, -3)$. ∎
Check: weights sum to $\frac{-3+12+17+12-3}{35} = 1$ (DC gain 1, [[Theory 03a - Proofs for note 3|3a Section 5]]) ✓.

**Bonus (used in the 1 Hz plan): the SG derivative.** From row 2,
$c_1 = \frac{\sum m\,x_m}{10}$: weights $\frac{1}{10}(-2, -1, 0, 1, 2)$. $c_1$ is the slope of the
fitted parabola at the centre (derivative of $c_0 + c_1m + c_2m^2$ at $m = 0$), per sample.
Check on a straight line $x_m = 3m$: $c_1 = \frac{-2(-6) - 1(-3) + 0 + 1(3) + 2(6)}{10} = \frac{12 + 3 + 3 + 12}{10} = 3$ ✓.

## Topics

[[Derivative]]
