---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 9a

From [[Theory 09a - Proofs for note 9]] (section: 0. Prerequisites (review))

- **Per-class scores.** For class $c$: TP = items of class $c$ labelled $c$; FP = items
  of other classes labelled $c$; FN = items of class $c$ labelled something else.
  - precision $P_c = \frac{\text{TP}}{\text{TP} + \text{FP}}$ = of the items labelled $c$, the fraction that really are $c$;
  - recall $R_c = \frac{\text{TP}}{\text{TP} + \text{FN}}$ = of the items that really are $c$, the fraction found;
  - $F1_c = \frac{2P_cR_c}{P_c + R_c}$; macro-F1 = the plain average of $F1_c$ over classes.
- **Means of two positive numbers:** harmonic $\frac{2}{1/a + 1/b} = \frac{2ab}{a+b}$ ≤ arithmetic $\frac{a+b}{2}$.
  *Why:* $\frac{a+b}{2} - \frac{2ab}{a+b} = \frac{(a+b)^2 - 4ab}{2(a+b)} = \frac{(a-b)^2}{2(a+b)} \ge 0$.
- **Variance of a sum:** $\operatorname{Var}\big(\sum_iX_i\big) = \sum_i\sum_j\operatorname{Cov}(X_i, X_j)$ (expand the square of
  $\sum(X_i - \mu_i)$); $\operatorname{Var}(aX) = a^2\operatorname{Var}(X)$.
- **Correlation:** $\operatorname{Cov}(X, Y) = \rho_{XY}\sqrt{\operatorname{Var}X\operatorname{Var}Y}$ with $\lvert\rho_{XY}\rvert \le 1$ (Cauchy–Schwarz), so
  $\operatorname{Cov}(X, Y) \le \sqrt{\operatorname{Var}X\operatorname{Var}Y}$.
- **Student t:** for $n$ independent normal values with sample mean $\bar x$ and
  sample SD $s$, $\frac{\bar x - \mu}{s/\sqrt n}$ has a $t$ distribution with $n - 1$ degrees of
  freedom; by the central limit theorem this holds approximately for means
  of non-normal data with moderate $n$.
- **Independence:** $P(A\cap B) = P(A)P(B)$.
