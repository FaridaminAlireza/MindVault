---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
part_of: "[[Theory 04a - Proofs for note 4]]"
tags: [stork-project/theory, level/3-advanced]
---
# Noise reduction of smoothing filters (proof)

From [[Theory 04a - Proofs for note 4]] (section: 5. Noise reduction: $\sum h^2$)

By [[Theory 03a - Proofs for note 3|3a Section 6]], white noise of variance $\sigma^2$ comes out with variance
$\sigma^2\sum_m h[m]^2$.
- MA, $2k+1$ points: $\sum h^2 = (2k+1)\cdot\frac{1}{(2k+1)^2} = \frac{1}{2k+1}$; for 5 points **0.2**.
- SG: $\sum h^2 = \frac{(-3)^2 + 12^2 + 17^2 + 12^2 + (-3)^2}{35^2} = \frac{9 + 144 + 289 + 144 + 9}{1225} = \frac{595}{1225} = 0.486$.

**Neat identity:** for SG, $\sum_m h[m]^2 = h[0]$ ($\frac{17}{35} = 0.486$ ✓).
*Proof.*
1. All 5 fitted values are $\hat{\mathbf x} = A\mathbf c = A(A^\top A)^{-1}A^\top\mathbf x = P\mathbf x$, with the **hat
   matrix** $P = A(A^\top A)^{-1}A^\top$ (5×5). The SG output is the centre fitted value,
   so $h$ is the centre row of $P$: $h[m] = P_{0m}$ (rows and columns indexed by
   $m = -2..2$).
2. $P$ is symmetric: $P^\top = A\big((A^\top A)^{-1}\big)^\top A^\top = A(A^\top A)^{-1}A^\top = P$ (the inverse of
   a symmetric matrix is symmetric).
3. $P$ is idempotent ("projecting twice = projecting once"):
   $P^2 = A(A^\top A)^{-1}\underbrace{A^\top A(A^\top A)^{-1}}_{= I}A^\top = A(A^\top A)^{-1}A^\top = P$.
4. Compare the centre diagonal entries of $P$ and $P^2$:
   $h[0] = P_{00} = (P^2)_{00} = \sum_m P_{0m}P_{m0} = \sum_m P_{0m}P_{0m} = \sum_m h[m]^2$
   (Step 2 used for $P_{m0} = P_{0m}$). ∎

**Trade-off proved.** The MA removes more noise (variance × 0.2 vs × 0.49) but
biases curves (Section 2); SG removes less noise but has no curvature bias
(Section 4). Neither removes noise without also damping real fast changes
([[Theory 04 - Smoothing filters|note 4]] Section 4).

## Topics

[[Variance and standard deviation (topic)]]
