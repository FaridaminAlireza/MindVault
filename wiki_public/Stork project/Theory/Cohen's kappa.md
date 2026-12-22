---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7a_proofs_statistics.md
part_of: "[[Theory 07a - Proofs for note 7]]"
tags: [stork-project/theory, level/2-core]
---
# Cohen's kappa

From [[Theory 07a - Proofs for note 7]] (section: 9. Cohen's kappa)

**Claim.** $\kappa = \frac{p_o - p_e}{1 - p_e}$ is 0 for chance agreement and 1 for perfect agreement.
1. Observed agreement $p_o$ = fraction of items given the same label by both
   labellings.
2. If the two labellings were independent with label shares $p^A_c$ and $p^B_c$,
   then $P(\text{both say } c) = p^A_cp^B_c$, and the chance agreement is $p_e = \sum_cp^A_cp^B_c$.
3. Rescale: $p_o = p_e$ gives $\kappa = 0$; $p_o = 1$ gives $\kappa = \frac{1 - p_e}{1 - p_e} = 1$. ∎

**Check:** 100 items, two classes, both labellings 50/50, agreeing on 80:
$p_o = 0.8$, $p_e = 0.5\cdot0.5 + 0.5\cdot0.5 = 0.5$, $\kappa = \frac{0.8 - 0.5}{1 - 0.5} = 0.6$.
