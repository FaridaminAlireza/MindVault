---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/12a_proofs_social_interaction.md
part_of: "[[Theory 12a - Proofs for note 12]]"
tags: [stork-project/theory, level/2-core]
---
# Why the contact distance must exceed ~20 m

From [[Theory 12a - Proofs for note 12]] (section: 2. Why the contact distance must exceed ~20 m)

**Claim.** Two birds at the **same** true spot appear up to about $3.03\,\sigma_{\text{fix}}\sqrt2$
apart in 99 % of fixes.
**Proof.**
1. Each fix has error $\boldsymbol\varepsilon \sim \mathcal N(\mathbf 0, \sigma_{\text{fix}}^2I_2)$ ([[Theory 01a - Proofs for note 1|1a Section 0]]). The measured distance is
   $D = \lVert\boldsymbol\varepsilon_a - \boldsymbol\varepsilon_b\rVert$, the length of a difference of two independent errors.
2. Exactly as in [[Theory 01a - Proofs for note 1|1a Section 5.4]] (Steps 1–6), $D$ is Rayleigh with scale $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$, so
   $P(D > a) = e^{-a^2/(2\sigma_{\text{step}}^2)}$.
3. The 99th percentile $q$ solves $P(D > q) = 0.01$: $e^{-q^2/(2\sigma_{\text{step}}^2)} = 0.01$ ⇒
   $-\frac{q^2}{2\sigma_{\text{step}}^2} = \ln0.01 = -\ln100$ ⇒ $q^2 = 2\sigma_{\text{step}}^2\ln100$ ⇒ $q = \sigma_{\text{step}}\sqrt{2\ln100} = 3.035\,\sigma_{\text{step}}$. ∎

**Numbers:**

| $\sigma_{\text{fix}}$ (per axis) | $\sigma_{\text{step}} = \sigma_{\text{fix}}\sqrt2$ | 95th percentile ($2.448\,\sigma_{\text{step}}$) | 99th percentile ($3.035\,\sigma_{\text{step}}$) |
|---|---|---|---|
| 2 m | 2.83 m | 6.9 m | 8.6 m |
| 5 m | 7.07 m | 17.3 m | 21.5 m |

So with $\sigma_{\text{fix}}$ up to 5 m, distances below ~20 m can't separate "together" from
"a few metres apart".
