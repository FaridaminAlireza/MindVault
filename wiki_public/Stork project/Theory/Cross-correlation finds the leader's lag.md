---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/12a_proofs_social_interaction.md
part_of: "[[Theory 12a - Proofs for note 12]]"
tags: [stork-project/theory, level/2-core]
---
# Cross-correlation finds the leader's lag

From [[Theory 12a - Proofs for note 12]] (section: 3. Cross-correlation finds the leader's lag)

**Set-up.** $\hat{\mathbf v}_a(t)$ = unit heading vector of bird a at step $t$. Bird b copies a with
lag $\tau_0$ steps: $\hat{\mathbf v}_b(t) = \hat{\mathbf v}_a(t - \tau_0)$. The directional cross-correlation ([[Theory 03a - Proofs for note 3|3a Section 9]])
is the time average
$$C_{ab}(\tau) = \big\langle\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_b(t + \tau)\big\rangle_t = \big\langle\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_a(t + \tau - \tau_0)\big\rangle_t$$
(substituting $\hat{\mathbf v}_b(t + \tau) = \hat{\mathbf v}_a(t + \tau - \tau_0)$).

**Noise-free case.**
1. Each dot product of unit vectors is $\le 1$ (Cauchy–Schwarz), so the average
   $C_{ab}(\tau) \le 1$ for every $\tau$.
2. At $\tau = \tau_0$: $\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_a(t) = 1$ for every $t$, so $C_{ab}(\tau_0) = 1$, the maximum. ∎

**Unique peak for a CRW leader.**
1. If a's headings follow a CRW ([[Theory 08a - Proofs for note 8|8a Section 5]]), then for lag $k$:
   $\mathbb E[\hat{\mathbf v}_a(t)\cdot\hat{\mathbf v}_a(t + k)] = \mathbb E[\cos(\beta_a(t + k) - \beta_a(t))] = c^{\lvert k\rvert}$ with $0 \le c < 1$
   ([[Theory 05a - Proofs for note 5|5a Section 5.2]], Steps 1–4).
2. With $k = \tau - \tau_0$: $\mathbb E\,C_{ab}(\tau) = c^{\lvert\tau - \tau_0\rvert}$, which is 1 at $\tau = \tau_0$ and strictly
   decreasing in $\lvert\tau - \tau_0\rvert$ (each extra step multiplies by $c < 1$).
3. If b copies a's heading with independent, zero-mean, symmetric errors $\eta$,
   each dot product gains a factor $\cos\eta$; by independence the expectation
   becomes $c_\eta\,c^{\lvert\tau - \tau_0\rvert}$ with $c_\eta = \mathbb E[\cos\eta]$: every value is scaled by the same
   factor, so the peak stays at $\tau_0$. ∎

**Check** (simulation, 200,000 steps): leader CRW with κ = 1.07 ($c = 0.47$),
follower lag 3 steps with von Mises(κ = 2) copying noise ($c_\eta = 0.698$). Measured
$C_{ab}(\tau)$ for $\tau = 0..6$: 0.071, 0.153, 0.329, **0.698**, 0.329, 0.155, 0.073. Peak at
$\tau = 3$ with value $c_\eta$, and each step away multiplies by ≈ 0.47 ($0.329/0.698 = 0.47$) ✓.
**Sign:** a peak at $\tau_0 > 0$ means b points where a pointed $\tau_0$ steps earlier ⇒
**a leads**. **Resolution:** $\tau$ is a whole number of sampling intervals, so
5-min data can't resolve leads of seconds.

## Topics

[[Cross-correlation]] · [[Dot product]]
