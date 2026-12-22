---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/11a_proofs_interaction_model.md
part_of: "[[Theory 11a - Proofs for note 11]]"
tags: [stork-project/theory, level/3-advanced]
---
# Equilibrium resource level with n foragers

From [[Theory 11a - Proofs for note 11]] (section: 1. Equilibrium resource level with $n$ foragers)

**Fixed points.**
1. Factor $R$ out of both terms: $f(R) = gR(1 - R) - cnR = R\,\big[g(1 - R) - cn\big]$.
2. A product is 0 iff a factor is 0: either $R = 0$, or $g(1 - R) - cn = 0$.
3. Solve the second: $g - gR = cn$ ⇒ $gR = g - cn$ ⇒ $R^* = 1 - \frac{cn}{g}$. It is a valid
   level ($R^* > 0$) only when $cn < g$. ∎

**Stability.**
1. Expand $f$: $f(R) = gR - gR^2 - cnR$, so $f'(R) = g - 2gR - cn$.
2. At $R^* = 1 - \frac{cn}{g}$: $2gR^* = 2g - 2cn$, so $f'(R^*) = g - (2g - 2cn) - cn = -g + cn = cn - g$.
   When $cn < g$ this is negative: **stable**.
3. At $R = 0$: $f'(0) = g - cn$. Positive (unstable) if $cn < g$; negative (stable) if
   $cn > g$. ∎

So: few foragers → the patch settles at $R^* = 1 - cn/g$, lower with more storks
(**competition**); too many ($cn > g$) → the only stable state is $R = 0$: the
patch is **exhausted**.

**Discrete-time check.** $\lvert 1 + f'(R^*)\rvert = \lvert 1 - (g - cn)\rvert < 1$ ⇔ $0 < g - cn < 2$. Fine for small
$g$; with large $g$ the 5-min update could overshoot and oscillate, so keep $g$
small.

**Numbers** ([[Theory 11 - Multi-agent interaction|note 11]]'s Try-it, $g = 0.05$, $c = 0.02$):

| $n$ | $R^* = 1 - 0.02n/0.05$ | $f'(R^*) = 0.02n - 0.05$ | $\lvert 1 + f'\rvert$ | Outcome |
|---|---|---|---|---|
| 0 | 1.0 | −0.05 | 0.95 | full patch |
| 1 | 0.6 | −0.03 | 0.97 | stable at 0.6 |
| 2 | 0.2 | −0.01 | 0.99 | stable at 0.2 (slow) |
| 3 | −0.2 (invalid) | — | — | $cn = 0.06 > g$: exhausted |

Iterating the 5-min update from $R = 1$ with $n = 1$ settles at 0.600 ✓.
