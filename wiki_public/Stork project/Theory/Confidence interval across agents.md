---
type: theory
level: 2-core
subject: Stork project theory
source: animal_tracking/docs/theory/9a_proofs_evaluation.md
part_of: "[[Theory 09a - Proofs for note 9]]"
tags: [stork-project/theory, level/2-core]
---
# Confidence interval across agents

From [[Theory 09a - Proofs for note 9]] (section: 3. Confidence interval across agents)

**Recipe.** One score per agent ($n = 20$ agents, independent seeds), mean $\bar x$,
sample SD $s$. The 95 % interval is
$$\bar x \pm t_{0.975,\,19}\cdot\frac{s}{\sqrt{20}},\qquad t_{0.975,\,19} = 2.093.$$
*Why:* $\frac{\bar x - \mu}{s/\sqrt n} \sim t_{19}$ (Section 0), so with probability 0.95 it lies in
$[-2.093, 2.093]$; rearranging $-2.093 \le \frac{\bar x - \mu}{s/\sqrt n} \le 2.093$ for $\mu$ gives the interval.
**Example:** $\bar x = 0.90$, $s = 0.03$: half-width $2.093\times0.03/\sqrt{20} = 2.093\times0.03/4.472 = 0.014$,
so $0.90 \pm 0.014$.
Phases are averaged **within** an agent first, because they share the same
track (not independent).

**Averaging phases doesn't hurt.** $M$ phase scores $X_1, \dots, X_M$ of one agent, each
with variance at most $v$.
1. $\operatorname{Var}\Big(\frac1M\sum_iX_i\Big) = \frac{1}{M^2}\sum_i\sum_j\operatorname{Cov}(X_i, X_j)$ (Section 0).
2. Each $\operatorname{Cov}(X_i, X_j) \le \sqrt{\operatorname{Var}X_i\operatorname{Var}X_j} \le \sqrt{v\cdot v} = v$.
3. There are $M^2$ terms: $\operatorname{Var}(\text{mean}) \le \frac{1}{M^2}\cdot M^2v = v$. ∎

Equality only if the phases are perfectly correlated; otherwise averaging
reduces the variance.

## Topics

[[Bootstrap and confidence intervals]] · [[Variance and standard deviation (topic)]]
