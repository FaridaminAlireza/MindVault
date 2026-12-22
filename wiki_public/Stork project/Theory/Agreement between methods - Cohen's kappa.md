---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/7_statistical_classification.md
part_of: "[[Theory 07 - Statistical classification]]"
tags: [stork-project/theory, level/2-core]
---
# Agreement between methods - Cohen's kappa

From [[Theory 07 - Statistical classification]] (section: 5. Agreement between methods: Cohen's kappa)

Raw agreement $p_o$ can be high by chance when one class dominates (resting
is ~60 %). Kappa corrects for chance agreement $p_e$:
$$
\kappa = \frac{p_o - p_e}{1 - p_e}, \qquad
p_e = \sum_{c} p^{(A)}_c\,p^{(B)}_c
$$
($p^{(A)}_c$ = share of class $c$ under method A). Rules vs GMM: $p_o$ = 86.1 %,
$\kappa = 0.74$ ("substantial"). They disagree **only** near the boundaries
(10–15 m and 159 m–1 km).

## Topics

[[Behaviour classification]] · [[Mixture models and EM]]
