---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/1-foundation]
---
# Chance levels - why accuracy misleads

From [[Theory 09a - Proofs for note 9]] (section: 2. Chance levels: why accuracy misleads)

**Random guessing.** The classifier labels each item $c$ with probability $q_c$,
ignoring the item; the true class shares are $p_c$.
1. $P(\text{true } c \text{ and labelled } c) = p_cq_c$ (independence).
2. Precision: $P_c = \frac{P(\text{true } c\text{ and labelled } c)}{P(\text{labelled } c)} = \frac{p_cq_c}{q_c} = p_c$.
3. Recall: $R_c = \frac{P(\text{true } c\text{ and labelled } c)}{P(\text{true } c)} = \frac{p_cq_c}{p_c} = q_c$.
4. So $F1_c = \frac{2p_cq_c}{p_c + q_c}$. With balanced classes and uniform guessing
   ($p_c = q_c = \frac13$): $F1_c = \frac{2/9}{2/3} = \frac13$, macro-F1 $= \frac13$. ∎

**This project's shares** (0.56 / 0.34 / 0.10) with uniform guessing ($q_c = \frac13$):
$F1_R = \frac{2(0.56)(0.333)}{0.893} = 0.418$, $F1_F = \frac{2(0.34)(0.333)}{0.673} = 0.337$,
$F1_T = \frac{2(0.10)(0.333)}{0.433} = 0.154$; macro-F1 $= \frac{0.418 + 0.337 + 0.154}{3} = 0.303$ ≈ **0.30**.

**Majority-class predictor.** Always predict resting:
1. Accuracy = share of resting = 0.56.
2. Resting: $P_R = 0.56$ (everything is labelled R, 56 % correctly), $R_R = 1$:
   $F1_R = \frac{2(0.56)(1)}{1.56} = 0.718$.
3. Foraging and travelling: never predicted, so recall 0 and $F1 = 0$.
4. Macro-F1 $= \frac{0.718 + 0 + 0}{3} = 0.239$ ≈ **0.24**: **below** the chance level 0.30,
   exposing a useless classifier that accuracy (0.56) would hide. ∎

## Topics

[[Behaviour classification]]
