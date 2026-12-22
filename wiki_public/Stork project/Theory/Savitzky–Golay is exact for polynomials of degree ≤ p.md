---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/4a_proofs_smoothing.md
part_of: "[[Theory 04a - Proofs for note 4]]"
tags: [stork-project/theory, level/3-advanced]
---
# Savitzky–Golay is exact for polynomials of degree ≤ p

From [[Theory 04a - Proofs for note 4]] (section: 4. SG is exact for polynomials of degree ≤ p)

**Claim.** If the 5 values lie exactly on a polynomial of degree ≤ 2, SG
returns the true centre value.
**Proof.**
1. Suppose $x_m = q_0 + q_1m + q_2m^2$ exactly. Then $\mathbf x = A\mathbf q$ with $\mathbf q = (q_0, q_1, q_2)$.
2. The least-squares error $E(\mathbf c) = \lVert A\mathbf c - \mathbf x\rVert^2 \ge 0$ for every $\mathbf c$, and
   $E(\mathbf q) = \lVert A\mathbf q - A\mathbf q\rVert^2 = 0$. So $\mathbf q$ is a minimiser.
3. The minimiser is unique, because $A^\top A$ is invertible (its determinant is
   $5(10\cdot34 - 0) - 0 + 10(0 - 10\cdot10) = 1700 - 1000 = 700 \ne 0$). So $\mathbf c = \mathbf q$.
4. The output $c_0 = q_0$ = the true value at $m = 0$. ∎

**Check** on the parabola of Section 2 ($x = [2, 0.5, 0, 0.5, 2]$, true centre
value 0): $\frac{-3(2) + 12(0.5) + 17(0) + 12(0.5) - 3(2)}{35} = \frac{-6 + 6 + 0 + 6 - 6}{35} = 0$ ✓, while
the MA gave 1. Constants and straight lines also pass unchanged.
