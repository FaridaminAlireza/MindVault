---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/2-core]
---
# F1 is a harmonic mean, so it punishes the weaker of P and R

From [[Theory 09a - Proofs for note 9]] (section: 1. F1 is a harmonic mean, so it punishes the weaker of P and R)

**Claim.** $F1$ is the harmonic mean of $P$ and $R$, so $F1 \le \frac{P+R}{2}$ and $F1 \le 2\min(P, R)$.
**Proof.**
1. Harmonic mean: $\Big(\frac{\frac1P + \frac1R}{2}\Big)^{-1} = \frac{2}{\frac{R + P}{PR}} = \frac{2PR}{P + R} = F1$.
2. Harmonic ≤ arithmetic (Section 0): $F1 \le \frac{P+R}{2}$.
3. Since $P + R \ge \max(P, R)$, making the denominator smaller makes the fraction
   larger: $\frac{2PR}{P + R} \le \frac{2PR}{\max(P, R)} = 2\min(P, R)$ (because $PR = \max\cdot\min$). ∎

**Check:** $P = 0.9$, $R = 0.1$: arithmetic mean 0.5, but $F1 = \frac{2(0.09)}{1.0} = 0.18 \le 2(0.1) = 0.2$.
So if recall → 0, F1 → 0 regardless of precision.

## Topics

[[Fourier series]]
