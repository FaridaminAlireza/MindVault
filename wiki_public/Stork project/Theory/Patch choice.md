---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/11a_proofs_interaction_model.md
part_of: "[[Theory 11a - Proofs for note 11]]"
tags: [stork-project/theory, level/2-core]
---
# Patch choice

From [[Theory 11a - Proofs for note 11]] (section: 3. Patch choice)

**Claims and proofs.**
1. **Valid probabilities:** each $w_p > 0$ when $R_p > 0$ (a product of positive
   factors), so each $P(p) = w_p/\sum_lw_l$ is between 0 and 1, and
   $\sum_pP(p) = \sum_pw_p/\sum_lw_l = 1$.
2. **Log-odds are additive.** $\frac{P(p)}{P(l)} = \frac{w_p}{w_l}$ (the denominators cancel). Take logs
   and use $\log(xyz) = \log x + \log y + \log z$:
   $$\log\frac{P(p)}{P(l)} = \log w_p - \log w_l = \beta\log\frac{R_p}{R_l} + \log\frac{1 + \alpha n_p}{1 + \alpha n_l} - \frac{d_p - d_l}{\lambda_{\text{decay}}},$$
   since $\log w_p = \beta\log R_p + \log(1 + \alpha n_p) - d_p/\lambda_{\text{decay}}$. ∎ Each effect adds its own term.
3. **α = 0** gives $1 + \alpha n = 1$ for every patch: the social term drops out and
   choice ignores occupancy.
4. **Positive feedback:** $\frac{\partial\log w_p}{\partial n_p} = \frac{\alpha}{1 + \alpha n_p} > 0$ for $\alpha > 0$: each arriving stork
   raises the patch's attractiveness. **Negative feedback** comes from Section 1:
   more storks lower $R^*$, which lowers $R_p^\beta$. Group size is set by the balance.

**Example** ($\beta = 1$, $\alpha = 0.5$, $\lambda_{\text{decay}} = 3$ km): patch 1 has $R = 0.8$, 2 storks,
2 km away; patch 2 has $R = 0.4$, no storks, 1 km away.
$w_1 = 0.8\times(1 + 0.5\times2)\times e^{-2/3} = 0.8\times2\times0.513 = 0.821$;
$w_2 = 0.4\times1\times e^{-1/3} = 0.4\times0.717 = 0.287$.
$P(1) = \frac{0.821}{0.821 + 0.287} = 0.741$. Log-odds by Claim 2:
$\log2 + \log2 - \frac{2 - 1}{3} = 0.693 + 0.693 - 0.333 = 1.053$, and $e^{1.053} = 2.87 = w_1/w_2$ ✓.
