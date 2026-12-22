---
type: theory
level: 3-advanced
subject: Stork project theory
source: animal_tracking/docs/theory/8a_proofs_markov_abm_hmm.md
part_of: "[[Theory 08a - Proofs for note 8]]"
tags: [stork-project/theory, level/3-advanced]
---
# HMM forward algorithm (note 10)

From [[Theory 08a - Proofs for note 8]] (section: 6. HMM forward algorithm (note 10))

**Model.** Hidden states $z_1, \dots, z_T$ form a Markov chain (matrix $P$, initial
distribution $\boldsymbol\pi$). Observations $x_t$ (step, turn) have density $f_j(x_t) = f(x_t\mid z_t = j)$
and are independent of everything else once $z_t$ is known.
**Goal.** The likelihood $p(x_1, \dots, x_T)$, without summing over all $K^T$ state
sequences.
**Define** $\alpha_t(j) = p(x_1, \dots, x_t, z_t = j)$ (probability of the first $t$ observations
and being in state $j$ at time $t$).

**Recursion.**
1. **Start:** $\alpha_1(j) = P(z_1 = j)\,f(x_1\mid z_1 = j) = \pi_jf_j(x_1)$.
2. **Step.** Split on the previous state (total probability):
   $\alpha_t(j) = \sum_ip(x_1, \dots, x_{t-1}, z_{t-1} = i, z_t = j, x_t)$.
3. Factor each term by the chain rule of probability:
   $p(x_{1..t-1}, z_{t-1} = i)\cdot P(z_t = j\mid z_{t-1} = i, x_{1..t-1})\cdot f(x_t\mid z_t = j, z_{t-1} = i, x_{1..t-1})$.
4. Simplify: the first factor is $\alpha_{t-1}(i)$; the second is $P_{ij}$ (Markov
   property: the past observations add nothing once $z_{t-1}$ is known); the third
   is $f_j(x_t)$ (the observation depends only on its own state). So
   $$\alpha_t(j) = f_j(x_t)\sum_i\alpha_{t-1}(i)\,P_{ij}.$$
5. **End:** sum out the last state: $p(x_1, \dots, x_T) = \sum_j\alpha_T(j)$. ∎

Cost: each step is $K$ sums of $K$ terms, so $O(TK^2)$, instead of $K^T$ sequences.
In practice $\alpha$ is rescaled each step to avoid numerical underflow.
**Check** (2 states, 3 observations): $\boldsymbol\pi = (0.6, 0.4)$,
$P = \begin{pmatrix}0.9&0.1\\0.2&0.8\end{pmatrix}$, emission values $f_j(x_t)$: $t = 1$: (0.5, 0.1); $t = 2$: (0.4, 0.3);
$t = 3$: (0.1, 0.6).
- $\alpha_1 = (0.6\times0.5,\ 0.4\times0.1) = (0.30, 0.04)$.
- $\alpha_2(1) = 0.4\,(0.30\times0.9 + 0.04\times0.2) = 0.4\times0.278 = 0.1112$;
  $\alpha_2(2) = 0.3\,(0.30\times0.1 + 0.04\times0.8) = 0.3\times0.062 = 0.0186$.
- Continuing to $t = 3$ and summing gives 0.02598, the same as adding up all
  $2^3 = 8$ state sequences one by one ✓.

**Why an HMM doesn't escape sampling effects** ([[Theory 10 - Movement ecology context|note 10]] Section 2): by
Section 1 the state chain at 60 min is Markov with $P^{12}$, but a 60-min step's
distribution depends on **all 12** fine states it spans, not on one state,
so the emission assumption ($x_t$ depends only on $z_t$) breaks. ∎

## Topics

[[Hidden Markov models]] · [[Markov chain]]
