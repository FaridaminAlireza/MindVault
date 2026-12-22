---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
part_of: "[[Theory 04a - Proofs for note 4]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 4a

From [[Theory 04a - Proofs for note 4]] (section: 0. Prerequisites (review))

- **Kernels used here** (centred, $m$ = offset from the centre sample):
  - $(2k+1)$-point moving average (MA): $h[m] = \frac{1}{2k+1}$ for $m = -k, \dots, k$.
    For $k = 2$: $h = (\frac15, \frac15, \frac15, \frac15, \frac15)$.
  - 5-point Savitzky–Golay (SG), quadratic: $h = \frac{1}{35}(-3, 12, 17, 12, -3)$ for
    $m = -2, -1, 0, 1, 2$ (derived in Section 3).
- **Geometric series:** for $r \ne 1$, $\sum_{i=0}^{M-1}r^i = 1 + r + \dots + r^{M-1} = \frac{1 - r^M}{1 - r}$.
  *Why:* call the sum $G$; then $rG = r + \dots + r^M$, so $G - rG = 1 - r^M$, and
  $G = \frac{1 - r^M}{1 - r}$.
- **Euler** ([[Theory 01a - Proofs for note 1|1a Section 0]]): $e^{jx} - e^{-jx} = 2j\sin x$.
- **Sums of powers** over $m = -2, \dots, 2$: $\sum 1 = 5$, $\sum m = 0$, $\sum m^2 = 4 + 1 + 0 + 1 + 4 = 10$,
  $\sum m^3 = 0$, $\sum m^4 = 16 + 1 + 0 + 1 + 16 = 34$. Odd powers sum to 0 because
  the terms for $m$ and $-m$ cancel.
- **Least squares:** to choose $\mathbf c$ so that $A\mathbf c$ is as close as possible to
  $\mathbf x$, minimise $E(\mathbf c) = \lVert A\mathbf c - \mathbf x\rVert^2$. Its gradient is
  $\nabla E = 2A^\top(A\mathbf c - \mathbf x)$; setting it to 0 gives the **normal equations**
  $A^\top A\,\mathbf c = A^\top\mathbf x$, so $\mathbf c = (A^\top A)^{-1}A^\top\mathbf x$ (if the columns of $A$
  are linearly independent, $A^\top A$ is invertible).
- **2×2 inverse:** $\begin{pmatrix}a&b\\c&d\end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$ (check by
  multiplying: the product is the identity).
