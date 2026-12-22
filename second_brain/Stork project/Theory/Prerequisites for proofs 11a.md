---
type: theory
level: 1-foundation
subject: Stork project theory
source: animal_tracking/docs/theory/11a_proofs_interaction_model.md
part_of: "[[Theory 11a - Proofs for note 11]]"
tags: [stork-project/theory, level/1-foundation]
---
# Prerequisites for proofs 11a

From [[Theory 11a - Proofs for note 11]] (section: 0. Prerequisites (review))

- **The model ([[Theory 11 - Multi-agent interaction|note 11]]).** Each patch has a resource level $R \in [0, 1]$ that grows
  logistically and is eaten by the $n$ storks on it:
  $$\dot R = f(R) = g\,R(1 - R) - c\,n\,R,$$
  $g$ = regrowth rate, $c$ = consumption per stork (per step). Storks leave a
  patch with probability $p_{\text{leave}}(R) = p_0 + (1 - p_0)(1 - R)^\gamma$ per step and choose a new
  patch $p$ with probability $P(p) = w_p/\sum_lw_l$,
  $w_p = R_p^\beta(1 + \alpha n_p)e^{-d_p/\lambda_{\text{decay}}}$.
- **Fixed points and stability (1-D).** For $\dot R = f(R)$, a fixed point $R^*$ has
  $f(R^*) = 0$ (no change). Near it, write $R = R^* + \epsilon$; first-order Taylor
  ([[Theory 01a - Proofs for note 1|1a Section 0]]): $\dot\epsilon = f(R^* + \epsilon) \approx f(R^*) + f'(R^*)\epsilon = f'(R^*)\epsilon$. So $\epsilon$ shrinks if
  $f'(R^*) < 0$ (**stable**) and grows if $f'(R^*) > 0$ (**unstable**).
- **Discrete-time version.** The simulation updates $R_{t+1} = R_t + f(R_t)$ every
  5 min. Near $R^*$: $\epsilon_{t+1} = \epsilon_t + f'(R^*)\epsilon_t = (1 + f'(R^*))\epsilon_t$, so $\epsilon$ shrinks iff
  $\lvert 1 + f'(R^*)\rvert < 1$.
- **Log-linear (softmax-type) choice:** $P(p) = \frac{w_p}{\sum_lw_l}$ with all $w_p > 0$; then
  $\frac{P(p)}{P(l)} = \frac{w_p}{w_l}$.
